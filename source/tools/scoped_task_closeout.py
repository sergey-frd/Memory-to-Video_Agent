"""Plan, archive, prune and verify explicit task files without launching Adobe."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import zipfile
import xml.etree.ElementTree as ET

METADATA = {'.json', '.jsonl', '.txt', '.md', '.csv', '.xml', '.jsx', '.js', '.py', '.ps1', '.bat', '.epr', '.log'}
IMAGES = {'.jpg', '.jpeg', '.png', '.webp'}
PROTECTED_NAMES = {'task.json', 'state.json', 'closed.json', 'classified_media_bank.json', 'closed_release.json'}
MACHINE_PROJECT = re.compile(r'(?:^|_)(?:WORK|TEST|PROBE|CHECKPOINT|SOURCE_SNAPSHOT|INPUT_SNAPSHOT)(?:_|$)', re.I)

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def key(path):
    return os.path.normcase(str(path))

def canonical(path):
    return Path(path).resolve(strict=True)

def inside(path, roots):
    return any(path == r or path.is_relative_to(r) for r in roots)

def walk(root):
    if root.is_file():
        yield root
        return
    for parent, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = [n for n in dirs if n not in {'.git', 'RECOVERY', '__pycache__'}
                   and not (Path(parent)/n).is_symlink() and not (Path(parent)/n).is_junction()]
        for name in names:
            p = Path(parent)/name
            if not p.is_symlink() and not p.is_junction():
                yield p

def project_refs(project):
    raw = project.read_bytes()
    root = ET.fromstring(gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw)
    found = set()
    for node in root.iter():
        for value in [node.text, *node.attrib.values()]:
            if value and re.match(r'^[A-Za-z]:[\\/]', value.strip()) and '\n' not in value.strip():
                found.add(key(Path(value.strip()).resolve(strict=False)))
            elif value and re.search(r'(?:Path|Filename)$', node.tag, re.I):
                v = value.strip()
                if not v.startswith(('http:', 'https:', 'file:')) and re.search(r'\.[a-z0-9]{2,5}$', v, re.I):
                    found.add(key((project.parent/v).resolve(strict=False)))
    return sorted(found)

def removal_reason(path, role, root, tracked):
    rel = path.relative_to(root) if root.is_dir() else Path(path.name)
    if key(path) in tracked:
        return None
    if role == 'helper':
        return 'task-specific helper archived' if path.suffix.lower() in METADATA else None
    if role == 'project':
        return 'machine intermediate project archived' if path.suffix.lower() in {'.prproj', '.prin'} and MACHINE_PROJECT.search(path.stem) else None
    if role == 'snapshot':
        return None
    if role != 'task':
        raise ValueError('Unknown role: '+role)
    if path.name.casefold() in PROTECTED_NAMES:
        return None
    if path.suffix.lower() in {'.prproj', '.prin'}:
        return 'machine intermediate project archived' if MACHINE_PROJECT.search(path.stem) else None
    if path.suffix.lower() in METADATA:
        return 'task metadata archived'
    parts = {s.casefold() for s in rel.parts[:-1]}
    if path.suffix.lower() in IMAGES and parts.intersection({'previews', 'contact_sheets', 'contact-sheets', 'cache'}):
        return 'reproducible classification preview archived'
    return None

def plan(config_path, destination):
    cfg = read(config_path)
    destination = Path(destination).absolute()
    if (destination/'manifest.json').exists():
        raise ValueError('Choose a new plan destination')
    tracked = {key(canonical(p)) for p in cfg.get('tracked_files', []) if Path(p).is_file()}
    chosen, roots = {}, set()
    for task in cfg['tasks']:
        for item in task['roots']:
            original = Path(item['path']).absolute()
            if not original.exists():
                continue
            base = canonical(original)
            if destination == base or destination.is_relative_to(base):
                raise ValueError('Archive cannot be inside a selected root')
            roots.add(base)
            for p in walk(base):
                actual = canonical(p)
                if not inside(actual, [base]):
                    raise ValueError('Root escape: '+str(p))
                slot = chosen.setdefault(key(actual), {'path': str(actual), 'aliases': [], 'task': task['id'], 'reasons': [], 'snapshot_only': False, 'force_snapshot': False})
                if item['role'] == 'snapshot' and base.is_file():
                    slot['force_snapshot'] = True
                alias = original/(p.relative_to(base)) if base.is_dir() else original
                if str(alias) not in slot['aliases']:
                    slot['aliases'].append(str(alias))
                why = removal_reason(p, item['role'], base, tracked)
                if why:
                    slot['reasons'].append(why)
                else:
                    slot['snapshot_only'] = True
    refs, audits = set(), []
    for i, item in enumerate(chosen.values(), 1):
        p = Path(item['path'])
        if p.suffix.lower() == '.prproj':
            found = project_refs(p)
            refs.update(found)
            audits.append({'path': str(p), 'references': found})
            print('Read scoped project', len(audits), p.name, flush=True)
    entries = []
    for item in chosen.values():
        p = Path(item['path'])
        keep_for_snapshot = p.suffix.lower() in METADATA|{'.prproj', '.prin'} or bool(item['reasons']) or item['force_snapshot']
        if not keep_for_snapshot:
            continue
        remove = bool(item['reasons']) and not item['snapshot_only'] and key(p) not in refs
        item.update(bytes=p.stat().st_size, sha256=sha(p), remove=remove,
                    referenced=key(p) in refs, member=p.as_posix().replace(':', ''))
        entries.append(item)
    projects = {x['path']: x for x in entries if Path(x['path']).suffix.lower() == '.prproj'}
    for item in entries:
        if Path(item['path']).suffix.lower() == '.prin':
            partner = projects.get(str(Path(item['path']).with_suffix('.prproj')))
            if not partner or not partner['remove']:
                item['remove'] = False
    data = {'status': 'PLANNED', 'release': cfg['release'], 'tasks': [t['id'] for t in cfg['tasks']],
            'allowed_roots': [str(p) for p in sorted(roots)], 'entries': entries,
            'native_qa': 'NOT_RUN_BY_CLOSEOUT', 'project_count': len(audits)}
    write(destination/'dependencies.json', audits)
    write(destination/'manifest.json', data)
    (destination/'REMOVAL_LIST.txt').write_text('\n'.join(x['path'] for x in entries if x['remove'])+'\n', encoding='utf-8')
    print(json.dumps({'snapshot_files': len(entries), 'remove_files': sum(x['remove'] for x in entries),
                      'remove_bytes': sum(x['bytes'] for x in entries if x['remove']), 'projects': len(audits)}, indent=2))

def archive(destination):
    destination = Path(destination)
    data = read(destination/'manifest.json')
    if data['status'] != 'PLANNED':
        raise ValueError('Expected a fresh plan')
    target = destination/'recovery.zip'
    with zipfile.ZipFile(target, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=3) as z:
        for i, item in enumerate(data['entries'], 1):
            if sha(item['path']) != item['sha256']:
                raise ValueError('Source changed: '+item['path'])
            z.write(item['path'], item['member'])
            if i % 2000 == 0:
                print('Archived', i, '/', len(data['entries']), flush=True)
    with zipfile.ZipFile(target) as z:
        for item in data['entries']:
            with z.open(item['member']) as f:
                if hashlib.file_digest(f, 'sha256').hexdigest() != item['sha256']:
                    raise ValueError('Archive mismatch: '+item['path'])
    data.update(status='ARCHIVE_VERIFIED', archive_sha256=sha(target), archive_bytes=target.stat().st_size)
    write(destination/'manifest.json', data)
    print('Archive verified', len(data['entries']), 'files;', data['archive_bytes'], 'bytes', flush=True)

def cleanup(destination):
    destination = Path(destination)
    data = read(destination/'manifest.json')
    if data['status'] not in {'ARCHIVE_VERIFIED', 'CLEANED_VERIFIED'}:
        raise ValueError('A verified archive is required')
    if sha(destination/'recovery.zip') != data['archive_sha256']:
        raise ValueError('Archive changed')
    roots = [Path(p) for p in data['allowed_roots']]
    log_path = destination/'deleted.jsonl'
    done = {x['path'] for x in [json.loads(s) for s in log_path.read_text(encoding='utf-8').splitlines()]} if log_path.exists() else set()
    for item in data['entries']:
        p = Path(item['path'])
        if item['path'] in done:
            if p.exists():
                raise ValueError('Deleted file reappeared: '+str(p))
        elif not p.is_file() or sha(p) != item['sha256']:
            raise ValueError('Source changed or unexpectedly missing: '+str(p))
        if item['remove'] and item['path'] not in done:
            if canonical(p) != p or not inside(p, roots) or p.is_symlink():
                raise ValueError('Unsafe deletion: '+str(p))
    with log_path.open('a', encoding='utf-8') as log:
        for item in data['entries']:
            if not item['remove'] or item['path'] in done:
                continue
            p = Path(item['path'])
            if canonical(p) != p or not inside(p, roots) or sha(p) != item['sha256']:
                raise ValueError('Source changed before unlink: '+str(p))
            p.unlink()
            log.write(json.dumps({'path': str(p), 'sha256': item['sha256'], 'task': item['task']}, ensure_ascii=False)+'\n')
            log.flush()
            os.fsync(log.fileno())
    verify(destination)
    data.update(status='CLEANED_VERIFIED', removed_files=sum(x['remove'] for x in data['entries']))
    write(destination/'manifest.json', data)
    print('Cleanup verified:', data['removed_files'], 'files', flush=True)

def verify(destination):
    data = read(Path(destination)/'manifest.json')
    for item in data['entries']:
        p = Path(item['path'])
        if item['remove']:
            if p.exists():
                raise ValueError('Removal not confirmed: '+str(p))
        elif not p.is_file() or sha(p) != item['sha256']:
            raise ValueError('Retained file changed: '+str(p))
    print('Retained files and removals verified', flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['plan', 'archive', 'cleanup', 'verify'])
    parser.add_argument('--destination', type=Path, required=True)
    parser.add_argument('--config', type=Path)
    args = parser.parse_args()
    if args.mode == 'plan':
        if args.config is None:
            parser.error('plan requires --config')
        plan(args.config, args.destination)
    else:
        globals()[args.mode](args.destination)

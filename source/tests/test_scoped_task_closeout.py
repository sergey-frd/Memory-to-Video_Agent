import json
from pathlib import Path
import zipfile

import pytest

from tools import scoped_task_closeout as closeout


def prepare(tmp_path, roots):
    cfg = tmp_path/'scope.json'
    closeout.write(cfg, {'release': 'test', 'tasks': [{'id': 'Example', 'roots': roots}]})
    dest = tmp_path/'archive'
    closeout.plan(cfg, dest)
    return dest


def test_duplicate_roots_keep_production_and_unrelated_files(tmp_path):
    task = tmp_path/'task'
    (task/'classify/previews').mkdir(parents=True)
    preview = task/'classify/previews/preview.jpg'
    preview.write_bytes(b'preview')
    production = task/'source.jpg'
    production.write_bytes(b'original')
    unrelated = tmp_path/'other_task.json'
    unrelated.write_text('{}')
    dest = prepare(tmp_path, [{'path': str(task), 'role': 'task'},
                              {'path': str(task/'classify/..'), 'role': 'task'}])
    data = closeout.read(dest/'manifest.json')
    assert len(data['entries']) == 1
    closeout.archive(dest)
    closeout.cleanup(dest)
    closeout.cleanup(dest)  # Resume is idempotent and preserves the journal.
    assert not preview.exists()
    assert production.read_bytes() == b'original'
    assert unrelated.read_text() == '{}'
    assert len((dest/'deleted.jsonl').read_text().splitlines()) == 1


def test_changed_source_blocks_all_deletions(tmp_path):
    task = tmp_path/'task'
    task.mkdir()
    a, b = task/'a.json', task/'b.json'
    a.write_text('{}')
    b.write_text('{}')
    dest = prepare(tmp_path, [{'path': str(task), 'role': 'task'}])
    closeout.archive(dest)
    b.write_text('{"changed":true}')
    with pytest.raises(ValueError, match='Source changed'):
        closeout.cleanup(dest)
    assert a.exists() and b.exists()


def test_snapshot_overrides_removal_and_includes_explicit_context(tmp_path):
    task = tmp_path/'task'
    task.mkdir()
    recipe = task/'recipe.json'
    recipe.write_text('{}')
    context = task/'family.png'
    context.write_bytes(b'context')
    dest = prepare(tmp_path, [{'path': str(task), 'role': 'task'},
                              {'path': str(recipe), 'role': 'snapshot'},
                              {'path': str(context), 'role': 'snapshot'}])
    data = closeout.read(dest/'manifest.json')
    assert len(data['entries']) == 2
    assert all(not x['remove'] for x in data['entries'])
    closeout.archive(dest)
    closeout.cleanup(dest)
    with zipfile.ZipFile(dest/'recovery.zip') as archive:
        assert len(archive.namelist()) == 2


def test_project_reference_protects_candidate(tmp_path, monkeypatch):
    task = tmp_path/'task'
    task.mkdir()
    source = task/'referenced.json'
    source.write_text('{}')
    project = task/'final.prproj'
    project.write_text('<Project/>')
    monkeypatch.setattr(closeout, 'project_refs', lambda _: [closeout.key(source.resolve())])
    dest = prepare(tmp_path, [{'path': str(task), 'role': 'task'}])
    records = {Path(x['path']).name: x for x in closeout.read(dest/'manifest.json')['entries']}
    assert not records['referenced.json']['remove']
    assert not records['final.prproj']['remove']


def test_unlogged_missing_file_is_not_treated_as_already_deleted(tmp_path):
    task = tmp_path/'task'
    task.mkdir()
    source = task/'recipe.json'
    source.write_text('{}')
    dest = prepare(tmp_path, [{'path': str(task), 'role': 'task'}])
    closeout.archive(dest)
    source.unlink()
    with pytest.raises(ValueError, match='unexpectedly missing'):
        closeout.cleanup(dest)

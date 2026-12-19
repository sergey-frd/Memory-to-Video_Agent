# Publishing Workflow

## Release 2026.12.19.02

Consolidates the complete new-task/new-hero procedure into the single film guide.
Input variants and creative stages are selectable options inside it. Entry pages
and agent routing use that guide; older pages remain reference material. Production
executors and existing media/projects are unchanged by this documentation release.

## Release 2026.12.19.01

Includes workflow 2611, derivative provenance and effect-reference lessons,
the universal image-to-video queue, MAIN minimum guidance, consent-scoped
biography context, source hashes and configurable WIDE naming. Documents
native rebuild handoff and canonical-path closeout. Completed private jobs,
their recovery evidence and source-capable review frames stay outside the
public distribution. Closing a task by user decision does not imply native QA.

## Release 2026.10.19.01

Restructures the workflow, records explicit ChatGPT ART / Grok web authorization, sparse editable motion, Transform inventory and expressive transition requirements. Historical commands remain reference only. This documentation release does not claim new runtime guards or native effect QA. Private cleanup/recovery evidence and family media remain outside Git and the public bundle.

## Release 2026.10.06.01

Adds the optional user-expanded-master entry point: semantic shortening, mandatory
structure review, then transmission, transitions, motion and editable color in a
separate project. The source format is preserved; vertical SHORT, new media and
family AUTO are not required. Documents inherited-keyframe/plugin checks and
archive-before-cleanup. Personal adapters/media remain local; this release does
not claim a universal native executor or completed visual QA of private tasks.

## Release 2026.10.04.03

Documents the user-edited-sequence workflow: thematic selection, shorter edits,
gentle staggered pulse, semantic video trims and horizontal-to-vertical reframing.
Adds shared creative-plan and critic-report contracts. Personal adapters stay in
the hero archive; this is not an automatic universal end-to-end executor.
The public bundle excludes personal recipes and runtime evidence. Native project
loading remains a separate check from XML validation.

## Release 2026.10.03.01

Adds reusable preparation for finishing a user-assembled vertical sequence,
external task archive procedures and the current visual finishing guide.
No Adobe execution is part of this release. The generalized JSX requires native
validation on the next real task. Horizontal finishing is a documented extension,
not a supported native result. Personal recipes and runtime/test outputs are excluded.

## Release 2026.09.29.02

Adds explicit archive-verified cleanup of closed-project video retry metadata.
Unrelated output files are preserved. The Windows queue mutex leaves no disk lock.

## Release 2026.09.29.01

Adds the optional manually selected image queue, image-aware AI prompts,
sequential Grok execution, persistent completion records and scoped cleanup.
Artistic film assembly remains manual and outside mandatory family AUTO stages.
Public examples are `config_grok_queue.example.json` and
`config_grok_delivery.example.json`; personal configs and `tasks/` are excluded.

This repository is intended to contain only the managed publication bundle exported from the source project.
The current bundle includes a full safe source mirror under `source/`, excluding secrets and runtime-only folders.
Each successful guarded publication commit can also receive a matching Git tag derived from the generated `VERSION` file.

## Release 2026.09.22.01

Compact-first structure planning and alternatives remove runtime padding and
mechanical duration repair. Personal Ben26/Arkady26 jobs and storage reports stay
local. The general compact-first, FULL/MINIMAL and workflow guides are included
at the publication root as well as under `source/docs/`.

## Safe Update Flow

For a local review bundle without Git operations, run
`run_prepare_public_bundle.bat project_publication/new_review`.
The destination must not exist. The batch builds the bundle and runs
`tools/audit_public_bundle.py`; it does not stage, commit or push.
The direct writer does not remove stale files from an existing destination.
Audit covers the current file tree, not old Git history.
Private per-person `config_*.json` / `.jsonc` files are excluded; distribute
`config_BASE.json` and explicit `*.example.json` templates instead. Completed
job launchers/manifests and the private hero workflow notes are not published.
The public closeout instructions are in `docs/HERO_VIDEO_CLOSEOUT_PUBLIC_RU.md`.
Path sanitization covers both Windows slash styles. The private development
repository may contain family media in older commits: use the separate public
bundle, not the development repository's history.

1. Refresh the bundle into this local clone.
2. Stage only the managed files from `data/publication_manifest.json`.
3. Review `git diff --staged` and the root `VERSION` file.
4. Commit and push only after the staged diff looks correct.
5. Keep the generated Git tag aligned with the publication version.

## Commands

```powershell
python .\main_project_publication_push.py --repo-dir <path-to-local-Memory-to-Video_Agent-clone> --stage
python .\main_project_publication_push.py --repo-dir <path-to-local-Memory-to-Video_Agent-clone> --commit-message "Update project publication" --push
```

## Safety Rules

- Do not push the working project root directly.
- Do not copy `.env`, `input`, `output`, browser profiles, or temporary directories into this repository.
- Publish only the managed `source/` mirror plus generated docs/data; runtime folders and secret files stay excluded.
- The publication sync blocks secret-like content and sanitizes local absolute paths.
- `VERSION`, `README.md`, and `data/project_snapshot.json` should agree on the current publication version.
- `.gitignore` in this repository is generated to keep the repo limited to the managed publication files.

## Dev workspace vs publication remote

| Remote | URL | Use |
| --- | --- | --- |
| `origin` | https://github.com/sergey-frd/img-style-ag_1 | Push dev commits (`git push origin main`) |
| `publication` | https://github.com/sergey-frd/Memory-to-Video_Agent | Read-only reference; bundle is pushed by `main_project_publication_push.py` into the local clone at `<LOCAL_PATH>` |

The guarded publisher commits and pushes `origin` from the separate publication clone. Never push the development workspace root to the `publication` remote; that would expose the wrong tree.

## Release 2026.08.30.01

Includes the task-specific Premiere executors, external-image API fix,
updated RU/EN documentation and JSON/PowerShell examples.

Temporary caches and test fixtures are removed before publishing. Actual
TASK_026/027 analysis materials are preserved under `TASK_ARCHIVE/` in the
private development repository, along with TASK_028–030 results. The public
bundle excludes all `TASK_*` directories, `tmp*`, runtime input/output folders,
secrets and the old nested `source/` snapshot. Run public scripts from the
publication repository's `source/` directory; task-specific inputs may require
private local assets and are not supplied as public media.

Root publication docs link examples under `source/examples/`. The bundle also
includes JSONC configs and the documentation renderer. Use the guarded flow
above; review the managed-file list before commit/push.

## GitHub sync status (2026-08-26)

Publication **`2026.08.26.02`** targets the Internet:

- Repository: https://github.com/sergey-frd/Memory-to-Video_Agent
- Dev remote: https://github.com/sergey-frd/img-style-ag_1
- Tag: `v2026.08.26.02`

Headline feature: reusable JSON-driven Premiere intrinsic Motion and frame-exact in-project sequence-range insertion, with dry-run/QA, non-ripple silent output, templates, and complete examples.

Do **not** read version from nested `source/data/project_snapshot.json`; that stale copy is no longer published. Older tags are historical snapshots only; `main` and the latest tag reflect the current bundle.

## Release 2026.08.31.01 and installation identity

Use the private development repository and the same `v2026.08.31.01` tag to
reproduce desktop code on a personal laptop. The public bundle is a separate
sanitized distribution; its commit ID differs. It is not a Git submodule.
See [the installation checklist](INSTALL_ON_NEW_COMPUTER_RU.md).

Publish only source files, templates and docs. JSX and the empty `.env.template`
are included; `*.local.json`, actual `.env`, media and TASK runtime folders are
excluded. ART jobs are not rerun during a code release. Preserve local reports
and Premiere outputs. Commit/tag private code, publish the guarded public
bundle, then verify both remote tags.

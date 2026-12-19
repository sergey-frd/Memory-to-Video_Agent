from utils.project_publication import _is_excluded_file_name, _is_publishable_source_file
from pathlib import Path

def test_personal_portrait_jobs_stay_out_of_public_bundle():
    for name in ["ROMANN26_NATIVE_RESULT_RU.md", "run_classify_RomanN26.bat", "prepare_romann26_watercolor_plan.py", "config_RomanN.json"]:
        assert _is_excluded_file_name(name)
    assert not _is_excluded_file_name("config_full.example.json")
    assert not _is_excluded_file_name("PORTRAIT_WORKFLOW_CHOICES_RU.md")
    root=Path(".").resolve()
    assert not _is_publishable_source_file(root/"docs/PORTRAIT_EDITORIAL_CHOICES_RU.md",root)


def test_family_runtime_and_private_recipes_stay_local():
    root = Path('.').resolve()
    for relative in ['tasks/BM26/classify/classification.json',
                     '.test_runs/private_case/scene.json', 'project_media/PROJECT/archive/plan.json',
                     'tools/bm26_closeout.py', 'scripts/sample_bm26_color.py',
                     'docs/BM26_STORAGE_20260929_RU.md', 'config_grok_queue.json']:
        assert not _is_publishable_source_file(root / relative, root)
    for relative in ['scripts/run_grok_queue.py', 'config_grok_queue.example.json',
                     'config_grok_delivery.example.json', 'docs/GROK_QUEUE_RU.md']:
        assert _is_publishable_source_file(root / relative, root)


def test_recent_task_adapters_and_local_tools_are_excluded():
    root = Path('.').resolve()
    for relative in ['tools/borisfm_art_register.py', 'tools/alla_bd26_structure.py',
                     'tools/matvey27_2611_derivatives.py', 'tools/nat26_2611_build.py',
                     'tools/lili26_editorial.py', 'scripts/borisfm_rebuild_native.jsx',
                     'tools/closeout_completed_20261123.py', '.tools/helper/runner.py']:
        assert not _is_publishable_source_file(root / relative, root)
    for relative in ['tools/scoped_task_closeout.py', 'docs/RECENT_TASK_LESSONS_RU.md',
                     'docs/VIDEO_WORKFLOW_2611_RU.md', 'docs/SCOPED_TASK_CLOSEOUT_RU.md']:
        assert _is_publishable_source_file(root / relative, root)

# Memory-to-Video_Agent

Living project information for the source workspace `img-style-ag_1`.

This repository is intended to store the current architecture, guides, change-impact rules, and machine-readable project status exported from the working project.

- Publication version: `2026.12.19.02`
- Git tag: `v2026.12.19.02`
- Canonical version files: repository root `VERSION`, `data/project_snapshot.json`, and `source/VERSION`
- Last synchronized: `2026-12-19T14:22:16+02:00`
- Source project: `img-style-ag_1`
- Python files: `299`
- Test files: `89`
- Entry points: `49`

## New task or new hero

Start with the [single end-to-end film guide (RU)](docs/VIDEO_WORKFLOW_FINAL_RU.md).
It contains the complete procedure, checks, Adobe handoff and closeout in one place.
Existing edits, supplied derivatives, ART, image-to-video, SHORT, effects and exports are selectable options inside that guide.
Older workflow pages are optional reference material, not required follow-up reading.

## Install this release

Choose one repository: `img-style-ag_1` for the private desktop code, or this public distribution. They are not dependencies of each other.
For this public clone, select the release tag, then run the installer from `source/` (Windows AMD64, Python 3.14.2):

```powershell
git switch --detach v2026.12.19.02
cd source
.\install_project.bat
.\run_verify_installation.bat --require-tag
```

[Laptop installation and data-transfer checklist (RU)](docs/INSTALL_ON_NEW_COMPUTER_RU.md).
Premiere, plugins, media, API keys and browser logins are installed/transferred separately.

## Published Source Mirror

- Mirrored source files: `623`
- Full file list: `data/publication_manifest.json`
- `source/.cursor`
- `source/.env.template`
- `source/.gitignore`
- `source/AGENTS.md`
- `source/CHANGELOG.md`
- `source/README.md`
- `source/VERSION`
- `source/api`
- `source/chatgpt_all_styles_config.json`
- `source/chatgpt_all_styles_config_3.json`
- `source/chatgpt_andrei_rublev_config.json`
- `source/chatgpt_artistic_photo_portret_config.json`
- `source/chatgpt_artistic_portrait_config.json`
- `source/chatgpt_camera_transform_config.json`
- `source/chatgpt_camera_transform_config_0.json`
- `source/chatgpt_colorize_config.json`
- `source/chatgpt_ilya_repin_config.json`
- `source/chatgpt_modern_color_restoration_config.json`
- `source/chatgpt_pair_base_config.json`
- `source/chatgpt_photo_portret_config.json`
- `source/chatgpt_picasso_graphic_config.json`
- `source/chatgpt_picasso_graphic_watercolor_on_paper_config.json`
- `source/chatgpt_portrait_base_config.json`
- `source/chatgpt_portrait_config.json`
- `source/chatgpt_portrait_config_0.json`
- `source/chatgpt_renoir_config.json`
- `source/chatgpt_russian_artists_config.json`
- `source/chatgpt_selected_artists_config.json`
- `source/chatgpt_watercolor_config.json`
- `source/chatgpt_watercolor_on_paper_config.json`
- `source/chatgpt_watercolor_scene_expansion_config.json`
- `source/config.json`
- `source/config.py`
- `source/config_BASE.json`
- `source/config_alternative.example.json`
- `source/config_classification.example.json`
- `source/config_closeout.example.json`
- `source/config_color.example.json`
- `source/config_color_design.example.json`
- `source/config_draft.example.json`
- `source/config_family_task.example.json`
- `source/config_grok_delivery.example.json`
- `source/config_grok_queue.example.json`
- `source/config_inventory.example.json`
- `source/config_native.example.json`
- `source/config_native_finish.example.json`
- `source/config_pipeline.example.json`
- `source/config_structure.example.json`
- `source/config_user_sequence_finish.example.json`
- `source/config_workflow.example.json`
- `source/config_workflow_closeout.example.json`
- `source/config_workspace_archive.example.json`
- `source/copy_sequence_images_sveta_igr_26_2.bat`
- `source/copy_sequence_media_sveta_igr_26_2.bat`
- `source/copy_sequence_media_sveta_igr_26_2.json`
- `source/copy_sequence_media_template.json`
- `source/data`
- `source/deploy_and_run.ps1`
- `source/docs`
- `source/env_baseline_chatgpt_watercolor.json`
- `source/examples`
- `source/hero_definition_Alice.json`
- `source/install_premiere_transition_panel.bat`
- `source/install_project.bat`
- `source/login_chatgpt_debug_profile.bat`
- `source/login_chatgpt_profile.bat`
- `source/login_gemini_profile.bat`
- `source/login_grok_profile.bat`
- `source/main.py`
- `source/main1.py`
- `source/main_change_impact.py`
- `source/main_chatgpt_portrait_batch.py`
- `source/main_cleanup_artifacts.py`
- `source/main_copy_sequence_images.py`
- `source/main_copy_sequence_media_batch.py`
- `source/main_desktop.py`
- `source/main_desktop_pipeline.py`
- `source/main_full_pipeline.py`
- `source/main_full_pipeline_api.py`
- `source/main_grok_batch.py`
- `source/main_grok_pipeline.py`
- `source/main_grok_profile_check.py`
- `source/main_grok_web.py`
- `source/main_hero_definition.py`
- `source/main_human_sequence_report.py`
- `source/main_premiere_alla_client_motion_v02.py`
- `source/main_premiere_alla_first_assembly.py`
- `source/main_premiere_art_task.py`
- `source/main_premiere_import_keep.py`
- `source/main_premiere_sequence_coarse_insert.py`
- `source/main_premiere_sequence_delete_only.py`
- `source/main_premiere_sequence_insert_only.py`
- `source/main_premiere_sequence_replace_only.py`
- `source/main_premiere_sequence_ripple_delete.py`
- `source/main_premiere_short_core.py`
- `source/main_premiere_short_expansion.py`
- `source/main_premiere_task_028_dual_refinement.py`
- `source/main_premiere_task_029_adaptive_animation.py`
- `source/main_premiere_task_030_color_finish.py`
- `source/main_premiere_task_031_art_final.py`
- `source/main_premiere_task_033_fit_pulse_fill.py`
- `source/main_premiere_task_034_single_soft_impulse.py`
- `source/main_premiere_timeline_assembly.py`
- `source/main_premiere_transform_script.py`
- `source/main_premiere_transition_script.py`
- `source/main_project_publication.py`
- `source/main_project_publication_push.py`
- `source/main_project_sequence_batch.py`
- `source/main_scene.py`
- `source/main_sequence_music_first.py`
- `source/main_sequence_optimizer.py`
- `source/main_sequence_presentation.py`
- `source/main_sequence_reports.py`
- `source/main_sequence_trim_review.py`
- `source/main_verify_installation.py`
- `source/main_video_prompt_composer.py`
- `source/main_video_prompt_story.py`
- `source/models`
- `source/open_ai_work_window.bat`
- `source/open_ai_work_window_bookmarks_profile.bat`
- `source/open_ai_work_window_user_chrome.bat`
- `source/premiere_extensions`
- `source/premiere_scripts`
- `source/premiere_sequence_insert_motion_template.json`
- `source/premiere_sequence_motion_template.json`
- `source/project_sequence_batch_Ivan_26_1w_v02.json`
- `source/project_sequence_batch_Ivan_26_1w_v03.json`
- `source/project_sequence_batch_Ivan_26_1w_v03_visible_transitions.json`
- `source/project_sequence_batch_Ivan_26_1w_v04_from_transition_template.json`
- `source/project_sequence_batch_Ivan_26_1w_v10.json`
- `source/project_sequence_batch_alex_26_1.json`
- `source/project_sequence_batch_igor_26_1A.json`
- `source/project_sequence_batch_maya_26_1.json`
- `source/project_sequence_batch_nicol_26_T2.json`
- `source/project_sequence_batch_slava_26_1.json`
- `source/project_sequence_batch_slava_26_1w_v02.json`
- `source/project_sequence_batch_template.json`
- `source/project_sequence_batch_vika_26_2w_v01.json`
- `source/project_sequence_batch_yura_26_1.json`
- `source/project_structure_registry.json`
- `source/pytest.ini`
- `source/requirements-lock-windows-py314.txt`
- `source/requirements.txt`
- `source/run_build_video_structure.bat`
- `source/run_chatgpt_artistic_photo_portret_existing.bat`
- `source/run_chatgpt_pair_batch_existing.bat`
- `source/run_chatgpt_pair_batch_work_window.bat`
- `source/run_chatgpt_portrait_batch.bat`
- `source/run_chatgpt_portrait_batch_debug.bat`
- `source/run_chatgpt_portrait_batch_existing.bat`
- `source/run_chatgpt_portrait_batch_work_window.bat`
- `source/run_chatgpt_style_batch_existing.bat`
- `source/run_chatgpt_style_menu_existing.bat`
- `source/run_chatgpt_watercolor_on_paper_existing.bat`
- `source/run_classify_source_package.bat`
- `source/run_copy_minimal_to_laptop_dir.bat`
- `source/run_copy_sequence_images.bat`
- `source/run_copy_sequence_media_batch.bat`
- `source/run_full_grok_pipeline.bat`
- `source/run_full_grok_pipeline_api.bat`
- `source/run_full_grok_pipeline_local.bat`
- `source/run_full_grok_pipeline_work_window.bat`
- `source/run_gemini_portrait_batch_existing.bat`
- `source/run_grok_automation.bat`
- `source/run_grok_automation_all.bat`
- `source/run_grok_portrait_batch_existing.bat`
- `source/run_grok_queue.bat`
- `source/run_hero_definition.bat`
- `source/run_hero_pipeline.bat`
- `source/run_hero_video_closeout.bat`
- `source/run_integrate_art.bat`
- `source/run_laptop_env_compare.bat`
- `source/run_laptop_env_snapshot.bat`
- `source/run_local_portrait_batch.bat`
- `source/run_openai_portrait_batch.bat`
- `source/run_portrait_draft.bat`
- `source/run_premiere_art_task.bat`
- `source/run_premiere_sequence_motion.bat`
- `source/run_premiere_transform_script.bat`
- `source/run_premiere_transition_script.bat`
- `source/run_prepare_classification_input.bat`
- `source/run_prepare_native_export.bat`
- `source/run_prepare_native_finish.bat`
- `source/run_prepare_plan_animation.bat`
- `source/run_prepare_plan_color.bat`
- `source/run_prepare_plan_transitions.bat`
- `source/run_prepare_public_bundle.bat`
- `source/run_project_publication_push.bat`
- `source/run_project_publication_stage.bat`
- `source/run_project_sequence_batch.bat`
- `source/run_project_sequence_batch_igor_26_1A.bat`
- `source/run_project_sequence_batch_nicol_26_T2.bat`
- `source/run_project_sequence_batch_vika_26_1A.bat`
- `source/run_render_structure_draft.bat`
- `source/run_revise_edit_plan.bat`
- `source/run_sequence_import_and_keep.bat`
- `source/run_sequence_import_and_keep_standalone.bat`
- `source/run_sequence_keep_apply.bat`
- `source/run_sequence_keep_apply_standalone.bat`
- `source/run_sequence_media_import.bat`
- `source/run_sequence_media_import_standalone.bat`
- `source/run_sequence_music_recommendation.bat`
- `source/run_sequence_trim_review.bat`
- `source/run_short_portrait.bat`
- `source/run_verify_installation.bat`
- `source/run_video_prompt_story_export.bat`
- `source/run_video_prompt_story_generate.bat`
- `source/run_video_workflow.bat`
- `source/run_watercolor_package.bat`
- `source/scripts`
- `source/sequence_import_and_keep_template.json`
- `source/sequence_keep_apply_template.json`
- `source/sequence_keep_apply_yotam26_2_min.json`
- `source/sequence_keep_apply_yotam26_2_min_vtr_2.json`
- `source/sequence_keep_apply_yotam26_macro_styles.json`
- `source/sequence_keep_to_new_sequence_template.json`
- `source/sequence_media_import_template.json`
- `source/sequence_media_import_to_new_sequence_template.json`
- `source/sequence_media_import_yotam26_macro_styles.json`
- `source/sequence_media_import_yotam26_part2.json`
- `source/sequence_music_recommendation_Alice.json`
- `source/sequence_trim_review_01.json`
- `source/sequence_trim_review_Alice_1.json`
- `source/sequence_trim_review_Alice_HS_2.json`
- `source/sequence_trim_review_Alice_heuristic_semantic.json`
- `source/sequence_trim_review_Alice_replay_levels.json`
- `source/sequence_trim_review_template.json`
- `source/services`
- `source/setup_project.ps1`
- `source/styles`
- `source/sync_E_to_H.bat`
- `source/sync_H_to_C.bat`
- `source/test`
- `source/test_openai.py`
- `source/tests`
- `source/tools`
- `source/utils`
- `source/video_prompt_composer_config_example.jsonc`
- `source/video_prompt_config.py`
- `source/video_prompt_config_alex_army_travel_two_variants.json`
- `source/video_prompt_config_alex_chronology_two_variants.json`
- `source/video_prompt_config_alex_post_army_family_two_variants.json`
- `source/video_prompt_config_maya_africa_home_two_variants.json`
- `source/video_prompt_request_man_big_river_example.json`
- `source/video_prompt_request_maya_africa_home_two_variants.json`
- `source/video_prompt_request_slava_family_mountains_two_variants.json`
- `source/video_prompt_request_slava_hero_two_variants.json`
- `source/video_prompt_request_slava_volga_example.json`
- `source/video_prompt_request_slava_wedding_two_variants.json`
- `source/video_prompt_story_config.py`
- `source/video_prompt_story_config_alex_krvz.json`
- `source/video_prompt_story_config_alex_krvz_alt.json`
- `source/video_prompt_story_config_edik.json`
- `source/video_prompt_story_config_edik_fun.json`
- `source/video_prompt_story_config_igor_sv_fun.json`
- `source/video_prompt_story_config_igor_sv_lyrical.json`
- `source/video_prompt_story_config_sf_rita_fun.json`
- `source/video_prompt_story_config_sf_rita_romantic.json`
- `source/video_prompt_story_config_sveta_fun.json`
- `source/video_prompt_story_config_sveta_lyrical.json`

## Other Published Documents (reference)

- `docs/BATCH_RUN_HISTORY.md`
- `docs/CHANGE_IMPACT.md`
- `docs/COMPACT_FIRST_RU.md`
- `docs/CREATIVE_FINISH_RU.md`
- `docs/FAMILY_STORAGE_RU.md`
- `docs/FILM_CRITIC_RU.md`
- `docs/FULL_MINIMAL_PRODUCTION_RU.md`
- `docs/GROK_PHOTO_VIDEO_3_PLUS_3_RU.md`
- `docs/GROK_QUEUE_RU.md`
- `docs/GROK_SAFE_SESSIONS_RU.md`
- `docs/GROK_UNIVERSAL_PHOTO_VIDEO_RU.md`
- `docs/HERO_BATCH_PIPELINE_RU.md`
- `docs/HERO_VIDEO_CLOSEOUT_PUBLIC_RU.md`
- `docs/INSTALL_ON_NEW_COMPUTER_RU.md`
- `docs/MINI_LAPTOP_WATERCOLOR.md`
- `docs/NATIVE_FINISH_RU.md`
- `docs/PARAMETER_PROGRAM_BATCH_MATRIX_RU.md`
- `docs/PORTRAIT_MODES_RU.md`
- `docs/PORTRAIT_WORKFLOW_CHOICES_RU.md`
- `docs/PREMIERE_ART_TASKS_031_034_RU.md`
- `docs/PREMIERE_JSON_EDIT_AND_MOTION_RU.md`
- `docs/PREMIERE_TASK_WORKFLOWS_RU.md`
- `docs/PROJECT_OVERVIEW.md`
- `docs/PROJECT_STRUCTURE.html`
- `docs/PROJECT_STRUCTURE.md`
- `docs/PUBLISHING.md`
- `docs/README.md`
- `docs/RECENT_TASK_LESSONS_RU.md`
- `docs/SCOPED_TASK_CLOSEOUT_RU.md`
- `docs/Seedance_2.0_Director.md`
- `docs/USER_EDIT_TO_SHORT_RU.md`
- `docs/USER_EXPANDED_MASTER_RU.md`
- `docs/USER_GUIDE_EN.html`
- `docs/USER_GUIDE_EN.md`
- `docs/USER_GUIDE_RU.html`
- `docs/USER_GUIDE_RU.md`
- `docs/USER_SEQUENCE_FINISH_RU.md`
- `docs/VIDEO_WORKFLOW_2611_RU.md`
- `docs/VIDEO_WORKFLOW_FINAL_HISTORY_RU.md`
- `docs/VIDEO_WORKFLOW_FINAL_RU.md`
- `docs/portrait_styles_tables.md`

## Repository Safety Files

- `.gitignore`
- `CHANGELOG.md`
- `VERSION`

## Machine-Readable Data

- `data/project_snapshot.json`
- `data/project_structure_registry.json`

## Update Workflow

Refresh this repository content from the source project with:

```powershell
python .\main_project_publication.py --target-dir <path-to-local-Memory-to-Video_Agent-clone>
```

The source project also provides `main_change_impact.py` for impact analysis when the codebase changes.

Generated files may be overwritten on the next sync, so direct edits in generated docs should be avoided unless the source project is updated as well.

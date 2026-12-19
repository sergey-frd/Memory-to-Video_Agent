# Project Documentation

- [Опыт последних задач](RECENT_TASK_LESSONS_RU.md) — длительности, происхождение производных, эффекты и нативная проверка.
- [Workflow 2611](VIDEO_WORKFLOW_2611_RU.md) — базовые версии, готовые производные и редактируемая анимация.
- [Универсальное оживление изображения](GROK_UNIVERSAL_PHOTO_VIDEO_RU.md) — одинаковый согласованный промпт и возобновляемая очередь.
- [Точная очистка задач](SCOPED_TASK_CLOSEOUT_RU.md) — реальные пути, архив и сохранение материалов для повторения.

Для новых героев и новых видео прежних героев обязательны [правила 0.4, ART 3, анимации 9 и переходов 10](VIDEO_WORKFLOW_FINAL_RU.md). ART выполняется в приложении ChatGPT; видео — по отдельной команде и согласованному списку через Grok web. Старые автоматические маршруты сначала проверяются на соответствие этим ограничениям.

- [Финальный кинокритик](FILM_CRITIC_RU.md) — включён по умолчанию, фактический native render, один цикл исправлений, перепроверка и остановка перед музыкой.

- [Единое творческое доведение структуры](CREATIVE_FINISH_RU.md) — два прохода агента, совместные Motion/переходы/цвет, музыка после визуального QA; пакет и проверка плана.

- [Доведение пользовательского вертикального монтажа](USER_SEQUENCE_FINISH_RU.md) — индивидуальное кадрирование, Motion, переходы, сохранение Lumetri, manual native QA; границы будущего 16:9.
- [Хранение данных задач](FAMILY_STORAGE_RU.md) — TASK/output, Video Project и проверенный внешний архив.

Каноническая технология: [Family Video Pipeline](VIDEO_WORKFLOW_FINAL_RU.md).
Общая команда — `scripts/run_all.bat TASK_ID --auto`; остановка перед необходимой
нативной операцией Premiere и продолжение `--resume` описаны в руководстве.
WIDE → FULL → независимые MAIN и SHORT → VISUAL FINISH → COLOR → ручной FINAL.

Необязательная художественная ветка: [ручной input → AI-промпты → видео](GROK_QUEUE_RU.md).
Акварели, двойные экспозиции и видео из фотографий можно монтировать вручную.
Автоматическое наполнение input пока не реализовано.

## Основные руководства

- [Канонический Family Video Pipeline после BM26](VIDEO_WORKFLOW_FINAL_RU.md) — AUTO до Premiere, handoff, resume, FULL → MAIN и FULL → SHORT, configurable targets.


- [PORTRAIT_WORKFLOW_CHOICES_RU.md](PORTRAIT_WORKFLOW_CHOICES_RU.md) — выбор цели нового портрета, карта скриптов/JSON, нативные этапы и границы автоматизации.
- [PORTRAIT_MODES_RU.md](PORTRAIT_MODES_RU.md) — реальные параметры и примеры FULL/SHORT.

- [COMPACT_FIRST_RU.md](COMPACT_FIRST_RU.md) — DEPRECATED: прежняя компактная сборка; справка для старых запусков.

- [FULL_MINIMAL_PRODUCTION_RU.md](FULL_MINIMAL_PRODUCTION_RU.md) — DEPRECATED: прежний FULL → LOCK → MINIMAL; справка для старых запусков.

- [USER_GUIDE_RU.md](USER_GUIDE_RU.md) — руководство пользователя на русском.
- [USER_GUIDE_EN.md](USER_GUIDE_EN.md) — English user guide.
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) — архитектура и карта подсистем.
- [PARAMETER_PROGRAM_BATCH_MATRIX_RU.md](PARAMETER_PROGRAM_BATCH_MATRIX_RU.md) — параметр → программа → batch → результат, включая import/KEEP и оба Premiere Motion JSON-режима.
- [PREMIERE_JSON_EDIT_AND_MOTION_RU.md](PREMIERE_JSON_EDIT_AND_MOTION_RU.md) — frame-exact модификация Premiere sequence, intrinsic Motion и sequence-range insert с полными JSON-примерами.
- [portrait_styles_tables.md](portrait_styles_tables.md) — таблица `name` / `slug` для полного portrait-банка.

- [PREMIERE_TASK_WORKFLOWS_RU.md](PREMIERE_TASK_WORKFLOWS_RU.md) — специализированные TASK_019–030/Alla, точный CLI, ограничения JSON, backup и QA.
- [JSON-примеры](../source/examples/premiere/) и [PowerShell-примеры](../source/examples/scripts/) — подготовка новых сценариев без запуска записи проекта по умолчанию.

## Эксплуатация

- [BATCH_RUN_HISTORY.md](BATCH_RUN_HISTORY.md) — уникальные примеры batch-запусков.
- [PUBLISHING.md](PUBLISHING.md) — публикация проекта.
- [MINI_LAPTOP_WATERCOLOR.md](MINI_LAPTOP_WATERCOLOR.md) — запуск на mini-laptop.
- [Seedance_2.0_Director.md](Seedance_2.0_Director.md) — требования Seedance.

## Производные документы

- `USER_GUIDE_EN.html`, `USER_GUIDE_RU.html`, `PROJECT_STRUCTURE.html` — HTML-представления канонических Markdown. Обновление: `node tools/render_documentation.mjs` (нужен пакет `marked`; альтернативно `--marked-module <absolute-path-to-marked.esm.js>`). Генератор использует существующий CSS и не обращается к сети.
- `PROJECT_OVERVIEW.md`, `CHANGE_IMPACT.md` — генерируются публикационным pipeline.

В корне репозитория остаются только `README.md` и `CHANGELOG.md`.

## Выпуск 2026.08.31.01: перенос установки и ART

- [Установка той же версии на ноутбуке](INSTALL_ON_NEW_COMPUTER_RU.md).
- [TASK_031–034: конфигурации, native JSX, QA и ограничения](PREMIERE_ART_TASKS_031_034_RU.md).
- `main_premiere_art_task.py` / `utils/premiere_art_runtime.py` — общий безопасный запуск; `premiere_scripts/task032/` — код Adobe без медиа.
- `setup_project.ps1`, `requirements-lock-windows-py314.txt`, `main_verify_installation.py` — установка и проверка окружения.

## Архивирование и подготовка публикации

- [Завершение видеозадания](HERO_VIDEO_CLOSEOUT_PUBLIC_RU.md): команды, сохранность файлов, ручной перенос медиа и проверка пакета.
- `run_hero_video_closeout.bat` — план → архив → проверка → очистка.
- `run_prepare_public_bundle.bat <новая-папка>` — локальная сборка и аудит без Git-операций.
- [Публикация](PUBLISHING.md) — отдельный публичный пакет и история Git.

- [Подготовка входа классификации](CLASSIFICATION_INPUT_RU.md) — инвентаризация sequence, изображения и обзорные кадры видео.

- [Объединённая batch-технология](HERO_BATCH_PIPELINE_RU.md).


## Общая технология с редакциями и остановками

**DEPRECATED для новых family TASK:** `run_video_workflow.bat`: начальный pipeline до 720p, повторяемые редакции, утверждение монтажа, нативный экспорт, анимация, переходы и приёмка. Полная инструкция и параметры: [VIDEO_WORKFLOW_FINAL_RU.md](VIDEO_WORKFLOW_FINAL_RU.md). Состояние сохраняется; операции Premiere выполняются через подготовленный JSX с последующим возобновлением сценария.

- [CLASSIFICATION_INPUT_RU.md](CLASSIFICATION_INPUT_RU.md) — параметризованные WC/DE, классификация готовых ART и накопление каталога.
- [VIDEO_WORKFLOW_FINAL_RU.md](VIDEO_WORKFLOW_FINAL_RU.md) — актуальный общий видеопроцесс.

- [Режимы портрета для любого героя: поля, зависимости и примеры](PORTRAIT_MODES_RU.md)


- [GROK_SAFE_SESSIONS_RU.md](GROK_SAFE_SESSIONS_RU.md) — сохранение результатов и пропуск повторов.

- [Пользовательский монтаж → мягкий творческий проход → вертикальный шорт](USER_EDIT_TO_SHORT_RU.md).

- [Grok: видео по фотографии 3 + 3 секунды](GROK_PHOTO_VIDEO_3_PLUS_3_RU.md) — задание с основным и альтернативным ракурсами, переходом и списком исходных изображений.

# Superpowers Core System

Это правило интегрирует навыки из репозитория `obra/superpowers` в экосистему Antigravity.

## Основное правило
Перед выполнением задач, связанных с кодингом, дебагом, дизайном или планированием, агент должен проверить директорию `~/.gemini/skills/superpowers/`.

Если задача требует высокого качества или сложности (Balanced/Thorough Mode), соответствующие навыки ДОЛЖНЫ быть применены.

## Приоритет навыков
1. **Процессные навыки (brainstorming, debugging)** — определяют подход.
2. **Исполнительские навыки (writing-plans, test-driven-development)** — направляют реализацию.

## Интеграция с воркфлоу
Вы можете вызывать ключевые навыки через команды:
- `/brainstorm` -> `superpowers/brainstorming`
- `/write-plan` -> `superpowers/writing-plans`
- `/execute-plan` -> `superpowers/executing-plans`

Использование навыков настоятельно рекомендуется для обеспечения высокого качества разработки.

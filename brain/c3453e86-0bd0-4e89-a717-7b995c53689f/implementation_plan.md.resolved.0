# NERSS Project - Telegram Mini App Initial Setup

Bootstrap the NERSS project with a scalable Telegram Bot (aiogram 3.x) and a modern Mini App (Vite + React) foundation, tailored for "Optovik Group" B2B/E-commerce needs.

## Proposed Changes

### [Backend] Bot Component `/bot`
Initialize the aiogram 3.x bot structure.
- #### [NEW] [main.py](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Antigravity/PRJ/NERSS/bot/main.py)
  Entry point for the bot.
- #### [NEW] [config.py](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Antigravity/PRJ/NERSS/bot/config.py)
  Settings management using Pydantic.
- #### [NEW] [handlers/](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Antigravity/PRJ/NERSS/bot/handlers/)
  Directory for feature-based routers.

### [Frontend] Mini App Component `/web`
Initialize the Vite + React frontend.
- #### [NEW] [index.html](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Antigravity/PRJ/NERSS/web/index.html)
  Basic structure with Telegram WebApp script.
- #### [NEW] [package.json](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Antigravity/PRJ/NERSS/web/package.json)
  Frontend dependencies.

### [Environment] Configuration
- #### [NEW] [.env.example](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Antigravity/PRJ/NERSS/.env.example)
  Template for environment variables.
- #### [NEW] [requirements.txt](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Antigravity/PRJ/NERSS/requirements.txt)
  Python dependencies.

## Verification Plan

### Automated Tests
- `pytest` for bot handlers (mocking aiogram).
- `vitest` for frontend components.

### Manual Verification
- Run `python -m bot.main` and verify the bot responds to `/start`.
- Run `npm run dev` in `/web` and check the Mini App renders in browser.
- Verify the "Open Mini App" button appears and works in Telegram (after setting up a tunnel like ngrok).

### `Telegram Bot` Plan

**1. Problem Statement**
*We want a Telegram bot that receives PDF files and uploads them to the reMarkable tablet via the existing Google Drive integration.*

**2. Solution Approach**
*Use `python-telegram-bot` library with polling mode. When a PDF is received from an allowed user, download it and pass to the existing `Uploader` class. Environment variables for secrets (bot token, allowed users).*

**3. Key Considerations, Sharp Edges & Nasty Bugs**
- Must restrict to allowed users (security)
- Bot token must never be committed to git
- `python-telegram-bot` v20+ is async - need to handle async/sync boundary with `Uploader`
- For VPS: need to run as a systemd service for persistence
- Google OAuth token (`token.json`) needs to be generated locally first (requires browser)

**4. Decision Log**
| Date | Decision | Reasoning |
|------|----------|-----------|
| 2024-12-08 | Environment variables for secrets | Standard for deployment, easy to set in systemd service |
| 2024-12-08 | Polling over webhook | Simpler for personal use, no HTTPS setup needed |

**5. Implementation Plan**

1. **Create bot skeleton with user filtering**
   a. Load config from environment variables (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_ALLOWED_USERS`)
   b. Create `Application` with `MessageHandler` for documents
   c. Add user whitelist filter

2. **Implement PDF handler**
   a. Check if document is PDF (by mime_type)
   b. Download to temp file
   c. Upload via `Uploader.upload()`
   d. Reply with success/failure message
   e. Clean up temp file

3. **Add run script for VPS deployment**
   a. Create `run_bot.py` entry point
   b. Document systemd service setup in README

4. **Test manually**
   a. Run bot locally
   b. Send a PDF via Telegram
   c. Verify it appears on reMarkable

5. **Final Review**
   a. Check for dead code
   b. Update `repo_guide.md`
   c. Ensure clean API

**6. References**
- [python-telegram-bot docs](https://docs.python-telegram-bot.org/en/stable/)
- [python-telegram-bot echobot example](https://github.com/python-telegram-bot/python-telegram-bot/blob/master/examples/echobot.py)
- [Telegram BotFather](https://t.me/botfather) - to create the bot and get token

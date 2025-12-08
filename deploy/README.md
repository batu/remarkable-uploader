# Deploying to Hetzner VPS

## Prerequisites

1. A Hetzner VPS (CX11 or similar - 1 vCPU, 2GB RAM is enough)
2. SSH access to the server
3. Your Telegram bot token from @BotFather
4. Google Drive `settings.yaml` and `credentials.json` configured

## Quick Setup

### 1. Install uv on the server

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source ~/.bashrc  # or restart shell
```

### 2. Clone and setup

```bash
git clone https://github.com/yourusername/remarkable_uploader.git
cd remarkable_uploader
uv sync
```

### 3. Create .env file

```bash
cat > .env << 'EOF'
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_ALLOWED_USERS=your_telegram_user_id
SETTINGS_PATH=settings.yaml
LOG_LEVEL=INFO
EOF
```

### 4. Copy Google Drive credentials

Copy your `settings.yaml` and `credentials.json` to the server:

```bash
# From your local machine
scp settings.yaml credentials.json user@your-server:~/remarkable_uploader/
```

### 5. Test run

```bash
uv run main.py
```

## Production Setup with Systemd

### 1. Create systemd service

```bash
sudo nano /etc/systemd/system/remarkable-bot.service
```

Paste this (adjust paths):

```ini
[Unit]
Description=reMarkable Uploader Telegram Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/home/your_username/remarkable_uploader
ExecStart=/home/your_username/.local/bin/uv run main.py
Restart=always
RestartSec=10
Environment=PATH=/home/your_username/.local/bin:/usr/bin

[Install]
WantedBy=multi-user.target
```

### 2. Enable and start

```bash
sudo systemctl daemon-reload
sudo systemctl enable remarkable-bot
sudo systemctl start remarkable-bot
```

### 3. Check status

```bash
sudo systemctl status remarkable-bot
sudo journalctl -u remarkable-bot -f  # Follow logs
```

## Updating

```bash
cd ~/remarkable_uploader
git pull
uv sync
sudo systemctl restart remarkable-bot
```

## Troubleshooting

### Check logs
```bash
sudo journalctl -u remarkable-bot -n 100
```

### Restart bot
```bash
sudo systemctl restart remarkable-bot
```

### WeasyPrint dependencies
WeasyPrint needs some system libraries:
```bash
sudo apt install libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev libcairo2
```

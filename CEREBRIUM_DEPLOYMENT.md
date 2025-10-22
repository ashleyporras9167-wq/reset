# Cerebrium Deployment Guide

## Prerequisites

1. **Cerebrium Account**: Sign up at [https://www.cerebrium.ai/](https://www.cerebrium.ai/)
2. **Cerebrium CLI**: Install the Cerebrium CLI tool
3. **Telegram Bot Token**: Get your bot token from [@BotFather](https://t.me/BotFather)

> **Windows Note**: If `cerebrium` commands don't work, use `python -m cerebrium` instead (e.g., `python -m cerebrium login`)

## Installation Steps

### 1. Install Cerebrium CLI

```bash
pip install cerebrium
```

### 2. Login to Cerebrium

```bash
cerebrium login
```

**Windows Users:** If you get a "command not found" error, use:
```bash
python -m cerebrium login
```

Follow the prompts to authenticate with your Cerebrium account (a browser window will open).

### 3. Configure Environment Variables

Edit the `cerebrium.toml` file and add your bot token in the `[cerebrium.env]` section:

```toml
[cerebrium.env]
TELEGRAM_BOT_TOKEN = "your_bot_token_here"
# Optional: Add these if you're using force join
# FORCE_CHANNEL_ID = "-1002346252889"
# FORCE_GROUP_ID = "-1002987857677"
# FORCE_CHANNEL_INVITE_LINK = "https://t.me/+your_channel_link"
# FORCE_GROUP_INVITE_LINK = "https://t.me/+your_group_link"
```

**Important**: Uncomment the optional variables if you want to enable the force join feature.

### 4. Deploy to Cerebrium

From your project directory:

```bash
# Standard (Linux/Mac)
cerebrium deploy

# Windows (if cerebrium not in PATH)
python -m cerebrium deploy
```

The deployment process will:
- Package your application
- Upload to Cerebrium
- Install dependencies from `requirements.txt`
- Start your Telegram bot

### 5. Monitor Your Deployment

```bash
# View logs
cerebrium logs instagram-reset-bot
# Windows: python -m cerebrium logs instagram-reset-bot

# Check deployment status
cerebrium list
# Windows: python -m cerebrium list

# View deployment details
cerebrium describe instagram-reset-bot
# Windows: python -m cerebrium describe instagram-reset-bot
```

## Configuration Details

### cerebrium.toml

The `cerebrium.toml` file contains your deployment configuration:

```toml
[cerebrium.deployment]
name = "instagram-reset-bot"
python_version = "3.11"
include = ["./*", "telegram_bot.py", "requirements.txt"]
exclude = ["*.pyc", "__pycache__", ".git", ".env"]

[cerebrium.hardware]
cpu = 1
memory = 1.0
compute = "CPU"

[cerebrium.scaling]
min_replicas = 1
max_replicas = 1
cooldown = 60
```

**Key settings:**
- **name**: Your deployment name (must be unique)
- **python_version**: Python 3.11 (recommended)
- **cpu**: 1 CPU core (sufficient for Telegram bot)
- **memory**: 1GB RAM
- **min_replicas**: 1 (keeps bot always running)
- **max_replicas**: 1 (bot only needs one instance)

## Important Notes

### Pricing
- Cerebrium charges based on:
  - **Compute time**: Pay for actual usage
  - **Memory**: 1GB RAM allocation
  - **Replicas**: Keeping min_replicas=1 ensures 24/7 uptime
- Check [Cerebrium Pricing](https://www.cerebrium.ai/pricing) for current rates

### Data Persistence
- **Warning**: Cerebrium is serverless - files may not persist between deployments
- `bot_data.json` and `users.json` will reset on redeploy
- For persistent storage, consider:
  - External database (PostgreSQL, MongoDB)
  - Cloud storage (S3, Google Cloud Storage)
  - Cerebrium's data persistence features (if available)

### Continuous Deployment
- To redeploy after code changes:
  ```bash
  cerebrium deploy
  ```
- Or set up GitHub Actions for automatic deployment

### Logs and Debugging
```bash
# Real-time logs
cerebrium logs instagram-reset-bot --follow

# Last 100 log lines
cerebrium logs instagram-reset-bot --tail 100

# Filter logs
cerebrium logs instagram-reset-bot --filter "ERROR"
```

## Updating Your Bot

1. Make changes to your code or `cerebrium.toml`
2. Test locally if needed
3. Deploy the update:
   ```bash
   cerebrium deploy
   # Windows: python -m cerebrium deploy
   ```

## Managing Environment Variables

Environment variables are managed in the `cerebrium.toml` file under `[cerebrium.env]`.

### Add a new environment variable:
1. Edit `cerebrium.toml`
2. Add to the `[cerebrium.env]` section:
   ```toml
   [cerebrium.env]
   TELEGRAM_BOT_TOKEN = "your_token"
   NEW_VARIABLE = "value"
   ```
3. Redeploy: `cerebrium deploy`

### Update an environment variable:
1. Edit the value in `cerebrium.toml`
2. Redeploy: `cerebrium deploy`

### Remove an environment variable:
1. Delete the line from `cerebrium.toml`
2. Redeploy: `cerebrium deploy`

## Troubleshooting

### Bot doesn't start
1. Check logs:
   ```bash
   cerebrium logs instagram-reset-bot
   # Windows: python -m cerebrium logs instagram-reset-bot
   ```
2. Verify environment variables are set in `cerebrium.toml`
3. Ensure `requirements.txt` has all dependencies
4. Check `cerebrium.toml` configuration is valid

### Deployment fails
- Verify you're logged in: `cerebrium login`
- Check your Cerebrium account has sufficient credits
- Ensure project name is unique
- Review error messages in deployment output

### Bot goes offline
- Check if min_replicas is set to 1
- Verify deployment is active: `cerebrium list`
- Review logs for errors

### Environment variables not working
- Ensure variables are set in `cerebrium.toml` under `[cerebrium.env]`
- Don't use `.env` file - use `cerebrium.toml`
- Redeploy after changing environment variables: `cerebrium deploy`

### Data loss between deployments
- This is expected - Cerebrium is serverless
- Implement external database for persistence
- Consider using Cerebrium's storage solutions

## Alternative: Using Docker

If you prefer Docker deployment:

1. Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

2. Update `cerebrium.toml`:
```toml
[cerebrium.deployment]
docker_base_image = "python:3.11-slim"
```

## Stopping Your Deployment

To stop the bot and avoid charges:

```bash
cerebrium delete instagram-reset-bot
```

## Support

- **Cerebrium Docs**: [https://docs.cerebrium.ai/](https://docs.cerebrium.ai/)
- **Cerebrium Discord**: Join for community support
- **GitHub Issues**: Report project-specific issues

## Comparison with Other Platforms

**Cerebrium vs Render:**
- ✅ Better for ML/AI workloads
- ✅ Pay-per-use pricing
- ⚠️ Requires careful configuration for persistent bots
- ⚠️ Data persistence needs external solutions

**Best For:**
- Projects needing GPU acceleration
- Serverless deployments
- Pay-as-you-go pricing model
- Scalable AI/ML applications

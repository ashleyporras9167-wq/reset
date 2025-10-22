# Railway Deployment Guide

## Why Railway?
- ✅ **Free Tier**: $5/month free credit (enough for a small bot)
- ✅ **Long-Running Processes**: Perfect for polling bots
- ✅ **Simple Setup**: Deploy in minutes
- ✅ **Auto-Deploy**: Connects to Git for automatic deployments

## Quick Deployment Steps

### 1. Create Railway Account
1. Go to [railway.app](https://railway.app/)
2. Sign up with GitHub (recommended)

### 2. Deploy Your Bot

**Option A: Deploy from GitHub (Recommended)**
1. Push your code to GitHub
2. Go to [railway.app/new](https://railway.app/new)
3. Click **"Deploy from GitHub repo"**
4. Select your repository
5. Railway will auto-detect Python and deploy

**Option B: Deploy with Railway CLI**
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Initialize project
railway init

# Deploy
railway up
```

### 3. Add Environment Variables

In your Railway project dashboard:

1. Go to your project → **Variables** tab
2. Add these variables:

```
TELEGRAM_BOT_TOKEN=8313843835:AAFEMpVUU1cDoMoilr0zIhHp2EntpzrVY7I
FORCE_CHANNEL_ID=-1002346252889
FORCE_GROUP_ID=-1002987857677
FORCE_CHANNEL_INVITE_LINK=https://t.me/+zGbzFTa1fXk2NTQ1
FORCE_GROUP_INVITE_LINK=https://t.me/+uARpcl6AXKBlM2M1
```

3. Click **Save** - Railway will automatically redeploy

### 4. Monitor Your Bot

- **Logs**: Click on your service → **Deployments** → View logs
- **Metrics**: Monitor CPU/Memory usage in the dashboard
- **Status**: Green = running, Red = crashed

## Configuration Files

Railway uses `Procfile` to know how to start your app:
```
worker: python telegram_bot.py
```

## Pricing

**Free Tier:**
- $5 worth of usage per month
- No credit card required
- Enough for a small bot running 24/7

**Usage Estimate:**
- Small bot: ~$2-3/month
- You get $5 free = plenty for your bot

## Troubleshooting

### Bot doesn't start
1. Check logs in Railway dashboard
2. Verify environment variables are set
3. Ensure `requirements.txt` is complete

### Bot crashes
- Check logs for Python errors
- Verify bot token is correct
- Check if you have enough free credits

### Need more resources
- Upgrade to Pro plan ($5/month base + usage)
- Increase memory/CPU in settings

## Advantages Over Cerebrium

| Feature | Railway | Cerebrium |
|---------|---------|-----------|
| Polling Bots | ✅ Perfect | ❌ Not suitable |
| Long-Running | ✅ Yes | ❌ Serverless only |
| Free Tier | ✅ $5/month | ❌ Pay-per-use |
| Easy Setup | ✅ 5 minutes | ⚠️ Complex |

## Migration from Cerebrium

Your bot is already configured for Railway - just:
1. Push to GitHub
2. Connect to Railway
3. Add environment variables
4. Done!

## Support

- **Railway Docs**: [docs.railway.app](https://docs.railway.app/)
- **Discord**: [railway.app/discord](https://railway.app/discord)
- **Status**: [status.railway.app](https://status.railway.app/)

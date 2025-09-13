# Discord Payment Bot - Render Deployment Guide

This guide will help you deploy your Discord payment bot to Render.

## Prerequisites

1. **Discord Bot Token**: Get this from the [Discord Developer Portal](https://discord.com/developers/applications)
2. **Stripe Keys**: Get these from your [Stripe Dashboard](https://dashboard.stripe.com/)
3. **GitHub Repository**: Your code should be in a GitHub repository
4. **Render Account**: Sign up at [render.com](https://render.com)

## Step 1: Prepare Your Repository

Make sure your repository contains these files:
- `bot.py` - Main bot code
- `config.py` - Configuration management
- `requirements.txt` - Python dependencies
- `render.yaml` - Render deployment configuration
- `Procfile` - Process definition
- `.env` - Environment variables (local only, don't commit this)

## Step 2: Deploy to Render

### Option A: Using render.yaml (Recommended)

1. **Connect GitHub Repository**:
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New +" → "Blueprint"
   - Connect your GitHub repository
   - Select your repository

2. **Configure Environment Variables**:
   - In the Render dashboard, go to your service
   - Navigate to "Environment" tab
   - Add these environment variables:
     - `DISCORD_BOT_TOKEN`: Your Discord bot token
     - `STRIPE_SECRET_KEY`: Your Stripe secret key
     - `STRIPE_PUBLISHABLE_KEY`: Your Stripe publishable key

3. **Deploy**:
   - Render will automatically detect the `render.yaml` file
   - Click "Apply" to deploy

### Option B: Manual Configuration

1. **Create New Service**:
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New +" → "Background Worker"
   - Connect your GitHub repository

2. **Configure Service**:
   - **Name**: `discord-payment-bot`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
   - **Plan**: Free (or upgrade as needed)

3. **Set Environment Variables**:
   - Add the same environment variables as in Option A

## Step 3: Verify Deployment

1. **Check Logs**:
   - Go to your service in Render dashboard
   - Click on "Logs" tab
   - Look for: `Bot has connected to Discord!`

2. **Test Bot**:
   - In your Discord server, try: `!ping`
   - You should get a response with latency

3. **Test Payment Command**:
   - As an admin, try: `!payment £5.99`
   - This should create a payment link

## Important Notes

### Security
- Never commit your `.env` file to GitHub
- Use Render's environment variables for production secrets
- Keep your Stripe keys secure

### Bot Permissions
Make sure your Discord bot has these permissions:
- Send Messages
- Embed Links
- Read Message History
- Use Slash Commands (if applicable)

### Stripe Configuration
- Use test keys (`sk_test_` and `pk_test_`) for development
- Use live keys (`sk_live_` and `pk_live_`) for production
- Configure webhook endpoints if needed

## Troubleshooting

### Common Issues

1. **Bot doesn't start**:
   - Check environment variables are set correctly
   - Verify Discord bot token is valid
   - Check logs for error messages

2. **Payment links don't work**:
   - Verify Stripe keys are correct
   - Check Stripe dashboard for errors
   - Ensure webhook endpoints are configured

3. **Permission errors**:
   - Make sure bot has necessary Discord permissions
   - Check if user has admin permissions for payment command

### Getting Help

- Check Render logs for detailed error messages
- Verify all environment variables are set
- Test locally first with your `.env` file
- Check Discord and Stripe documentation

## Monitoring

- **Render Dashboard**: Monitor service health and logs
- **Discord**: Check bot status in your server
- **Stripe Dashboard**: Monitor payments and webhooks

Your bot should now be running 24/7 on Render! 🚀

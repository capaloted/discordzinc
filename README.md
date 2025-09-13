# Discord Payment Bot

A Discord bot that creates Stripe payment links when administrators use the `!payment` command.

## Features

- **Admin-only payment commands**: Only users with administrator permissions can create payment links
- **Automatic message deletion**: The original command message is deleted for privacy
- **Stripe integration**: Creates secure payment links using Stripe Checkout
- **Multiple currency support**: Supports £, $, and € symbols
- **Error handling**: Comprehensive error handling with user-friendly messages

## Setup

### 1. Create a Discord Bot

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section
4. Click "Add Bot"
5. Copy the bot token (you'll need this later)
6. Under "Privileged Gateway Intents", enable "Message Content Intent"

### 2. Create a Stripe Account

1. Go to [Stripe](https://stripe.com) and create an account
2. Get your API keys from the Dashboard
3. Use test keys for development (they start with `sk_test_` and `pk_test_`)

### 3. Configure the Bot

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` with your tokens:
   ```
   DISCORD_BOT_TOKEN=your_discord_bot_token_here
   STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key_here
   STRIPE_PUBLISHABLE_KEY=pk_test_your_stripe_publishable_key_here
   ```

### 4. Install Dependencies

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 5. Invite Bot to Server

1. In Discord Developer Portal, go to OAuth2 > URL Generator
2. Select scopes: `bot`
3. Select permissions: `Send Messages`, `Manage Messages`, `Embed Links`
4. Copy the generated URL and open it in your browser
5. Select your server and authorize the bot

### 6. Run the Bot

```bash
source .venv/bin/activate
python bot.py
```

## Usage

### Payment Command

Only users with administrator permissions can use this command:

```
!payment £5.99
!payment $10.50
!payment €15.00
```

The bot will:
1. Delete your original message
2. Create a Stripe payment link
3. Send an embed with the payment link

### Other Commands

- `!ping` - Check if the bot is responding

## Security Notes

- The bot requires administrator permissions to create payment links
- Original command messages are automatically deleted
- Payment links expire after 24 hours
- Uses Stripe's secure checkout system

## Troubleshooting

### Bot doesn't respond to commands
- Make sure the bot has the "Message Content Intent" enabled
- Check that the bot has the required permissions in your server

### Payment links don't work
- Verify your Stripe API keys are correct
- Make sure you're using test keys for development
- Check the Stripe dashboard for any errors

### Permission errors
- Only users with administrator permissions can use the `!payment` command
- Make sure the bot has the required permissions in your server

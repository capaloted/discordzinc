import os
import re
import discord
from discord.ext import commands
import stripe
from config import validate_config, STRIPE_SECRET_KEY

# Configure Stripe
stripe.api_key = STRIPE_SECRET_KEY

# Bot configuration
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')

@bot.command(name='payment')
@commands.has_permissions(administrator=True)
async def create_payment(ctx, amount: str):
    """
    Create a Stripe payment link for the specified amount.
    Only administrators can use this command.
    Usage: !payment £5.99
    """
    try:
        # Extract amount from the command (remove £ symbol and convert to float)
        amount_str = amount.replace('£', '').replace('$', '').replace('€', '')
        amount_float = float(amount_str)
        
        # Convert to cents for Stripe (multiply by 100)
        amount_cents = int(amount_float * 100)
        
        # Create Stripe checkout session
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'gbp',
                    'product_data': {
                        'name': f'Payment for {ctx.author.display_name}',
                        'description': f'Payment of £{amount_float:.2f}',
                    },
                    'unit_amount': amount_cents,
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=f'https://discord.com/channels/{ctx.guild.id}/{ctx.channel.id}?payment=success',
            cancel_url=f'https://discord.com/channels/{ctx.guild.id}/{ctx.channel.id}?payment=cancelled',
        )
        
        # Delete the original command message
        await ctx.message.delete()
        
        # Send the payment link
        embed = discord.Embed(
            title="💳 Payment Request",
            description=f"**Amount:** £{amount_float:.2f}\n**Requested by:** {ctx.author.mention}",
            color=0x00ff00
        )
        embed.add_field(
            name="Payment Link", 
            value=f"[Click here to pay £{amount_float:.2f}]({checkout_session.url})", 
            inline=False
        )
        embed.set_footer(text="This link will expire in 24 hours")
        
        await ctx.send(embed=embed)
        
    except ValueError:
        # Delete the original message even if there's an error
        await ctx.message.delete()
        error_embed = discord.Embed(
            title="❌ Invalid Amount",
            description="Please provide a valid amount (e.g., £5.99, $10.50, €15.00)",
            color=0xff0000
        )
        await ctx.send(embed=error_embed, delete_after=10)
        
    except stripe.error.StripeError as e:
        # Delete the original message even if there's an error
        await ctx.message.delete()
        error_embed = discord.Embed(
            title="❌ Payment Error",
            description=f"Failed to create payment link: {str(e)}",
            color=0xff0000
        )
        await ctx.send(embed=error_embed, delete_after=10)
        
    except Exception as e:
        # Delete the original message even if there's an error
        await ctx.message.delete()
        error_embed = discord.Embed(
            title="❌ Unexpected Error",
            description=f"An unexpected error occurred: {str(e)}",
            color=0xff0000
        )
        await ctx.send(embed=error_embed, delete_after=10)

@create_payment.error
async def payment_error(ctx, error):
    """Handle errors for the payment command"""
    if isinstance(error, commands.MissingPermissions):
        await ctx.message.delete()
        error_embed = discord.Embed(
            title="❌ Permission Denied",
            description="You need administrator permissions to use this command.",
            color=0xff0000
        )
        await ctx.send(embed=error_embed, delete_after=10)
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.message.delete()
        error_embed = discord.Embed(
            title="❌ Missing Amount",
            description="Please specify an amount (e.g., !payment £5.99)",
            color=0xff0000
        )
        await ctx.send(embed=error_embed, delete_after=10)

@bot.command(name='ping')
async def ping(ctx):
    """Check if the bot is responding"""
    await ctx.send(f'Pong! Latency: {round(bot.latency * 1000)}ms')

if __name__ == '__main__':
    # Validate configuration
    if not validate_config():
        exit(1)
    
    # Import DISCORD_BOT_TOKEN from config after validation
    from config import DISCORD_BOT_TOKEN
    bot.run(DISCORD_BOT_TOKEN)

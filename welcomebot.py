import discord
import os

# --- 1. SET UP INTENTS ---
# We need the 'members' intent to see when new users join
intents = discord.Intents.default()
intents.members = True

# Create the bot client
client = discord.Client(intents=intents)

# --- 2. READ ENVIRONMENT VARIABLES FROM RENDER ---
# This securely gets the variables you set in the Render "Environment" tab
BOT_TOKEN = os.environ.get('BOT_TOKEN')
WELCOME_CHANNEL_ID = os.environ.get('CHANNEL_ID')

# --- 3. ON_READY EVENT ---
# This runs when your bot successfully connects to Discord
@client.event
async def on_ready():
    print(f'Bot is online! Logged in as {client.user}')
    
    # Check if the channel ID is valid
    if WELCOME_CHANNEL_ID:
        try:
            # Try to fetch the channel to make sure it exists and bot has access
            channel = await client.fetch_channel(int(WELCOME_CHANNEL_ID))
            print(f'Successfully connected to welcome channel: #{channel.name}')
        except (discord.NotFound, discord.Forbidden):
            print(f"ERROR: Cannot find or access channel with ID {WELCOME_CHANNEL_ID}.")
            print("Please check your CHANNEL_ID variable and bot permissions.")
        except ValueError:
            print(f"ERROR: CHANNEL_ID '{WELCOME_CHANNEL_ID}' is not a valid number.")
    else:
        print("ERROR: CHANNEL_ID environment variable is not set.")

# --- 4. ON_MEMBER_JOIN EVENT ---
# This runs every time a new user joins the server
@client.event
async def on_member_join(member):
    print(f'New member "{member.name}" has joined.')

    # Check if the Welcome Channel ID was set
    if not WELCOME_CHANNEL_ID:
        print("Cannot send welcome message: CHANNEL_ID is not set.")
        return
        
    try:
        # Get the channel object
        channel = client.get_channel(int(WELCOME_CHANNEL_ID))
        
        if channel:
            # Customize your welcome message here
            welcome_message = f"""
            

Welcome to the server, {member.mention}! 🎉

We're excited to have you here. To claim your **$WLT**, please follow these steps:
1.  First, we'd love to know more about you! Please make a self-introduction in the `#self-introduction` channel.
2.  Sign up on https://randseed.org. If you are an existing user, please skip this step
2.  **Go to** the `#$wlt` channel.
3.  **Type your username on randseed.org**.
If you have any questions, feel free to ask in `#support`!
            """
            
            # Send the message
            await channel.send(welcome_message)
            print(f"Sent welcome message to {member.name} in #{channel.name}")
        else:
            print(f"ERROR: Could not find channel with ID {WELCOME_CHANNEL_ID} to send message.")
            
    except (discord.Forbidden):
        print(f"ERROR: Bot does not have permission to send messages in channel {WELCOME_CHANNEL_ID}.")
    except Exception as e:
        print(f"An error occurred while sending welcome message: {e}")

# --- 5. RUN THE BOT ---
# This starts the bot
if not BOT_TOKEN:
    print("ERROR: BOT_TOKEN environment variable is not found. Bot cannot start.")
else:
    try:
        client.run(BOT_TOKEN)
    except discord.errors.LoginFailure:
        print("ERROR: Invalid BOT_TOKEN. Please check your token in Render.")
    except discord.errors.PrivilegedIntentsRequired:
        print("ERROR: Server Members Intent is not enabled in the Discord Developer Portal.")

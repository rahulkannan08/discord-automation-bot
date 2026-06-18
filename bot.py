import os
import discord
from discord.ext import commands
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()

OWNER_USER_ID = int(os.getenv("OWNER_USER_ID"))
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.messages = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command(name="cleanup6h")
async def cleanup6h(ctx, user_id: int):

    if ctx.author.id != OWNER_USER_ID:
        return

    start_time = datetime.now(timezone.utc) - timedelta(hours=6)

    deleted = 0
    found_logs = []

    await ctx.send("Scanning messages...")

    me = ctx.guild.me

    channels = list(ctx.guild.text_channels)
    channels.extend(ctx.guild.threads)

    for channel in channels:

        perms = channel.permissions_for(me)

        if not (perms.view_channel and perms.read_message_history):
            continue

        try:
            async for msg in channel.history(limit=None):

                if msg.created_at < start_time:
                    break

                if msg.author.id == user_id:

                    found_logs.append(
                        f"[{channel.name}] {msg.created_at.strftime('%H:%M:%S')} - {msg.content}"
                    )

                    try:
                        await msg.delete()
                        deleted += 1
                    except Exception:
                        pass

        except Exception as e:
            print(f"Error in {getattr(channel, 'name', 'unknown')}: {e}")

    await ctx.send(f"Deleted {deleted} messages.")

    if found_logs:
        log_text = "\n".join(found_logs[:15])
        await ctx.send(f"Recent activity (last 6h):\n```{log_text}```")
    else:
        await ctx.send("No messages found in last 6 hours.")


bot.run(TOKEN)
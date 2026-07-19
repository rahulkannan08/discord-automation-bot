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
    print(f"Name: {bot.user.name}")
    print(f"ID: {bot.user.id}")
    print("Registered commands:")
    for command in bot.commands:
        print(f"- {command.name}")


@bot.command(name="cleanup")
async def cleanup(ctx, user_id: int, hours: int):

    if ctx.author.id != OWNER_USER_ID:
        return

    start_time = datetime.now(timezone.utc) - timedelta(hours=hours)

    deleted = 0
    found_logs = []

    await ctx.send(f"🤖 Cooking the spammer's message history from the last **{hours} hour(s)**... let me cook 🍳")
    me = ctx.guild.me

    channels = list(ctx.guild.text_channels)
    channels.extend(ctx.guild.threads)

    for channel in channels:

        perms = channel.permissions_for(me)

        if not (
            perms.view_channel
            and perms.read_message_history
            and perms.manage_messages
        ):
            continue

        try:
            async for msg in channel.history(limit=None):

                if msg.created_at < start_time:
                    break

                if msg.author.id == user_id:

                    found_logs.append(
                        f"[{channel.name}] {msg.created_at.strftime('%Y-%m-%d %H:%M:%S')} - {msg.content}"
                    )

                    try:
                        await msg.delete()
                        deleted += 1
                    except Exception:
                        pass

        except Exception as e:
            print(f"Error in {getattr(channel, 'name', 'unknown')}: {e}")

    await ctx.send(
    f"🧹 Deleted **{deleted}** message(s).\n\n"
    "🤝 No hard feelings—just keep the chat chill and avoid spamming. "
    "Your keyboard deserves a little rest too. @everyone😭❤️"
)

    if found_logs:
        log_text = "\n".join(found_logs[:15])

        await ctx.send(
            f"Recent activity (last {hours} hour(s)):\n```{log_text}```"
        )
    else:
        await ctx.send(f"No messages found in the last {hours} hour(s).")


bot.run(TOKEN)
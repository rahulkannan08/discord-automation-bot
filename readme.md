# Discord Cleanup Bot

A Discord moderation bot built with `discord.py` that allows the bot owner to delete messages sent by a specific user within the last 6 hours across all accessible text channels and threads in a server.

## Features

* Delete messages from a specific user across the server
* Scans all text channels and threads
* Shows a summary of recent user activity
* Owner-only command protection
* Uses environment variables for secure token storage

## Requirements

* Python 3.10+
* Discord Bot Token
* Bot permissions:

  * View Channels
  * Read Message History
  * Manage Messages

## Installation

Clone the repository:

```bash
git clone https://github.com/rahulkannan08/discord-automation-bot.git
cd discord-automation-bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
DISCORD_TOKEN=YOUR_DISCORD_BOT_TOKEN
OWNER_USER_ID=YOUR_DISCORD_USER_ID
```

Example:

```env
DISCORD_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxx
OWNER_USER_ID=1152855835530252298
```

## Running the Bot

Start the bot:

```bash
python bot.py
```

If successful, you should see:

```text
Logged in as YourBotName
```

## Commands

### Cleanup Messages

Delete messages sent by a user during the last 6 hours:

```text
!cleanup6h USER_ID
```

Example:

```text
!cleanup6h 123456789012345678
```

The bot will:

1. Scan all accessible channels and threads.
2. Find messages from the specified user.
3. Delete those messages.
4. Report how many messages were removed.
5. Display a small activity log.

## Security Notes

* Never commit your `.env` file.
* Never expose your Discord bot token publicly.
* If a token is leaked, reset it immediately in the Discord Developer Portal.

## Project Structure

```text
discord-automation-bot/
│
├── bot.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## License

This project is provided for educational and personal use.

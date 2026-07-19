# 🤖 Discord Cleanup Bot

A lightweight Discord moderation bot built with **discord.py** that allows the bot owner to delete messages sent by a specific user within the last **N hours** across all accessible text channels and threads in a server.

---

## ✨ Features

- 🧹 Delete messages from a specific user
- ⏰ Choose any time range (in hours)
- 💬 Scans all accessible text channels and threads
- 📋 Displays a summary of recent deleted messages
- 🔒 Owner-only command for security
- 🔐 Uses environment variables to keep secrets safe

---

## 🛠 Requirements

- Python 3.10+
- A Discord Bot Token
- Bot permissions:
  - View Channels
  - Read Message History
  - Send Messages
  - Manage Messages

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/rahulkannan08/discord-automation-bot.git
cd discord-automation-bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ⚙️ Environment Variables

Create a `.env` file in the project root.

```env
DISCORD_TOKEN=YOUR_DISCORD_BOT_TOKEN
OWNER_USER_ID=YOUR_DISCORD_USER_ID
```

Example:

```env
DISCORD_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxx
OWNER_USER_ID=1152855835530252298
```

---

## ▶️ Running the Bot

Start the bot:

```bash
python bot.py
```

If everything is configured correctly, you'll see something like:

```text
Logged in as spam_bot#7895
Name: spam_bot
ID: 1513005727835226173
Registered commands:
- help
- cleanup
```

---

# 📖 Commands

## Cleanup Messages

Delete messages sent by a user within the last **N hours**.

### Syntax

```text
!cleanup USER_ID HOURS
```

### Examples

Delete messages from the last **2 hours**:

```text
!cleanup 123456789012345678 2
```

Delete messages from the last **12 hours**:

```text
!cleanup 123456789012345678 12
```

Delete messages from the last **24 hours**:

```text
!cleanup 123456789012345678 24
```

Delete messages from the last **7 days (168 hours)**:

```text
!cleanup 123456789012345678 168
```

---

## 🔍 What the Bot Does

When the cleanup command is executed, the bot will:

1. Scan every accessible text channel and thread.
2. Search for messages from the specified user.
3. Filter messages within the requested number of hours.
4. Delete matching messages.
5. Display the total number of deleted messages.
6. Show a preview of recent deleted messages.

---

## 🔒 Security

- Only the owner specified in `OWNER_USER_ID` can use the cleanup command.
- Never commit your `.env` file.
- Never share your Discord bot token.
- If your token is ever exposed, regenerate it immediately from the Discord Developer Portal.

---

## 📁 Project Structure

```text
discord-automation-bot/
│
├── bot.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
```

---

## 📚 Tech Stack

- Python 3
- discord.py
- python-dotenv

---

## ⭐ Future Improvements

- Support time ranges in minutes and days
- Slash commands (`/cleanup`)
- Channel-specific cleanup
- Role-based permissions
- Export deleted message logs
- Auto moderation features
- Scheduled cleanup tasks

---

## 📄 License

This project is open-source and intended for educational and personal use.

---

### ⭐ If you found this project useful, consider giving it a star on GitHub!
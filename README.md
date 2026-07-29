# Discord Translator Bot

A Discord bot built in Python that translates messages directly inside a
server, without requiring users to leave the chat. Each user can set a
personal default target language, and the bot remembers it for future
translations.

## Features

- Per-user default language (no need to specify the language every time)
- Translate the last message sent in a channel
- Translate a specific message by replying to it
- Guided first-time setup with an onboarding message and language list
- Change your default language at any time
- Built-in error handling for missing arguments and unknown commands

## Tech Stack

- **Python 3.12**
- **[discord.py](https://discordpy.readthedocs.io/)** — Discord API wrapper
- **[googletrans](https://pypi.org/project/googletrans/)** — translation engine
- **flake8** — code linting (PEP 8 compliance)

## Commands

| Command | Description | Example |
|---|---|---|
| `/traducir <language>` | Sets your default translation language. If used without an argument for the first time, the bot walks you through setup | `/traducir en` |
| `/change-idioma <language>` | Changes your default language at any time | `/change-idioma fr` |
| `/traducir_anterior` | Translates the last message sent in the channel, using your default language | `/traducir_anterior` |
| `/traducir_respuesta` | Translates the message you reply to, using your default language | reply to a message + `/traducir_respuesta` |
| `/idiomas` | Shows the list of available language codes | `/idiomas` |

### Supported language codes

| Code | Language |
|---|---|
| `en` | English |
| `es` | Spanish |
| `fr` | French |
| `pt` | Portuguese |
| `de` | German |
| `it` | Italian |
| `ja` | Japanese |
| `ko` | Korean |
| `zh-cn` | Chinese (simplified) |

## How It Works

1. A new user runs `/traducir` with no arguments and receives a welcome
   message with the language list and setup instructions.
2. The user sets their language, e.g. `/traducir en`.
3. Every non-command message sent in the channel is stored in memory via
   the `on_message` event.
4. Running `/traducir_anterior` translates that stored message into the
   user's configured language.
5. Running `/traducir_respuesta` while replying to a specific message
   translates that message instead, regardless of newer messages sent
   afterward.
6. Users can update their preferred language anytime with
   `/change-idioma <language>`.

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/your-repo.git
   cd your-repo
   ```

2. **Install dependencies**
   ```bash
   pip install discord.py googletrans==4.0.0-rc1
   ```

3. **Create a Discord bot application**
   - Go to the [Discord Developer Portal](https://discord.com/developers/applications)
   - Create a new application and add a bot user
   - Under the **Bot** tab, enable **Message Content Intent**
   - Copy your bot token

4. **Set your bot token**

   Replace the placeholder in the code, or (recommended) use an
   environment variable:
   ```bash
   export DISCORD_TOKEN="your-token-here"
   ```
   ```python
   import os
   bot.run(os.environ["DISCORD_TOKEN"])
   ```

5. **Invite the bot to your server**
   - In the Developer Portal, go to **OAuth2 → URL Generator**
   - Select the `bot` scope and the `Send Messages` /
     `Read Message History` permissions
   - Open the generated URL and select your server

6. **Run the bot**
   ```bash
   python bot.py
   ```

## Project Notes

- Language preferences are stored **in memory** (a Python dictionary),
  so they reset if the bot restarts. Persisting them to a JSON file or a
  database is a possible future improvement.
- Translations are sent publicly in the channel; there is currently no
  private/ephemeral translation option, since that would require
  migrating from prefix commands to Discord's native slash commands.

## Author

Final project for the Kodland Python course.

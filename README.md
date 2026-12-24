# Kitty

<!-- TECH_STACK:START layout="inline" -->
<table>
  <tr>
    <td width="220"><b>Backend & Frameworks</b></td>
    <td>
      <a href="https://github.com/briliov?tab=repositories&topic=python"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/python.svg" alt="PYTHON" vspace="4" hspace="3"></a>
    </td>
  </tr>
  <tr>
    <td width="220"><b>APIs & Integrations</b></td>
    <td>
      <a href="https://github.com/briliov?tab=repositories&topic=telegram"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/telegram.svg" alt="TELEGRAM" vspace="4" hspace="3"></a>
    </td>
  </tr>
</table>
<!-- TECH_STACK:END -->

`Kitty` is a free, open-source, extensible bot for Telegram chats, built on top of `pyTelegramBotAPI`. This bot is generally self-hosted either on a dedicated server (like a RaspberryPi) or general cloud hosting like AWS etc. You can think of this bot as privacy focused, as you are in total control of the code, so you can be sure that your information is secure.

## Features

This bot has been in development since 2026 and has only three commands:

### General Commands

* `/start` -> Greets user by name, sends a cat picture, and opens the reply menu.
* `/newcat` -> Sends a fresh cat photo instantly.
* `прив` -> Text keyword that triggers a sweet cat greeting.

---

## Project Structure

The project uses a modular folder structure to keep configuration, logging, and external APIs separated:

```text
├── kittybot.py            # Main application file with handlers and polling loop
├── .env                   # Local environment file for secret tokens (ignored by git)
├── .gitignore             # Specifies intentionally untracked files to ignore
└── utils/                 # Utilities package
    ├── __init__.py        # Makes utils a Python package
    ├── constants.py       # Safe environment variable loader using dotenv
    ├── errors.py          # Custom error types and handlers
    ├── helpers.py         # Data structures and object models (e.g., Pet)
    ├── logger.py          # Custom logging module for system tracking
    └── yandex.py          # Integration module for Yandex services
```

---

## Installation & Setup

### Prerequisites

* Python 3.8 or higher installed on your system.
* A bot token obtained from [@BotFather](https://t.me) on Telegram.

### Local Deployment

1. **Clone the repository:**

   ```bash
   git clone https://github.com
   cd kittybot
   ```

2. **Install the required dependencies:**

   ```bash
   pip install pyTelegramBotAPI python-dotenv
   ```

3. **Configure your environment variables:**
   Create a file named `.env` in the root directory of the project and add your secure tokens:

   ```env
   TOKEN="YOUR_TELEGRAM_BOT_TOKEN_HERE"
   YANDEX_TOKEN="YOUR_YANDEX_API_TOKEN_HERE"
   ```

4. **Run the bot:**

   ```bash
   python kittybot.py
   ```

---

## Security Notice

> ⚠️ **Important:** The `.env` file contains sensitive API tokens and credentials. It must never be committed to public repositories. The project includes a `.gitignore` file to ensure your private tokens remain secure on your local machine.

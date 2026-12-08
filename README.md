# Telegram Keep Alive

A Telegram userbot that periodically updates your account's online/offline status using Telethon and GitHub Actions.

## Requirements

- Python 3
- A Telegram account

## 1. Get Telegram API Credentials

Visit [my.telegram.org](https://my.telegram.org).

1. Log in with your Telegram account.
2. Open **API Development Tools**.
3. Create an application.
4. Copy your `api_id` and `api_hash`.

## 2. Set Environment Variables

```bash
export TG_API_ID="YOUR_API_ID"
export TG_API_HASH="YOUR_API_HASH"
```

## 3. Generate a Session

Run:

```bash
python generate_session.py
```

Authenticate with your Telegram login code and copy the generated StringSession.

Set the session:

```bash
export TG_SESSION="YOUR_SESSION_STRING"
```

## 4. Install Dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 5. Run Locally

```bash
python keep_alive.py
```

## 6. Set Up GitHub Actions

Push the project to a GitHub repository.

### Add Repository Secrets

Navigate to:

**Repository → Settings → Secrets and variables → Actions → New repository secret**

Add the following secrets:

| Name | Value |
|---|---|
| `TG_API_ID` | Your Telegram API ID |
| `TG_API_HASH` | Your Telegram API hash |
| `TG_SESSION` | Your generated StringSession |

### Enable GitHub Actions

1. Open your repository's **Actions** tab.
2. Make sure Actions are enabled.
3. Select **Telegram Keep Alive**.
4. Click **Run workflow** to test it manually.

The workflow is scheduled to run automatically every Sunday at 03:00 UTC.

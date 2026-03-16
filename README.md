# Daily Summary Scheduler

Aggregates data from **Gmail**, **Notion**, and **Instantly.ai**, then emails you a styled HTML summary every day at 8:30 AM.

## What's included in the summary

- **Gmail** — recent emails from the last 24 hours (sender + subject)
- **Notion** — upcoming tasks, overdue tasks, client info from your database
- **Instantly** — campaign analytics (leads, sent, read, replies, bounced)

## Setup

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure credentials** — copy `.env.example` to `.env` and fill in your keys:

   ```bash
   cp .env.example .env
   ```

   | Variable | Where to get it |
   |---|---|
   | `GMAIL_CREDENTIALS_PATH` | Google Cloud Console → APIs & Services → Credentials (OAuth 2.0) |
   | `NOTION_API_KEY` | https://www.notion.so/my-integrations |
   | `NOTION_DATABASE_ID` | From the URL of your Notion database |
   | `INSTANTLY_API_KEY` | https://app.instantly.ai/settings/integrations |

3. **Notion database setup** — your database should have these properties:
   - Title (any name) — the task name
   - `Status` (Select) — e.g. "To Do", "In Progress", "Done"
   - `Due Date` (Date)
   - `Priority` (Select) — e.g. "High", "Medium", "Low"
   - `Client` (Rich text)
   - `Assignee` (People)

## Usage

```bash
# Start the scheduler (runs continuously, sends summary daily at 08:30)
python main.py

# Send one summary immediately
python main.py --run-now
```

## Configuration

All settings are in `.env`:

| Variable | Default | Description |
|---|---|---|
| `SUMMARY_TIME` | `08:30` | Time to send the daily summary (24h format) |
| `TIMEZONE` | `America/New_York` | Your local timezone |
| `GMAIL_RECIPIENT` | — | Email address to receive the summary |

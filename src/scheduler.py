"""Scheduler — runs the daily summary job at the configured time."""

import logging
import time

import schedule

from src.config import Config
from src.integrations.gmail_client import GmailClient
from src.integrations.instantly_client import InstantlyClient
from src.integrations.notion_client import NotionClient
from src.utils.summary_builder import build_summary

logger = logging.getLogger(__name__)


def collect_and_send_summary():
    """Gather data from all sources, build the summary, and email it."""
    logger.info("Starting daily summary collection…")

    # ── Gmail ────────────────────────────────────────────────────────
    try:
        gmail = GmailClient(Config.GMAIL_CREDENTIALS_PATH, Config.GMAIL_TOKEN_PATH)
        emails = gmail.fetch_recent_emails(hours=24)
        logger.info("Fetched %d emails from Gmail.", len(emails))
    except Exception:
        logger.exception("Failed to fetch Gmail emails.")
        emails = []

    # ── Notion ───────────────────────────────────────────────────────
    try:
        notion = NotionClient(Config.NOTION_API_KEY, Config.NOTION_DATABASE_ID)
        upcoming_tasks = notion.fetch_tasks(days_ahead=7)
        overdue_tasks = notion.get_overdue_tasks()
        logger.info(
            "Fetched %d upcoming and %d overdue tasks from Notion.",
            len(upcoming_tasks),
            len(overdue_tasks),
        )
    except Exception:
        logger.exception("Failed to fetch Notion tasks.")
        upcoming_tasks, overdue_tasks = [], []

    # ── Instantly ────────────────────────────────────────────────────
    try:
        instantly = InstantlyClient(Config.INSTANTLY_API_KEY)
        campaign_summaries = instantly.get_all_campaign_summaries()
        logger.info("Fetched %d campaign summaries from Instantly.", len(campaign_summaries))
    except Exception:
        logger.exception("Failed to fetch Instantly campaigns.")
        campaign_summaries = []

    # ── Build & send ─────────────────────────────────────────────────
    html = build_summary(emails, upcoming_tasks, overdue_tasks, campaign_summaries)

    try:
        gmail = GmailClient(Config.GMAIL_CREDENTIALS_PATH, Config.GMAIL_TOKEN_PATH)
        gmail.send_email(
            to=Config.GMAIL_RECIPIENT,
            subject="Your Daily Summary",
            html_body=html,
        )
        logger.info("Daily summary sent to %s.", Config.GMAIL_RECIPIENT)
    except Exception:
        logger.exception("Failed to send summary email.")


def start_scheduler():
    """Register the daily job and block forever."""
    summary_time = Config.SUMMARY_TIME  # e.g. "08:30"
    schedule.every().day.at(summary_time).do(collect_and_send_summary)

    logger.info(
        "Scheduler started — daily summary will run at %s (%s).",
        summary_time,
        Config.TIMEZONE,
    )

    while True:
        schedule.run_pending()
        time.sleep(30)

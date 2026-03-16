"""Central configuration — reads values from .env / environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    # Gmail
    GMAIL_CREDENTIALS_PATH: str = os.getenv("GMAIL_CREDENTIALS_PATH", "credentials.json")
    GMAIL_TOKEN_PATH: str = os.getenv("GMAIL_TOKEN_PATH", "token.json")
    GMAIL_RECIPIENT: str = os.getenv("GMAIL_RECIPIENT", "")

    # Notion
    NOTION_API_KEY: str = os.getenv("NOTION_API_KEY", "")
    NOTION_DATABASE_ID: str = os.getenv("NOTION_DATABASE_ID", "")

    # Instantly
    INSTANTLY_API_KEY: str = os.getenv("INSTANTLY_API_KEY", "")

    # Scheduler
    SUMMARY_TIME: str = os.getenv("SUMMARY_TIME", "08:30")
    TIMEZONE: str = os.getenv("TIMEZONE", "America/New_York")

    @classmethod
    def validate(cls) -> list[str]:
        """Return a list of missing required config keys."""
        required = {
            "GMAIL_RECIPIENT": cls.GMAIL_RECIPIENT,
            "NOTION_API_KEY": cls.NOTION_API_KEY,
            "NOTION_DATABASE_ID": cls.NOTION_DATABASE_ID,
            "INSTANTLY_API_KEY": cls.INSTANTLY_API_KEY,
        }
        return [k for k, v in required.items() if not v]

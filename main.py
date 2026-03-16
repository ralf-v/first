#!/usr/bin/env python3
"""Daily Summary Scheduler — entry point.

Gathers data from Gmail, Notion, and Instantly, then emails you a daily
summary at the configured time (default 08:30).

Usage:
    python main.py              # start the scheduler (runs continuously)
    python main.py --run-now    # send one summary immediately, then exit
"""

import argparse
import logging
import sys

from src.config import Config
from src.scheduler import collect_and_send_summary, start_scheduler

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Daily Summary Scheduler")
    parser.add_argument(
        "--run-now",
        action="store_true",
        help="Send the summary immediately instead of waiting for the scheduled time.",
    )
    args = parser.parse_args()

    # Validate required config
    missing = Config.validate()
    if missing:
        logger.error(
            "Missing required configuration: %s. "
            "Copy .env.example to .env and fill in the values.",
            ", ".join(missing),
        )
        sys.exit(1)

    logger.info("Configuration OK. Recipient: %s", Config.GMAIL_RECIPIENT)

    if args.run_now:
        logger.info("Sending summary now…")
        collect_and_send_summary()
    else:
        start_scheduler()


if __name__ == "__main__":
    main()

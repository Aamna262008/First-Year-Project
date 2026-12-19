"""Logging setup for the Helpdesk Ticket Manager."""
import logging
import os


def setup_logging():
    """Create the logs folder and send log messages to logs/helpdesk.log."""
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename="logs/helpdesk.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )

"""Logging setup for the Helpdesk Ticket Manager."""
import logging
import os


def setup_logging():
    """Create the logs folder and send log messages to logs/helpdesk.log."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    log_dir = os.path.join(base_dir, "logs")
    os.makedirs(log_dir, exist_ok=True)
    logging.basicConfig(
        filename=os.path.join(log_dir, "helpdesk.log"),
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )

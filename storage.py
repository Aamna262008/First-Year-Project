"""Loading and saving tickets as JSON in data/tickets.json."""
import json
import logging
from ticket import Ticket

FILE_PATH = "data/tickets.json"


def load_tickets() -> list[Ticket]:
    """Read tickets from the JSON file. Return an empty list if it is missing or broken."""
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)
            tickets = []
            for ticket_data in data:
                ticket = Ticket.from_dict(ticket_data)
                tickets.append(ticket)
            return tickets
    except FileNotFoundError:
        logging.info("No tickets file found, starting empty")
        return []
    except json.JSONDecodeError:
        logging.error("Unable to read tickets.json")
        return []


def save_tickets(tickets: list[Ticket]) -> bool:
    """Write all tickets to the JSON file. Return True on success."""
    try:
        data = []
        for ticket in tickets:
            data.append(ticket.to_dict())
        with open(FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except OSError:
        logging.error("Unable to save tickets.json")
        return False

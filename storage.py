""""Handles the storage of the ticket"""
import json
import logging
from ticket import Ticket
FILE_PATH = "data/tickets.json"
def load_tickets():
    """Loads tickets existing from tickets.json"""
    try:
        with open(FILE_PATH,"r",encoding="utf-8") as file:
            data=json.load(file)
            tickets=[]
            for ticket_data in data:
                ticket = Ticket.from_dict(ticket_data)
                tickets.append(ticket)
            return tickets
    except FileNotFoundError:
        logging.info("File not found,Starting fresh")
        tickets=[]
        return tickets
    except json.JSONDecodeError:
        tickets=[]
        logging.error("Unable to read tickets in json")
        return tickets
def save_tickets(tickets):
    """Saves ticket to ticket.json"""
    try:
        data = []

        for ticket in tickets:
            data.append(ticket.to_dict())

        with open(FILE_PATH, "w",encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        return True

    except OSError:
        logging.error("Unable to save tickets")
        return False

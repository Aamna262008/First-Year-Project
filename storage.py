import json
from ticket import Ticket
FILE_PATH = "data/tickets.json"
def load_tickets():
    try:
        with open(FILE_PATH,"r") as file:
            data=json.load(file)
            tickets=[]
            for ticket_data in data:
                 ticket = Ticket.from_dict(ticket_data)
                 tickets.append(ticket)
            return tickets
    except FileNotFoundError:
        tickets=[]
        return tickets
    except json.JSONDecodeError:
        tickets=[]
        return tickets
def save_tickets(tickets):
    try:
        data = []

        for ticket in tickets:
            data.append(ticket.to_dict())

        with open(FILE_PATH, "w") as file:
            json.dump(data, file, indent=4)

        return True

    except OSError:
        return False  
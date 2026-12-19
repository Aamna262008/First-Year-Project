"""Manages all tickets in helpdesk"""
import logging
from ticket import Ticket
from storage import load_tickets,save_tickets
from logger_config import setup_logging
class TicketManager:
    """Contains all managing function"""
    def __init__(self):
        """Sets up"""
        setup_logging()
        self.tickets = load_tickets()
    def _next_id(self):
        """Returns the next id to be used"""
        highest = 0
        for ticket in self.tickets:
            highest = max(highest, ticket.ticket_id)
        return highest+1
    def create_ticket(self, title, description, priority, created_by):
        """Creates a new ticket"""
        ticket=Ticket(self._next_id(),title,description,priority,created_by)
        self.tickets.append(ticket)
        logging.info("Ticket %s created", ticket.ticket_id)
        return ticket
    def get_all_tickets(self):
        """returns all the current tickets"""
        return self.tickets
    def save(self):
        """Saves the ticket"""
        result = save_tickets(self.tickets)
        if result:
            logging.info("Tickets saved")
        return result
    def find_by_id(self, ticket_id):
        """Searches for ticket by id"""
        for ticket in self.tickets:
            if ticket.ticket_id ==ticket_id:
                return ticket
        logging.warning("Invalid ticket ID: %s", ticket_id)
        return None
    def update_ticket(self, ticket_id, title=None, description=None, priority=None):
        """Updates the values in ticket"""
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        ticket.update(title, description, priority)
        logging.info("Ticket %s updated", ticket_id)
        return True
    def close_ticket(self, ticket_id):
        """Changes the status of a certain ticket to close"""
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        ticket.close()
        logging.info("Ticket %s closed", ticket_id)
        return True
    def delete_ticket(self, ticket_id):
        """Deletes a certain ticket"""
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        self.tickets.remove(ticket)
        logging.info("Ticket %s deleted", ticket_id)
        return True
    def search_tickets(self, keyword):
        """Searches the tickets with keyword"""
        keyword=keyword.lower()
        results=[]
        for ticket in self.tickets :
            if (keyword in ticket.title.lower()
                or keyword in ticket.priority.lower()
                or keyword in ticket.status.lower()
                or keyword in ticket.created_by.lower()):
                results.append(ticket)
        return results
    def get_statistics(self):
        """Gets statistics"""
        total=len(self.tickets)
        open_=0
        in_progress=0
        closed=0
        high_critical=0
        priority_counts = {"Low": 0, "Medium": 0, "High": 0, "Critical": 0}
        for ticket in self.tickets:
            if ticket.status=="Open":
                open_+=1
            elif ticket.status=="In Progress":
                in_progress+=1
            elif ticket.status=="Closed":
                closed+=1
            if ticket.priority in('High','Critical'):
                high_critical += 1
            priority_counts[ticket.priority] += 1
        if total == 0:
            most_common = None
        else:
            most_common = max(priority_counts, key=lambda p: priority_counts[p])
        return {
            "total": total,
            "by_status": {"Open": open_, "In Progress": in_progress, "Closed": closed},
            "high_critical": high_critical,
            "most_common_priority": most_common
        }

"""Ticket logic for the Helpdesk Ticket Manager. No printing or input here."""
import logging
from ticket import Ticket
from storage import load_tickets, save_tickets
from logger_config import setup_logging


class TicketManager:
    """Holds the list of tickets and every operation on them."""

    def __init__(self) -> None:
        """Set up logging and load the saved tickets."""
        setup_logging()
        self.tickets: list[Ticket] = load_tickets()

    def _next_id(self) -> int:
        """Return the highest existing ID plus one."""
        highest = 0
        for ticket in self.tickets:
            highest = max(highest, ticket.ticket_id)
        return highest + 1

    def create_ticket(self, title: str, description: str,
                      priority: str, created_by: str) -> Ticket:
        """Create a new ticket, add it to the list and return it."""
        ticket = Ticket(self._next_id(), title, description, priority, created_by)
        self.tickets.append(ticket)
        logging.info("Ticket %s created", ticket.ticket_id)
        return ticket

    def get_all_tickets(self) -> list[Ticket]:
        """Return every ticket."""
        return self.tickets

    def save(self) -> bool:
        """Save all tickets to the JSON file. Return True on success."""
        result = save_tickets(self.tickets)
        if result:
            logging.info("Tickets saved")
        return result

    def find_by_id(self, ticket_id: int) -> Ticket | None:
        """Return the ticket with this ID, or None if there is none."""
        for ticket in self.tickets:
            if ticket.ticket_id == ticket_id:
                return ticket
        logging.warning("Invalid ticket ID: %s", ticket_id)
        return None

    def update_ticket(self, ticket_id: int, title: str | None = None,
                      description: str | None = None,
                      priority: str | None = None) -> bool:
        """Change the given fields of a ticket. Return False if not found."""
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        ticket.update(title, description, priority)
        logging.info("Ticket %s updated", ticket_id)
        return True

    def close_ticket(self, ticket_id: int) -> bool:
        """Set a ticket's status to Closed. Return False if not found."""
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        ticket.close()
        logging.info("Ticket %s closed", ticket_id)
        return True

    def delete_ticket(self, ticket_id: int) -> bool:
        """Remove a ticket from the list. Return False if not found."""
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        self.tickets.remove(ticket)
        logging.info("Ticket %s deleted", ticket_id)
        return True

    def search_tickets(self, keyword: str) -> list[Ticket]:
        """Return tickets whose title, priority, status or creator contains the keyword."""
        keyword = keyword.lower()
        results = []
        for ticket in self.tickets:
            if (keyword in ticket.title.lower()
                    or keyword in ticket.priority.lower()
                    or keyword in ticket.status.lower()
                    or keyword in ticket.created_by.lower()):
                results.append(ticket)
        return results

    def get_statistics(self) -> dict:
        """Return total, count per status, High/Critical count and most common priority."""
        total = len(self.tickets)
        open_ = 0
        in_progress = 0
        closed = 0
        high_critical = 0
        priority_counts = {"Low": 0, "Medium": 0, "High": 0, "Critical": 0}
        for ticket in self.tickets:
            if ticket.status == "Open":
                open_ += 1
            elif ticket.status == "In Progress":
                in_progress += 1
            elif ticket.status == "Closed":
                closed += 1
            if ticket.priority in ("High", "Critical"):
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

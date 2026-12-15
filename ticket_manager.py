from ticket import Ticket
from storage import load_tickets,save_tickets
class TicketManager:
    def __init__(self):
        self.tickets = load_tickets()
    def _next_id(self):
        highest=0
        for ticket in self.tickets:
            if ticket.ticket_id>highest:
                highest=ticket.ticket_id 
        return highest+1
    def create_ticket(self, title, description, priority, created_by):
        ticket=Ticket(self._next_id(),title,description,priority,created_by)
        self.tickets.append(ticket)
        return ticket
    def get_all_tickets(self):
        return self.tickets
    def save(self):
        return save_tickets(self.tickets)
    def find_by_id(self, ticket_id):
            
        for ticket in self.tickets:
            if(ticket.ticket_id ==ticket_id):
                return ticket
        return None     
                 
        
            
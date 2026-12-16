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
    def update_ticket(self, ticket_id, title=None, description=None, priority=None):
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        ticket.update(title, description, priority)
        return True

    def close_ticket(self, ticket_id):
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        ticket.close()
        return True
    def delete_ticket(self, ticket_id):
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return False
        self.tickets.remove(ticket)
        return True
    def search_tickets(self, keyword):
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
            if ticket.priority == "High" or ticket.priority == "Critical":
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

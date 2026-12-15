"""Defines and Creates Class tickets"""
from datetime import date


class Ticket:
    
    def __init__ (self, ticket_id, title, description, priority, created_by, status="Open", created_date=None):
        """assigns parameter to value"""
        self.ticket_id = ticket_id
        self.title = title
        self.description = description
        self.priority = priority
        self.created_by = created_by
        self.status = status
        self.created_date=created_date
        if(created_date is None):
            self.created_date = date.today().strftime("%d-%m-%Y")
    
    def __str__(self):
        
        return f"Ticket ID: {self.ticket_id}\nTitle: {self.title}\nDescription: {self.description}\nPriority: {self.priority}\nStatus: {self.status}\nCreated by: {self.created_by}\nCreated Date: {self.created_date}"
    def to_dict(self):
        return {
        "ticket_id": self.ticket_id,
        "title": self.title,
        "description": self.description,
        "priority": self.priority,
        "status": self.status,
        "created_by": self.created_by,
        "created_date": self.created_date
    }
    def update(self, title=None, description=None, priority=None):
        if title is not None:
            self.title=title
        if description is not None:
            self.description=description
        if priority is not None:
            self.priority=priority
    def close(self):
        self.status = "Closed"
    @classmethod
    def from_dict(cls, data):
        return cls(**data)

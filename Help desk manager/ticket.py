"""Ticket data model for the Helpdesk Ticket Manager."""
from datetime import date


class Ticket:
    """A helpdesk ticket with its details and status."""

    # pylint: disable=too-many-arguments,too-many-positional-arguments
    def __init__(self, ticket_id: int, title: str, description: str,
                 priority: str, created_by: str, status: str = "Open",
                 created_date: str | None = None) -> None:
        """Store the ticket details, using today as the date if none is given."""
        self.ticket_id = ticket_id
        self.title = title
        self.description = description
        self.priority = priority
        self.created_by = created_by
        self.status = status
        self.created_date = created_date
        if created_date is None:
            self.created_date = date.today().strftime("%d-%m-%Y")

    def __str__(self) -> str:
        """Return the ticket as printable text, one field per line."""
        return (f"Ticket ID: {self.ticket_id}\n"
                f"Title: {self.title}\n"
                f"Description: {self.description}\n"
                f"Priority: {self.priority}\n"
                f"Status: {self.status}\n"
                f"Created by: {self.created_by}\n"
                f"Created Date: {self.created_date}")

    def to_dict(self) -> dict:
        """Return the ticket as a dictionary for JSON saving."""
        return {
            "ticket_id": self.ticket_id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "created_by": self.created_by,
            "created_date": self.created_date
        }

    def update(self, title: str | None = None, description: str | None = None,
               priority: str | None = None) -> None:
        """Change only the fields that were given."""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if priority is not None:
            self.priority = priority

    def close(self) -> None:
        """Mark the ticket as Closed."""
        self.status = "Closed"

    @classmethod
    def from_dict(cls, data: dict) -> "Ticket":
        """Build a Ticket from a dictionary loaded from JSON."""
        return cls(**data)

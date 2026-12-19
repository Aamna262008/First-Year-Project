"""Input validation helpers. Each function returns True or False."""
VALID_PRIORITIES = ["Low", "Medium", "High", "Critical"]
VALID_STATUSES = ["Open", "In Progress", "Closed"]


def is_not_blank(text: str) -> bool:
    """Return True if the text has something other than spaces."""
    return len(text.strip()) > 0


def is_valid_priority(value: str) -> bool:
    """Return True if the value is one of the allowed priorities."""
    return value in VALID_PRIORITIES


def is_valid_status(value: str) -> bool:
    """Return True if the value is one of the allowed statuses."""
    return value in VALID_STATUSES


def is_valid_int(text: str) -> bool:
    """Return True if the text can be converted to an int."""
    try:
        int(text)
        return True
    except ValueError:
        return False

"""Validates the data in main"""
VALID_PRIORITIES = ["Low", "Medium", "High", "Critical"]
VALID_STATUSES = ["Open", "In Progress", "Closed"]
def is_not_blank(text):
    """checks if text is not blank"""
    return len(text.strip()) > 0
def is_valid_priority(value):
    """Checks if value is in the list"""
    return value in VALID_PRIORITIES
def is_valid_status(value):
    """Checks if value is in the list"""
    return value in VALID_STATUSES
def is_valid_int(text):
    """Checks if value is an integer"""
    try:
        int(text)
        return True
    except ValueError:
        return False

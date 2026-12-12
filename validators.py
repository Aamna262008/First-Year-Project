VALID_PRIORITIES = ["Low", "Medium", "High", "Critical"]
VALID_STATUSES = ["Open", "In Progress", "Closed"]
def is_not_blank(text):
    return len(text.strip()) > 0
def is_valid_priority(value):
    return value in VALID_PRIORITIES
def is_valid_status(value):
    return value in VALID_STATUSES
def is_valid_int(text):
    try:
        int(text)
        return True
    except ValueError:
        return False
 
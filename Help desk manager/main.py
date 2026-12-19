"""Menu and user input for the Helpdesk Ticket Manager."""
from ticket_manager import TicketManager
import validators

PRIORITY_PROMPT = "Priority\n1.Low\n2.Medium\n3.High\n4.Critical\nEnter Choice(1-4): "


def show_menu():
    """Print the main menu."""
    print("-----MENU------")
    print("1.Create Ticket")
    print("2.View all Tickets")
    print("3.View Ticket by ID")
    print("4.Search Tickets")
    print("5.Update Ticket")
    print("6.Close Ticket")
    print("7.Delete Ticket")
    print("8.Show Statistics")
    print("9.Save")
    print("10.Exit")


def ask_not_blank(prompt: str, error: str)->str:
    """Keep asking until the user types something that is not blank."""
    text = input(prompt)
    while not validators.is_not_blank(text):
        print(error)
        text = input(prompt)
    return text


def ask_int(prompt: str)->int:
    """Keep asking until the user types a whole number, then return it as int."""
    text = input(prompt)
    while not validators.is_valid_int(text):
        print("Invalid Id (Please enter integer)")
        text = input(prompt)
    return int(text)


def ask_priority()->str:
    """Show the priority list and return the chosen priority name."""
    text = input(PRIORITY_PROMPT)
    while not (validators.is_valid_int(text) and 1 <= int(text) <= 4):
        print("Not a valid priority, enter a number from 1 to 4")
        text = input(PRIORITY_PROMPT)
    return validators.VALID_PRIORITIES[int(text) - 1]

def handle_create(manager: TicketManager)->None:
    """Option 1: ask for the ticket details and create it."""
    title = ask_not_blank("Enter Title : ", "Title cannot be blank")
    description = ask_not_blank("Enter Description : ", "Description cannot be blank")
    priority = ask_priority()
    created_by = ask_not_blank("Enter name of creator of ticket : ",
                               "Creator name cannot be blank")
    manager.create_ticket(title, description, priority, created_by)
    print("Ticket created!")


def handle_view_all(manager: TicketManager)->None:
    """Option 2: print every ticket."""
    tickets = manager.get_all_tickets()
    if len(tickets) == 0:
        print("No tickets yet")
    for ticket in tickets:
        print(ticket)


def handle_view_by_id(manager: TicketManager)->None:
    """Option 3: print one ticket by its ID."""
    ticket_id = ask_int("Enter Id to search: ")
    found_ticket = manager.find_by_id(ticket_id)
    if found_ticket is None:
        print(f"No ticket with ID {ticket_id}")
    else:
        print(found_ticket)


def handle_search(manager: TicketManager)->None:
    """Option 4: print tickets matching a keyword."""
    keyword = ask_not_blank("Enter keyword: ", "Key word cannot be blank")
    results = manager.search_tickets(keyword)
    if len(results) == 0:
        print("No tickets found")
    else:
        for ticket in results:
            print("-" * 50)
            print(ticket)


def handle_update(manager: TicketManager)->None:
    """Option 5: let the user change title, description or priority."""
    ticket_id = ask_int("Enter Id to update: ")
    ticket_to_update = manager.find_by_id(ticket_id)
    if ticket_to_update is None:
        print(f"No ticket with ID {ticket_id}")
        return
    print(ticket_to_update)
    title_update = None
    description_update = None
    priority_update = None
    while True:
        print("Editable Features")
        print("1.Title\n2.Description\n3.Priority")
        print("4.Stop")
        to_update = input("Enter Choice(1-4): ")
        if to_update == "1":
            title_update = ask_not_blank("Enter title: ", "Title cannot be blank\nTry Again")
        elif to_update == "2":
            description_update = ask_not_blank("Enter description: ",
                                               "Description cannot be blank\nTry Again")
        elif to_update == "3":
            priority_update = ask_priority()
        elif to_update == "4":
            break
        else:
            print("Invalid Choice\nTry again")
    if manager.update_ticket(ticket_id, title_update, description_update, priority_update):
        print("Ticket updated!")
    else:
        print("Could not update ticket")


def handle_close(manager: TicketManager)->None:
    """Option 6: mark a ticket as Closed."""
    ticket_id = ask_int("Enter Id to Close: ")
    if manager.close_ticket(ticket_id):
        print("Ticket closed successfully")
    else:
        print("Id not Found")


def handle_delete(manager: TicketManager)->None:
    """Option 7: delete a ticket after confirmation."""
    ticket_id = ask_int("Enter Id to delete: ")
    ticket_to_remove = manager.find_by_id(ticket_id)
    if ticket_to_remove is None:
        print(f"No ticket with ID {ticket_id}")
        return
    print(ticket_to_remove)
    confirm = input("Are you sure you want to delete\n1.Yes\n2.No\nEnter(1-2): ")
    if confirm == "1":
        if manager.delete_ticket(ticket_id):
            print("Ticket deleted")
        else:
            print("Could not delete ticket")
    else:
        print("Deletion cancelled")


def handle_statistics(manager):
    """Option 8: print the ticket statistics."""
    stats = manager.get_statistics()
    print("----- Statistics -----")
    print(f"Total tickets: {stats['total']}")
    for status, count in stats["by_status"].items():
        print(f"  {status}: {count}")
    print(f"High/Critical tickets: {stats['high_critical']}")
    if stats["most_common_priority"] is None:
        print("Most common priority: N/A")
    else:
        print(f"Most common priority: {stats['most_common_priority']}")


def handle_save(manager):
    """Option 9: save tickets to the JSON file."""
    if manager.save():
        print("Tickets saved")
    else:
        print("Could not save tickets")


def main():
    """Show the menu in a loop and call the matching handler."""
    manager = TicketManager()
    handlers = {
        "1": handle_create,
        "2": handle_view_all,
        "3": handle_view_by_id,
        "4": handle_search,
        "5": handle_update,
        "6": handle_close,
        "7": handle_delete,
        "8": handle_statistics,
        "9": handle_save,
    }
    while True:
        show_menu()
        choice = input("Enter Your Choice :")
        if choice == "10":
            manager.save()
            print("GoodBye")
            break
        if choice in handlers:
            handlers[choice](manager)
        else:
            print("Invalid Option")


if __name__ == "__main__":
    main()

from ticket_manager import TicketManager
import validators
manager=TicketManager()


def showMenu():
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


def main():
    while(True):
        showMenu()
        choice=input("Enter Your Choice :")
        if(choice == "1"):
            title = input("Enter Title : ")
            while not validators.is_not_blank(title):
                print("Title cannot be blank")
                title=input("Enter Title : ")
            description = input("Enter Description : ")
            while not validators.is_not_blank(description):
                print("Description cannot be blank")
                description = input("Enter Description : ")
            priority_text = input("Priority\n1.Low\n2.Medium\n3.High\n4.Critical\nEnter Choice(1-4): ")
            while not (validators.is_valid_int(priority_text) and 1 <= int(priority_text) <= 4):
                print("Not a valid priority, enter a number from 1 to 4")
                priority_text = input("Priority\n1.Low\n2.Medium\n3.High\n4.Critical\nEnter Choice(1-4): ")
            priority = validators.VALID_PRIORITIES[int(priority_text) - 1]

            created_by = input("Enter name of creator of ticket : ")
            while not validators.is_not_blank(created_by):
                print("Creator name cannot be blank")
                created_by = input("Enter name of creator of ticket : ")

            manager.create_ticket(title,description,priority,created_by)
            print("Ticket created!")
        elif (choice=="2"):
            tickets=manager.get_all_tickets()
            if(len(tickets)==0):
                print("No tickets yet")
            for ticket in tickets:
                print(ticket)
        elif choice == "3":
            id_to_search=input("Enter Id to search: ")
            while not validators.is_valid_int(id_to_search):
                print("Invalid Id (Please enter integer)")
                id_to_search=input("Enter Id to search: ")
            found_ticket = manager.find_by_id(int(id_to_search))
            if found_ticket is None:
                print(f"No ticket with ID {id_to_search}")
            else:
                print(found_ticket)

        elif(choice=="9"):
            if manager.save():
                print("Tickets saved")
            else:
                print("Could not save tickets")
        elif(choice=="10"):
            manager.save()
            print("GoodBye")
            break
        else:
            print("Invalid Option")


if __name__ == "__main__":
    main()

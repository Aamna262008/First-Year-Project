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
        elif choice =="4":
            keyword=input("Enter keyword: ")
            while (not validators.is_not_blank(keyword)):
                print("Key word cannot be blank")
                keyword=input("Enter keyword: ")
            results = manager.search_tickets(keyword)
            if len(results)==0:
                print("No tickets found")
            else:
                for ticket in results:
                    print("-"*50)
                    print(ticket)
        elif choice =="5":
            id_to_edit=input("Enter Id to update: ")
            while not validators.is_valid_int(id_to_edit):
                print("Invalid Id (Please enter integer)")
                id_to_edit=input("Enter Id to update: ")
            ticket_to_update=manager.find_by_id(int(id_to_edit))
            if ticket_to_update is None:
                print(f"No ticket with ID {id_to_edit}")
            else:
                print(ticket_to_update)
                title_update=None
                description_update=None
                priority_update=None
                while(True):
                    print("Editable Features")
                    print("1.Title\n2.Description\n3.Priority")
                    print("4.Stop")
                    to_update=input("Enter Choice(1-4): ")
                    if to_update=="1":
                        title_update=input("Enter title: ")
                        while not validators.is_not_blank(title_update):
                            print("Title cannot be blank\nTry Again")
                            title_update=input("Enter title: ")
                    elif to_update=="2":
                        description_update=input("Enter description: ")
                        while not validators.is_not_blank(description_update):
                            print("Description cannot be blank\nTry Again")
                            description_update=input("Enter description: ")
                    elif to_update=="3":
                        priority_text = input("Priority\n1.Low\n2.Medium\n3.High\n4.Critical\nEnter Choice(1-4): ")
                        while not (validators.is_valid_int(priority_text) and 1 <= int(priority_text) <= 4):
                            print("Not a valid priority, enter a number from 1 to 4")
                            priority_text = input("Priority\n1.Low\n2.Medium\n3.High\n4.Critical\nEnter Choice(1-4): ")
                        priority_update=validators.VALID_PRIORITIES[int(priority_text) - 1]
                    elif to_update=="4":
                        break
                    else:
                        print("Invalid Choice\nTry again")
                if manager.update_ticket(int(id_to_edit),title_update,description_update,priority_update):
                    print("Ticket updated!")
                else:
                    print("Could not update ticket")
        elif choice =="6":
            id_to_close=input("Enter Id to Close: ")
            while(not validators.is_valid_int(id_to_close)):
                print("Please enter a number")
                id_to_close=input("Enter Id to Close: ")
            check=manager.close_ticket(int(id_to_close))
            if check : 
                print("Ticket closed successfully")
            else:
                print("Id not Found")
        elif choice =="7":
            id_to_remove=input("Enter Id to delete: ")
            while(not validators.is_valid_int(id_to_remove)):
                print("Please enter a number")
                id_to_remove=input("Enter Id to delete: ")
            ticket_to_remove=manager.find_by_id(int(id_to_remove))
            if ticket_to_remove is None:
                print(f"No ticket with ID {id_to_remove}")
            else:
                print(ticket_to_remove)
                confirm=input("Are you sure you want to delete\n1.Yes\n2.No\nEnter(1-2): ")
                if confirm=="1":
                    if manager.delete_ticket(int(id_to_remove)):
                        print("Ticket deleted")
                    else:
                        print("Could not delete ticket")
                else:
                    print("Deletion cancelled")
        elif choice=="8":
            stats=manager.get_statistics()
            print("----- Statistics -----")
            print(f"Total tickets: {stats['total']}")
            for status, count in stats["by_status"].items():
                print(f"  {status}: {count}")
            print(f"High/Critical tickets: {stats['high_critical']}")
            if stats['most_common_priority'] is None:
                print("Most common property: N/A")
            else:
                print(f"Most common property: {stats['most_common_priority']}")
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

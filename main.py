from ticket_manager import TicketManager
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
    print("9.Saves")
    print("10.Exit")


def main():
    while(True):
        showMenu()
        choice=input("Enter Your Choice :")
        if(choice == "1"):
            title=input("Enter Title : ")
            description=input("Enter Description")
            priority_num=int(input("Priority\n1.Low\n2.Medium\n3.High\n4.Critical\nEnter Choice(1-4): "))
            if(priority_num==1):
                priority="Low"
            elif priority_num==2:
                priority="Medium"
            elif priority_num==3:
                priority="High"
            else:
                priority="Critical"

            created_by=input("Enter name of creator of ticket : ")

            manager.create_ticket(title,description,priority,created_by)
            print("Ticket created!")
        elif (choice=="2"):
            tickets=manager.get_all_tickets()
            count=1
            if(len(tickets)==0):
                print("No tickets yet")
            for ticket in tickets:
                print(ticket)

        elif(choice=="10"):
            print("GoodBye")
            break
        else:
            print("Invalid Option")


if __name__ == "__main__":
    main()

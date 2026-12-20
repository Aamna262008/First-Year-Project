# Helpdesk Ticket Manager

A command-line program written in Python for recording and managing IT helpdesk tickets.
Tickets are kept in a JSON file so they survive between runs, and important actions are
written to a log file.

## What problem it solves

In a small office, support requests arrive by phone, email or in person and get lost or
forgotten. This program gives one place to record every request as a ticket, see what is
still open, update it as work happens, close it when it is done, and get a quick overview
of the workload.

## Features

1. Create a ticket with a title, description, priority and creator name
2. View all tickets
3. View one ticket by its ID
4. Search tickets by title, priority, status or creator
5. Update a ticket's title, description or priority
6. Close a ticket
7. Delete a ticket, with a confirmation step
8. Show statistics: total tickets, count per status, High/Critical count and most common priority
9. Save tickets to `data/tickets.json`
10. Exit (saves automatically)

All user input is validated. Blank text, non-numeric IDs and out-of-range menu choices are
rejected with a message instead of crashing the program.

## Technologies used

- Python 3.13 (standard library only: `json`, `logging`, `datetime`, `os`)
- Git and GitHub
- VS Code with the Python debugger
- pylint for code quality (the project scores 10.00/10)

## Project folder structure

```
First-Year-Prooject/
└── Help desk manager/
    ├── .gitignore          # keeps .venv, caches and logs out of git
    ├── main.py             # menu, user input and printing
    ├── ticket.py           # Ticket class (data model)
    ├── ticket_manager.py   # TicketManager class: create, find, update, close, delete, search, statistics
    ├── storage.py          # load and save tickets as JSON
    ├── validators.py       # input checks that return True or False
    ├── logger_config.py    # sets up logging to logs/helpdesk.log
    ├── data/
    │   └── tickets.json    # saved tickets
    ├── logs/
    │   └── helpdesk.log    # created automatically, not committed
    └── requirements.txt    # empty, no third-party packages needed
```

## Setup

```powershell
git clone https://github.com/Aamna262008/First-Year-Prooject.git
cd "First-Year-Prooject/Help desk manager"
python -m venv .venv
.venv\Scripts\activate
```

On Linux or macOS activate with `source .venv/bin/activate` instead.

There are no dependencies to install. `requirements.txt` is empty on purpose because the
program only uses Python's standard library.

## How to run

From inside the `Help desk manager` folder:

```powershell
python main.py
```

The data and log files are always created next to the scripts, so the program also works
if you run it from another folder, for example `python "Help desk manager/main.py"` from
the repository root.

The `data` folder with `tickets.json` is included. If the file is missing or empty the
program starts with no tickets and creates the file on exit.

## Example use

```
-----MENU------
1.Create Ticket
2.View all Tickets
3.View Ticket by ID
4.Search Tickets
5.Update Ticket
6.Close Ticket
7.Delete Ticket
8.Show Statistics
9.Save
10.Exit
Enter Your Choice :1
Enter Title : Printer not working
Enter Description : The printer on floor 2 shows a paper jam error
Priority
1.Low
2.Medium
3.High
4.Critical
Enter Choice(1-4): 3
Enter name of creator of ticket : Aamna
Ticket created!
-----MENU------
...
Enter Your Choice :3
Enter Id to search: 1
Ticket ID: 1
Title: Printer not working
Description: The printer on floor 2 shows a paper jam error
Priority: High
Status: Open
Created by: Aamna
Created Date: 19-12-2026
```

The log file after this session:

```
2026-12-19 13:20:01,512 INFO Ticket 1 created
2026-12-19 13:20:01,514 INFO Tickets saved
```

## Debugging Note

**Bug:** "View Ticket by ID" always printed `No ticket with ID 1` even though ticket 1
existed and option 2 showed it.

**How I found it:** I set a breakpoint in `find_by_id` in `ticket_manager.py` on the line
`if ticket.ticket_id == ticket_id:` and ran the program with F5. After choosing option 3
and typing 1, the debugger stopped at the breakpoint. In the Variables panel `ticket_id`
was shown as `'1'` (a string, with quotes) while `ticket.ticket_id` was `1` (an int).
Stepping over the `if` showed the comparison being skipped for every ticket, because
`"1" == 1` is `False` in Python.

**Cause:** `input()` always returns a string, and I was passing that string straight to
`find_by_id` without converting it.

**Fix:** convert the text to a number after validating it: `manager.find_by_id(int(id_to_search))`.
Later I moved this into a small helper `ask_int()` in `main.py` so every option that asks
for an ID gets an `int` back and the same bug cannot happen again.

## Testing checklist

- [x] Program starts when tickets.json does not exist
- [x] Program starts when tickets.json is empty
- [x] A valid ticket can be created
- [x] Blank title is rejected
- [x] Invalid priority is rejected
- [x] Invalid menu input does not crash the program
- [x] Tickets remain available after closing and restarting the program
- [x] View by ID works for a valid ID
- [x] Missing ID gives a friendly message
- [x] Search works for title, priority, status and creator
- [x] Update actually changes the chosen ticket
- [x] Close changes status to Closed
- [x] Delete asks for confirmation
- [x] Cancelled deletion keeps the ticket
- [x] Confirmed deletion removes the ticket
- [x] Statistics update correctly after create/update/delete
- [x] Log file records important actions
- [x] .venv and log files are not committed to GitHub
## Known limitation: ticket ID reuse
- The next ID is the highest existing ID plus one. If the ticket with the highest ID is deleted, its ID can be reused by the next ticket. An ID should stay unique to one ticket.
- Example: create 1, create 2, delete 2, create again gives 2.
- Phase 2 will store tickets in a database, where the ID is generated by the database and never depends on what is currently in the file.

## Future improvements

- Store tickets in a PostgreSQL database instead of a JSON file
- Expose the manager as a REST API (for example with FastAPI)
- Add user accounts and authentication so tickets have an owner and an assignee
- Add a web interface instead of the terminal menu
- Package the app with Docker and deploy it to the cloud
- Allow the status to be set to "In Progress" from the update menu

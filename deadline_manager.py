# Deadline Manager

deadlines = []

def add_deadline():
    title = input("Enter task name: ")
    date = input("Enter deadline (DD-MM-YYYY): ")

    deadlines.append({
        "title": title,
        "date": date
    })

    print("Deadline added successfully!\n")


def view_deadlines():
    if len(deadlines) == 0:
        print("No deadlines found.\n")
        return

    print("\n----- DEADLINES -----")
    for i, task in enumerate(deadlines, start=1):
        print(f"{i}. {task['title']} - {task['date']}")
    print()


def delete_deadline():
    view_deadlines()

    if len(deadlines) == 0:
        return

    try:
        index = int(input("Enter task number to delete: ")) - 1

        if 0 <= index < len(deadlines):
            removed = deadlines.pop(index)
            print(f"{removed['title']} deleted successfully!\n")
        else:
            print("Invalid task number.\n")

    except ValueError:
        print("Please enter a valid number.\n")


while True:
    print("===== DEADLINE MANAGER =====")
    print("1. Add Deadline")
    print("2. View Deadlines")
    print("3. Delete Deadline")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_deadline()

    elif choice == "2":
        view_deadlines()

    elif choice == "3":
        delete_deadline()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.\n")


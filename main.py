
# Import functions from todolist.py
from to_do_list import add_task, complete_task, delete_task, list_tasks

# Import file storage functions
from storage import save_tasks, load_tasks


# Load previously saved tasks when the program starts
tasks = load_tasks()


# Function to display the menu
def display_menu():
    print("\n===== PERSONAL TO-DO LIST MANAGER =====")
    print("(A) Add a new task")
    print("(C) Mark a task as completed")
    print("(D) Delete a task")
    print("(L) List all tasks")
    print("(Q) Quit")


# Main program loop
while True:
    display_menu()

    choice = input("\nEnter your choice: ").strip().upper()

    if choice == "A":
        title = input("Enter the task title: ")

        due_date = input(
            "Enter due date (YYYY-MM-DD) or press Enter to skip: "
        )

        if due_date == "":
            due_date = None

        add_task(tasks, title, due_date)

    elif choice == "C":
        list_tasks(tasks)

        try:
            index = int(input("Enter task number to complete: "))
            complete_task(tasks, index)

        except ValueError:
            print("Error: Please enter a valid number.")

    elif choice == "D":
        list_tasks(tasks)

        try:
            index = int(input("Enter task number to delete: "))
            delete_task(tasks, index)

        except ValueError:
            print("Error: Please enter a valid number.")

    elif choice == "L":
        list_tasks(tasks)

    elif choice == "Q":
        save_choice = input(
            "Would you like to save your tasks before quitting? (Y/N): "
        ).strip().upper()

        if save_choice == "Y":
            save_tasks(tasks)
        elif save_choice == "N":
            print("Your tasks were not saved.")
        else:
            print("Invalid response. Your tasks were not saved.")

        print("Thank you for using the To-Do List Manager!")
        break

    else:
        print("Invalid choice. Please select A, C, D, L, or Q.")


# Import the required modules
import datetime
from task import Task
# Requires colorama; install with: pip install colorama).
from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# Function to add a new task
def add_task(task_list, title, due_date=None):

    try:
        # Convert the due date string into a date object
        if due_date:
            due_date = datetime.datetime.strptime(
                due_date, "%Y-%m-%d"
            ).date()

        # Create a new Task object
        new_task = Task(title, due_date)

        # Add the task to the list
        task_list.append(new_task)

        print("Task added successfully!")

    except ValueError:
        print("Error: Invalid date format. Please use YYYY-MM-DD.")


# Function to mark a task as completed
def complete_task(task_list, index):

    try:
        task_list[index].completed = True
        print("Task marked as completed!")

    except IndexError:
        print("Error: Invalid task index. Task not found.")


# Function to delete a task
def delete_task(task_list, index):

    try:
        removed_task = task_list.pop(index)
        print("Task deleted successfully:", removed_task.title)

    except IndexError:
        print("Error: Invalid task index. Task not found.")


# Function to display all tasks

def list_tasks(task_list):

    if not task_list:
        print(Fore.YELLOW + "Your to-do list is empty.")
        return

    today = datetime.date.today()

    print(Fore.CYAN + "\n===== YOUR TO-DO LIST =====")

    for index, task in enumerate(task_list):

        # Display completed tasks in green
        if task.completed:
            status = Fore.GREEN + "[X] Completed"
            color = Fore.GREEN

        # Display overdue tasks in red
        elif task.due_date and task.due_date < today:
            status = Fore.RED + "[!] Overdue"
            color = Fore.RED

        # Display pending tasks in yellow
        else:
            status = Fore.YELLOW + "[-] Pending"
            color = Fore.YELLOW

        print(f"{index}. {status}{Style.RESET_ALL} - {color}{task.title}")

        if task.due_date:
            print(f"   Due Date: {task.due_date}")
        else:
            print("   Due Date: Not specified")

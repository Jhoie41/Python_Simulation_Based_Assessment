
# Import required modules
import os
import csv
import datetime
from task import Task

# Name of the file used to store tasks
FILE_NAME = "tasks.csv"


# Function to save tasks to a CSV file
def save_tasks(task_list):
    try:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)

            # Write the column headings
            writer.writerow(["title", "due_date", "completed"])

            # Write each task
            for task in task_list:
                if task.due_date:
                    due_date = task.due_date.isoformat()
                else:
                    due_date = ""

                writer.writerow([
                    task.title,
                    due_date,
                    task.completed
                ])

        print("Tasks saved successfully!")

    except OSError as error:
        print(f"Error saving tasks: {error}")


# Function to load tasks from a CSV file
def load_tasks():
    task_list = []

    # Check whether the file exists
    if not os.path.exists(FILE_NAME):
        print("No saved task file found. Starting with an empty list.")
        return task_list

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                title = row["title"]

                # Convert the saved date back to a date object
                if row["due_date"]:
                    due_date = datetime.date.fromisoformat(
                        row["due_date"]
                    )
                else:
                    due_date = None

                # Convert the saved completion status to a Boolean
                completed = row["completed"].lower() == "true"

                # Reconstruct the Task object
                task = Task(title, due_date, completed)

                task_list.append(task)

        print("Tasks loaded successfully!")

    except (OSError, ValueError, KeyError) as error:
        print(f"Error loading tasks: {error}")
        print("Starting with an empty task list.")
        task_list = []

    return task_list

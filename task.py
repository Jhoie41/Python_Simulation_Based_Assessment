# Import the datetime module
import datetime


# Define the Task class
class Task:

    # Initialize the task attributes
    def __init__(self, title, due_date=None, completed=False):
        self.title = title
        self.due_date = due_date
        self.completed = completed

    # Return a formatted string representation of the task
    def __str__(self):
        # Check whether the task is completed
        if self.completed:
            status = "[X]"
        else:
            status = "[-]"

        # Format the due date if one exists
        if self.due_date:
            return f"{status} {self.title} (due {self.due_date})"
        else:
            return f"{status} {self.title}"

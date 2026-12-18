# Python_Simulation_Based_Assessment
Person to-do list manager
# Personal To-Do List Manager

## Project Description

The Personal To-Do List Manager is a Python application that allows users to organize and manage their daily tasks. Users can add tasks, mark tasks as completed, delete tasks, and view their task list.

The application also supports file storage, allowing tasks to be saved and loaded when the program starts again.

## Features

- Add new tasks with optional due dates.
- Mark tasks as completed.
- Delete tasks.
- Display all tasks and their status.
- Identify overdue tasks.
- Save tasks to a CSV file.
- Load previously saved tasks when the application starts.
- Color-coded task display using Colorama.

## Project Files

| File | Description |
|---|---|
| `task.py` | Contains the Task class. |
| `todolist.py` | Contains functions for adding, completing, deleting, and listing tasks. |
| `storage.py` | Handles saving and loading tasks using CSV. |
| `main.py` | Contains the interactive menu and main program loop. |

## Requirements

- Python 3
- Colorama

## Installation

1. Clone or download this repository.
2. Open the project folder in your terminal.
3. Install the required package:

```bash
py -m pip install -r requirements.txt
```

## How to Run

Run the following command:

```bash
py main.py
```

## Menu Options

- **A:** Add a new task.
- **C:** Mark a task as completed.
- **D:** Delete a task.
- **L:** List all tasks.
- **Q:** Quit and choose whether to save tasks.

## Sample Output

### 1. Adding Tasks

```text
Enter your choice: a
Enter the task title: write a review
Enter due date (YYYY-MM-DD) or press Enter to skip: 2026-12-12
Task added successfully!
```

### 2. Listing Tasks

```text
Enter your choice: l

===== YOUR TO-DO LIST =====
0. [-] Pending - exercise
   Due Date: 2027-01-01
1. [X] Completed - Learn Python
   Due Date: 2027-01-14
2. [-] Pending - Go to store
   Due Date: 2026-12-23
3. [X] Completed - sleep
   Due Date: 2026-12-19
4. [!] Overdue - write a review
   Due Date: 2026-12-12
```

### 3. Completing a Task

```text
Enter your choice: C

Enter task number to complete: 0
Task marked as completed!
```

### 4. Deleting a Task

```text
Enter your choice: D

Enter task number to delete: 0
Task deleted successfully: Learn Python
```

### 5. Saving Tasks

```text
Enter your choice: Q
Would you like to save your tasks before quitting? (Y/N): Y
Tasks saved successfully!
Thank you for using the To-Do List Manager!
```

## What I Learned

Through this project, I practiced object-oriented programming by creating a Task class. I also learned how to organize code into modules, use functions to manage tasks, handle errors with try/except blocks, and store information in CSV files.

I also practiced using the os and csv modules and installing an external package with pip. This project helped me understand how different Python concepts work together to build a practical application.

# Student Task Tracker

A simple Python command-line application that helps students organize academic and personal tasks. Tasks are saved locally in a JSON file, so they remain available after the program is closed.

## Project Description

The Student Task Tracker is a beginner-friendly personal project created to practice Python programming, functions, file handling, JSON data storage, and menu-driven application design.

## Technologies Used

- Python 3
- JSON for local task storage
- Python standard library (`pathlib`, `json`, `datetime`)

## Features

- Add a task with a title
- View all tasks and their completion status
- Mark a task as completed
- Delete a task
- Automatically save tasks in `tasks.json`
- Simple text-based menu

## Project Structure

```text
student-task-tracker/
├── main.py
├── README.md
├── .gitignore
└── tasks.json       # Created automatically when tasks are saved
```

## Requirements

- Python 3.8 or later
- No third-party packages are required

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/student-task-tracker.git
   ```

2. Open the project folder:

   ```bash
   cd student-task-tracker
   ```

3. Run the program:

   ```bash
   python main.py
   ```

   On some systems, use:

   ```bash
   python3 main.py
   ```

4. Choose an option from the menu and follow the prompts.

## Example

```text
=== Student Task Tracker ===
1. View tasks
2. Add task
3. Mark task complete
4. Delete task
5. Exit
Choose an option (1-5):
```

## Learning Outcomes

- Writing and organizing Python functions
- Using lists and dictionaries
- Reading and writing JSON files
- Handling user input and invalid values
- Building a simple interactive application

## Author

Student project for academic/personal learning.

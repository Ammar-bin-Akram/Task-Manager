# Task Manager CLI

<!-- Use Copilot to generate:
- Project description
- Features list
- Installation instructions
- Usage examples
- Contributing guidelines
-->

## Project Description

Task Manager CLI is a simple command-line application for managing your daily tasks. It allows you to add, list, sort, complete, and delete tasks, each with a priority and status. Tasks are stored persistently in a file.

## Features

- Add new tasks with title, description, and priority (high, medium, low)
- List all tasks
- Sort tasks by priority
- Mark tasks as complete
- Delete tasks
- Persistent storage using JSON files

## Installation

1. Clone this repository or download the source code.
2. Ensure you have Python 3.7+ installed.
3. (Optional) Create and activate a virtual environment:
   ```sh
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. No external dependencies are required.

## Usage

Run the CLI with:

```sh
python task_manager.py
```

You will be prompted for commands:

- `add` - Add a new task
- `list` - List all tasks
- `sort` - List tasks sorted by priority
- `complete` - Mark a task as complete
- `delete` - Delete a task
- `quit` - Exit the program

### Example

```
Welcome to the Task Manager!
Enter a command (add, list, sort, complete, delete, quit): add
Enter task title: Buy groceries
Enter task description: Milk, eggs, bread
Enter task priority (low, medium, high): high
Task added.
Enter a command (add, list, sort, complete, delete, quit): list
ID: 1, Title: Buy groceries, Priority: high, Status: pending
```

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a new branch for your feature or bugfix.
3. Make your changes and add tests if applicable.
4. Submit a pull request with a clear description of your changes.


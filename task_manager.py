# Task class to represent a task with id, title, description, status, and created_at
# Include methods to mark as complete and convert to dictionary
# TaskManager class to manage a list of tasks
# Methods: add_task, list_tasks, complete_task, delete_task, save_to_file, load_from_file

from task import Task
from datetime import datetime

import json
import csv

class TaskManager:
    def __init__(self):
        """
        Initialize a new TaskManager with an empty task list and next_id set to 1.
        """
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, description, priority='medium', due_date=None):
        """
        Add a new task to the task list with the given title, description, priority, and optional due_date.
        due_date should be a datetime object or None.
        """
        try:
            task = Task(self.next_id, title, description, priority, due_date)
            self.tasks.append(task)
            self.next_id += 1
        except Exception as e:
            print(f"Error adding task: {e}")

    def list_tasks(self, sort_by_priority=False, sort_by_due_date=False):
        """
        List all tasks as dictionaries. If sort_by_priority is True, tasks are sorted by priority.
        If sort_by_due_date is True, tasks are sorted by due date.
        """
        try:
            if sort_by_due_date:
                return [task.to_dict() for task in self.get_tasks_sorted_by_due_date()]
            if sort_by_priority:
                return [task.to_dict() for task in self.get_tasks_sorted_by_priority()]
            return [task.to_dict() for task in self.tasks]
        except Exception as e:
            print(f"Error listing tasks: {e}")
            return []
        
    # Method to search tasks by keyword in title or description
    # Should be case-insensitive
    # Return list of matching tasks
    def search_tasks(self, keyword):
        """
        Search tasks by keyword in title or description (case-insensitive).
        Returns a list of matching tasks as dictionaries.
        """
        try:
            keyword_lower = keyword.lower()
            matching_tasks = [
                task.to_dict() for task in self.tasks
                if keyword_lower in task.title.lower() or keyword_lower in task.description.lower()
            ]
            return matching_tasks
        except Exception as e:
            print(f"Error searching tasks: {e}")
            return []
        

    # Method to filter tasks by status (pending, completed)
    # Return filtered list of tasks
    def filter_by_status(self, status):
        """
        Filter tasks by status ('pending' or 'completed').
        Returns a list of filtered tasks as dictionaries.
        """
        try:
            status_lower = status.lower()
            filtered_tasks = [
                task.to_dict() for task in self.tasks
                if task.status.lower() == status_lower
            ]
            return filtered_tasks
        except Exception as e:
            print(f"Error filtering tasks by status: {e}")
            return []
        

    # Method to get task statistics
    # Return dictionary with total, completed, pending counts
    def get_statistics(self):
        """
        Get statistics about the tasks.
        Returns a dictionary with total, completed, and pending task counts.
        """
        try:
            total = len(self.tasks)
            completed = sum(1 for task in self.tasks if task.status == 'completed')
            pending = total - completed
            return {
                'total': total,
                'completed': completed,
                'pending': pending
            }
        except Exception as e:
            print(f"Error getting task statistics: {e}")
            return {
                'total': 0,
                'completed': 0,
                'pending': 0
            }

    def get_tasks_sorted_by_priority(self):
        """
        Return the list of tasks sorted by priority (high, medium, low).
        """
        try:
            priority_order = {'high': 1, 'medium': 2, 'low': 3}
            return sorted(
                self.tasks,
                key=lambda task: priority_order.get(task.priority, priority_order['medium'])
            )
        except Exception as e:
            print(f"Error sorting tasks by priority: {e}")
            return self.tasks

    def get_tasks_sorted_by_due_date(self):
        """
        Return the list of tasks sorted by due date (earliest first, None at the end).
        """
        try:
            return sorted(
                self.tasks,
                key=lambda task: (task.due_date is None, task.due_date)
            )
        except Exception as e:
            print(f"Error sorting tasks by due date: {e}")
            return self.tasks

    def list_tasks_by_priority(self):
        """
        List all tasks as dictionaries, sorted by priority.
        """
        try:
            return [task.to_dict() for task in self.get_tasks_sorted_by_priority()]
        except Exception as e:
            print(f"Error listing tasks by priority: {e}")
            return []

    def list_tasks_by_due_date(self):
        """
        List all tasks as dictionaries, sorted by due date.
        """
        try:
            return [task.to_dict() for task in self.get_tasks_sorted_by_due_date()]
        except Exception as e:
            print(f"Error listing tasks by due date: {e}")
            return []

    def complete_task(self, task_id):
        """
        Mark the task with the given task_id as complete.
        Returns True if successful, False otherwise.
        """
        try:
            for task in self.tasks:
                if task.task_id == task_id:
                    task.mark_complete()
                    return True
            print(f"Task with ID {task_id} not found.")
            return False
        except Exception as e:
            print(f"Error completing task: {e}")
            return False

    def delete_task(self, task_id):
        """
        Delete the task with the given task_id from the task list.
        Returns True if successful, False otherwise.
        """
        try:
            for i, task in enumerate(self.tasks):
                if task.task_id == task_id:
                    del self.tasks[i]
                    return True
            print(f"Task with ID {task_id} not found.")
            return False
        except Exception as e:
            print(f"Error deleting task: {e}")
            return False

    def save_to_file(self, filename):
        """
        Save all tasks to a file in JSON format.
        """
        try:
            with open(filename, 'w') as f:
                json.dump([task.to_dict() for task in self.tasks], f)
        except (IOError, PermissionError) as e:
            print(f"Error saving to file: {e}")
        except Exception as e:
            print(f"Unexpected error saving to file: {e}")

    def load_from_file(self, filename):
        """
        Load tasks from a JSON file and populate the task list.
        """
        try:
            with open(filename, 'r') as f:
                tasks_data = json.load(f)
                self.tasks = []
                for task_data in tasks_data:
                    try:
                        due_date = None
                        if task_data.get('due_date'):
                            due_date = datetime.fromisoformat(task_data['due_date'])
                        task = Task(
                            task_data['task_id'],
                            task_data['title'],
                            task_data['description'],
                            task_data.get('priority', 'medium'),
                            due_date
                        )
                        task.status = task_data['status']
                        task.created_at = datetime.fromisoformat(task_data['created_at'])
                        self.tasks.append(task)
                    except Exception as e:
                        print(f"Error loading task: {e}")
                if self.tasks:
                    self.next_id = max(task.task_id for task in self.tasks) + 1
                else:
                    self.next_id = 1
        except FileNotFoundError:
            print(f"File {filename} not found. Starting with empty task list.")
        except json.JSONDecodeError:
            print(f"Error reading JSON from {filename}. Starting with empty task list.")
        except (IOError, PermissionError) as e:
            print(f"Error loading from file: {e}")
        except Exception as e:
            print(f"Unexpected error loading from file: {e}")

    def export_to_csv(self, filename):
        """
        Export all tasks to a CSV file, including all task fields.
        """
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'task_id', 'title', 'description', 'priority',
                    'status', 'created_at', 'due_date'
                ]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                for task in self.tasks:
                    task_dict = task.to_dict()
                    writer.writerow(task_dict)
            print(f"Tasks exported to {filename}")
        except Exception as e:
            print(f"Error exporting tasks to CSV: {e}")


# Command-line interface for task manager
# Commands: add, list, sort, complete, delete, quit
# Use input() to get user commands
# Main loop to keep program running

def main():
    """
    Main loop for the command-line interface of the Task Manager.
    Handles user input and executes commands.
    """
    # ANSI color codes
    COLOR_GREEN = "\033[92m"
    COLOR_YELLOW = "\033[93m"
    COLOR_RED = "\033[91m"
    COLOR_RESET = "\033[0m"

    manager = TaskManager()
    print("Welcome to the Task Manager!")
    
    while True:
        command = input("Enter a command (add, list, sort, complete, delete, quit): ").strip().lower()
        
        if command == 'add':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            priority = input("Enter task priority (low, medium, high): ").strip().lower()
            if priority not in ['low', 'medium', 'high']:
                priority = 'medium'
            due_date_str = input("Enter due date (YYYY-MM-DD HH:MM) or leave blank: ").strip()
            due_date = None
            if due_date_str:
                try:
                    due_date = datetime.strptime(due_date_str, "%Y-%m-%d %H:%M")
                except ValueError:
                    print("Invalid date format. Due date will be ignored.")
            manager.add_task(title, description, priority, due_date)
            print("Task added.")
        
        elif command == 'list':
            tasks = manager.list_tasks()
            if not tasks:
                print("No tasks available.")
            else:
                for task in tasks:
                    overdue = False
                    if task.get('due_date'):
                        overdue = Task(
                            task['task_id'],
                            task['title'],
                            task['description'],
                            task['priority'],
                            datetime.fromisoformat(task['due_date'])
                        ).is_overdue()
                    # Determine color
                    if task['status'] == 'completed':
                        color = COLOR_GREEN
                    elif overdue:
                        color = COLOR_RED
                    else:
                        color = COLOR_YELLOW
                    print(f"{color}ID: {task['task_id']}, Title: {task['title']}, Priority: {task['priority']}, Status: {task['status']}, Due: {task.get('due_date')}{' (OVERDUE)' if overdue else ''}{COLOR_RESET}")

        elif command == 'sort':
            tasks = manager.list_tasks_by_priority()
            if not tasks:
                print("No tasks available.")
            else:
                print("Tasks sorted by priority (high to low):")
                for task in tasks:
                    print(f"ID: {task['task_id']}, Title: {task['title']}, Priority: {task['priority']}, Status: {task['status']}")
        
        elif command == 'due':
            tasks = manager.list_tasks_by_due_date()
            if not tasks:
                print("No tasks available.")
            else:
                print("Tasks sorted by due date (earliest first):")
                for task in tasks:
                    overdue = False
                    if task.get('due_date'):
                        overdue = Task(
                            task['task_id'],
                            task['title'],
                            task['description'],
                            task['priority'],
                            datetime.fromisoformat(task['due_date'])
                        ).is_overdue()
                    # Determine color
                    if task['status'] == 'completed':
                        color = COLOR_GREEN
                    elif overdue:
                        color = COLOR_RED
                    else:
                        color = COLOR_YELLOW
                    print(f"{color}ID: {task['task_id']}, Title: {task['title']}, Due: {task.get('due_date')}{' (OVERDUE)' if overdue else ''}, Status: {task['status']}{COLOR_RESET}")

        elif command == 'complete':
            task_id = int(input("Enter task ID to mark as complete: "))
            if manager.complete_task(task_id):
                print("Task marked as complete.")
            else:
                print("Task not found.")
        
        elif command == 'delete':
            task_id = int(input("Enter task ID to delete: "))
            if manager.delete_task(task_id):
                print("Task deleted.")
            else:
                print("Task not found.")
        
        elif command == 'quit':
            print("Exiting Task Manager. Goodbye!")
            break

        elif command == 'export':
            filename = input("Enter CSV filename to export tasks: ").strip()
            manager.export_to_csv(filename)

        else:
            print("Invalid command. Please try again.")

if __name__ == "__main__":
    main()
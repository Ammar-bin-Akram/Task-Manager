# Comprehensive test suite for Task and TaskManager classes
# Test task creation, completion, task manager operations
# Use unittest framework

import unittest
from task_manager import Task, TaskManager

class TestTask(unittest.TestCase):
    def test_task_creation(self):
        task = Task(1, "Test Task", "This is a test task", "high")
        self.assertEqual(task.task_id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "This is a test task")
        self.assertEqual(task.priority, "high")
        self.assertEqual(task.status, "pending")

    def test_task_completion(self):
        task = Task(1, "Test Task", "This is a test task", "high")
        task.mark_complete()
        self.assertEqual(task.status, "completed")

    def test_set_priority(self):
        task = Task(1, "Test Task", "This is a test task", "medium")
        task.set_priority("high")
        self.assertEqual(task.priority, "high")
        with self.assertRaises(ValueError):
            task.set_priority("urgent")

    def test_to_dict(self):
        task = Task(1, "Test Task", "This is a test task", "low")
        task_dict = task.to_dict()
        self.assertEqual(task_dict['task_id'], 1)
        self.assertEqual(task_dict['title'], "Test Task")
        self.assertEqual(task_dict['description'], "This is a test task")
        self.assertEqual(task_dict['priority'], "low")
        self.assertEqual(task_dict['status'], "pending")
        self.assertIn('created_at', task_dict)

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_add_task(self):
        self.manager.add_task("Task 1", "Description 1", "high")
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(self.manager.tasks[0].title, "Task 1")

    def test_list_tasks(self):
        self.manager.add_task("Task 1", "Description 1", "high")
        self.manager.add_task("Task 2", "Description 2", "low")
        tasks = self.manager.list_tasks()
        self.assertEqual(len(tasks), 2)

    def test_complete_task(self):
        self.manager.add_task("Task 1", "Description 1", "high")
        self.manager.complete_task(1)
        self.assertEqual(self.manager.tasks[0].status, "completed")

    def test_delete_task(self):
        self.manager.add_task("Task 1", "Description 1", "high")
        self.manager.delete_task(1)
        self.assertEqual(len(self.manager.tasks), 0)

    def test_list_tasks_by_priority(self):
        self.manager.add_task("Task 1", "Description 1", "low")
        self.manager.add_task("Task 2", "Description 2", "high")
        tasks = self.manager.list_tasks_by_priority()
        self.assertEqual(tasks[0]['priority'], "high")
        self.assertEqual(tasks[1]['priority'], "low")

    def test_delete_task(self):
        self.manager.add_task("Task 1", "Description 1", "high")
        self.manager.delete_task(1)
        self.assertEqual(len(self.manager.tasks), 0)


# Test case: Creating task with valid data
# Test case: Marking task as complete
# Test case: Adding task to task manager
# Test case: Listing all tasks
# Test case: Completing a task by ID
# Test case: Deleting a task by ID
# Test case: Saving and loading tasks from file




if __name__ == '__main__':
    unittest.main()
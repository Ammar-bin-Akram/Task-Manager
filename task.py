from datetime import datetime

class Task:
    def __init__(self, task_id, title, description, priority='medium', due_date=None):
        """
        Initialize a new Task with the given id, title, description, priority, and optional due_date.
        Sets status to 'pending' and records the creation time.
        due_date should be a datetime object or None.
        """
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority  # 'high', 'medium', 'low'
        self.status = 'pending'
        self.created_at = datetime.now()
        self.due_date = due_date  # datetime object or None

    def mark_complete(self):
        """
        Mark this task as completed by setting its status to 'completed'.
        """
        self.status = 'completed'

    def set_priority(self, priority):
        """
        Set the priority of the task.
        Raises ValueError if the priority is not 'high', 'medium', or 'low'.
        """
        if priority.lower() in ['high', 'medium', 'low']:
            self.priority = priority.lower()
        else:
            raise ValueError("Priority must be 'high', 'medium', or 'low'")

    def is_overdue(self):
        """
        Check if the task is overdue (due_date is set and in the past, and not completed).
        Returns True if overdue, False otherwise.
        """
        return (
            self.due_date is not None and
            datetime.now() > self.due_date and
            self.status != 'completed'
        )

    def to_dict(self):
        """
        Convert the task to a dictionary suitable for serialization.
        Includes due_date as ISO string if set, else None.
        """
        return {
            'task_id': self.task_id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'status': self.status,
            'created_at': self.created_at.isoformat(),
            'due_date': self.due_date.isoformat() if self.due_date else None
        }
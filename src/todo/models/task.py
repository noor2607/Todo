"""
Task model for the Todo CLI application.

This module defines the Task and TaskCollection classes that represent
the core data models for the todo application.
"""

from datetime import datetime
from typing import Dict, List, Optional
from ..lib.utils import validate_priority, validate_tags, normalize_priority, normalize_tags


class Task:
    """
    Represents a single todo task.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task
        description (str): Description of the task
        completed (bool): Completion status of the task
        priority (str): Priority level of the task ("high", "medium", "low")
        tags (List[str]): List of tags/categories associated with the task
        due_date (datetime or None): Optional due date for the task
        recurrence_pattern (str or None): Recurrence pattern ("daily", "weekly", "monthly", or None)
        recurrence_end_date (datetime or None): End date for recurrence (optional)
        original_task_id (int or None): ID of the original task for recurring task instances
        reminder_datetime (datetime or None): Time for reminder notification (optional)
        created_at (datetime): Timestamp when the task was created
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False,
                 priority: str = "medium", tags: List[str] = None, due_date=None,
                 recurrence_pattern=None, recurrence_end_date=None, original_task_id=None,
                 reminder_datetime=None):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Description of the task (optional)
            completed (bool): Completion status of the task (default: False)
            priority (str): Priority level of the task (default: "medium")
            tags (List[str]): List of tags for the task (default: [])
            due_date (datetime or None): Due date for the task (default: None)
            recurrence_pattern (str or None): Recurrence pattern ("daily", "weekly", "monthly", or None)
            recurrence_end_date (datetime or None): End date for recurrence (optional)
            original_task_id (int or None): ID of the original task for recurring task instances (default: None)
            reminder_datetime (datetime or None): Time for reminder notification (optional)

        Raises:
            ValueError: If title is empty, id is not positive, or priority/tags are invalid
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        if task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        if len(title) > 255:
            raise ValueError("Title must be 255 characters or less")
        if len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")
        if not validate_priority(priority):
            raise ValueError(f"Invalid priority: {priority}. Must be 'high', 'medium', or 'low'")
        if not validate_tags(tags or []):
            raise ValueError("Invalid tags: too many tags or invalid tag format")

        # Validate recurrence pattern if provided
        if recurrence_pattern is not None:
            valid_patterns = ["daily", "weekly", "monthly"]
            if recurrence_pattern not in valid_patterns:
                raise ValueError(f"Invalid recurrence pattern: {recurrence_pattern}. Must be one of {valid_patterns}")

        # Validate recurrence end date if provided
        if recurrence_end_date is not None and due_date is not None and recurrence_end_date < due_date:
            raise ValueError("Recurrence end date cannot be before due date")

        # Validate original_task_id if provided
        if original_task_id is not None and original_task_id <= 0:
            raise ValueError("Original task ID must be a positive integer")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.completed = completed
        self.priority = normalize_priority(priority)
        self.tags = normalize_tags(tags) if tags else []
        self.due_date = due_date
        self.recurrence_pattern = recurrence_pattern
        self.recurrence_end_date = recurrence_end_date
        self.original_task_id = original_task_id
        self.reminder_datetime = reminder_datetime
        self.created_at = datetime.now()

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed}, priority='{self.priority}', recurrence_pattern={self.recurrence_pattern})"

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.completed == other.completed and
                self.priority == other.priority and
                self.tags == other.tags and
                self.due_date == other.due_date and
                self.recurrence_pattern == other.recurrence_pattern and
                self.recurrence_end_date == other.recurrence_end_date and
                self.original_task_id == other.original_task_id and
                self.reminder_datetime == other.reminder_datetime)

    def to_dict(self) -> Dict:
        """
        Convert the Task to a dictionary representation.

        Returns:
            Dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority,
            "tags": self.tags,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "recurrence_pattern": self.recurrence_pattern,
            "recurrence_end_date": self.recurrence_end_date.isoformat() if self.recurrence_end_date else None,
            "original_task_id": self.original_task_id,
            "reminder_datetime": self.reminder_datetime.isoformat() if self.reminder_datetime else None,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        """
        Create a Task instance from a dictionary.

        Args:
            data (Dict): Dictionary containing task data

        Returns:
            Task: Task instance created from the dictionary
        """
        from ..lib.utils import parse_date  # Import here to avoid circular import

        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            priority=data.get("priority", "medium"),
            tags=data.get("tags", []),
            due_date=parse_date(data.get("due_date")) if data.get("due_date") else None,
            recurrence_pattern=data.get("recurrence_pattern"),
            recurrence_end_date=parse_date(data.get("recurrence_end_date")) if data.get("recurrence_end_date") else None,
            original_task_id=data.get("original_task_id"),
            reminder_datetime=parse_date(data.get("reminder_datetime")) if data.get("reminder_datetime") else None
        )


class TaskCollection:
    """
    In-memory storage container for all tasks in the application.

    Attributes:
        tasks (Dict[int, Task]): Collection of Task objects, indexed by ID
        next_id (int): Counter for generating next available ID
    """

    def __init__(self):
        """
        Initialize a TaskCollection instance.
        """
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1

    def add_task(self, title: str, description: str = "", priority: str = "medium",
                 tags: List[str] = None, due_date=None, recurrence_pattern=None,
                 recurrence_end_date=None, reminder_datetime=None) -> Task:
        """
        Add a new task to the collection.

        Args:
            title (str): Title of the task
            description (str): Description of the task (optional)
            priority (str): Priority level of the task (default: "medium")
            tags (List[str]): List of tags for the task (default: [])
            due_date (datetime or None): Due date for the task (default: None)
            recurrence_pattern (str or None): Recurrence pattern (default: None)
            recurrence_end_date (datetime or None): End date for recurrence (default: None)
            reminder_datetime (datetime or None): Time for reminder notification (default: None)

        Returns:
            Task: The newly created task
        """
        task = Task(self.next_id, title, description, completed=False,
                   priority=priority, tags=tags or [], due_date=due_date,
                   recurrence_pattern=recurrence_pattern,
                   recurrence_end_date=recurrence_end_date,
                   reminder_datetime=reminder_datetime)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self.tasks.get(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None, priority: Optional[str] = None,
                   tags: Optional[List[str]] = None, due_date=...,
                   recurrence_pattern=..., recurrence_end_date=...,
                   reminder_datetime=...) -> Optional[Task]:
        """
        Update a task's details.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)
            priority (Optional[str]): New priority (if provided)
            tags (Optional[List[str]]): New tags (if provided)
            due_date (datetime or None): New due date (if provided, use ... to skip)
            recurrence_pattern (str or None): New recurrence pattern (if provided, use ... to skip)
            recurrence_end_date (datetime or None): New end date for recurrence (if provided, use ... to skip)
            reminder_datetime (datetime or None): New reminder time (if provided, use ... to skip)

        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        if task_id not in self.tasks:
            return None

        task = self.tasks[task_id]

        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()
        if priority is not None:
            if not validate_priority(priority):
                raise ValueError(f"Invalid priority: {priority}. Must be 'high', 'medium', or 'low'")
            task.priority = normalize_priority(priority)
        if tags is not None:
            if not validate_tags(tags):
                raise ValueError("Invalid tags: too many tags or invalid tag format")
            task.tags = normalize_tags(tags)
        if due_date is not ...:  # Only update if due_date parameter was explicitly provided
            task.due_date = due_date
        if recurrence_pattern is not ...:  # Only update if recurrence_pattern parameter was explicitly provided
            if recurrence_pattern is not None:
                valid_patterns = ["daily", "weekly", "monthly"]
                if recurrence_pattern not in valid_patterns:
                    raise ValueError(f"Invalid recurrence pattern: {recurrence_pattern}. Must be one of {valid_patterns}")
            task.recurrence_pattern = recurrence_pattern
        if recurrence_end_date is not ...:  # Only update if recurrence_end_date parameter was explicitly provided
            if recurrence_end_date is not None and task.due_date is not None and recurrence_end_date < task.due_date:
                raise ValueError("Recurrence end date cannot be before due date")
            task.recurrence_end_date = recurrence_end_date
        if reminder_datetime is not ...:  # Only update if reminder_datetime parameter was explicitly provided
            task.reminder_datetime = reminder_datetime

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def list_tasks(self) -> List[Task]:
        """
        List all tasks in the collection.

        Returns:
            List[Task]: List of all tasks
        """
        return list(self.tasks.values())

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id (int): ID of the task to mark complete

        Returns:
            bool: True if task was marked complete, False if not found
        """
        task = self.tasks.get(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id (int): ID of the task to mark incomplete

        Returns:
            bool: True if task was marked incomplete, False if not found
        """
        task = self.tasks.get(task_id)
        if task:
            task.completed = False
            return True
        return False

    def get_completed_tasks(self) -> List[Task]:
        """
        Get all completed tasks.

        Returns:
            List[Task]: List of completed tasks
        """
        return [task for task in self.tasks.values() if task.completed]

    def get_incomplete_tasks(self) -> List[Task]:
        """
        Get all incomplete tasks.

        Returns:
            List[Task]: List of incomplete tasks
        """
        return [task for task in self.tasks.values() if not task.completed]
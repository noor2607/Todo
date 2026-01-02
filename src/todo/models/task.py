"""
Task model for the Todo CLI application.

This module defines the Task and TaskCollection classes that represent
the core data models for the todo application.
"""

from typing import Dict, List, Optional


class Task:
    """
    Represents a single todo task.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task
        description (str): Description of the task
        completed (bool): Completion status of the task
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Description of the task (optional)
            completed (bool): Completion status of the task (default: False)

        Raises:
            ValueError: If title is empty or id is not positive
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        if task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        if len(title) > 255:
            raise ValueError("Title must be 255 characters or less")
        if len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.completed = completed

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed})"

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.completed == other.completed)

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
            "completed": self.completed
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
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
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

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the collection.

        Args:
            title (str): Title of the task
            description (str): Description of the task (optional)

        Returns:
            Task: The newly created task
        """
        task = Task(self.next_id, title, description, completed=False)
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
                   description: Optional[str] = None) -> Optional[Task]:
        """
        Update a task's details.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)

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
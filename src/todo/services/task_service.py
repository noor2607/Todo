"""
Task service for the Todo CLI application.

This module provides the business logic for task operations.
"""

from typing import List, Optional
from ..models.task import Task, TaskCollection


class TaskService:
    """
    Service class that handles business logic for task operations.
    """

    def __init__(self):
        """
        Initialize the TaskService with a TaskCollection.
        """
        self.task_collection = TaskCollection()

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task.

        Args:
            title (str): Title of the task
            description (str): Description of the task (optional)

        Returns:
            Task: The newly created task

        Raises:
            ValueError: If title is invalid
        """
        return self.task_collection.add_task(title, description)

    def list_tasks(self) -> List[Task]:
        """
        List all tasks.

        Returns:
            List[Task]: List of all tasks
        """
        return self.task_collection.list_tasks()

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self.task_collection.get_task(task_id)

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
        return self.task_collection.update_task(task_id, title, description)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        return self.task_collection.delete_task(task_id)

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id (int): ID of the task to mark complete

        Returns:
            bool: True if task was marked complete, False if not found
        """
        return self.task_collection.mark_complete(task_id)

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id (int): ID of the task to mark incomplete

        Returns:
            bool: True if task was marked incomplete, False if not found
        """
        return self.task_collection.mark_incomplete(task_id)

    def get_completed_tasks(self) -> List[Task]:
        """
        Get all completed tasks.

        Returns:
            List[Task]: List of completed tasks
        """
        return self.task_collection.get_completed_tasks()

    def get_incomplete_tasks(self) -> List[Task]:
        """
        Get all incomplete tasks.

        Returns:
            List[Task]: List of incomplete tasks
        """
        return self.task_collection.get_incomplete_tasks()
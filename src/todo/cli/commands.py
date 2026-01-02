"""
CLI command handlers for the Todo CLI application.

This module contains functions that handle different CLI commands.
"""

import sys
from typing import Optional
from ..services.task_service import TaskService


class CommandHandler:
    """
    Handles CLI commands for the todo application.
    """

    def __init__(self):
        """
        Initialize the command handler with a task service.
        """
        self.task_service = TaskService()

    def add_task(self, title: str, description: str = "") -> None:
        """
        Add a new task.

        Args:
            title (str): Title of the task
            description (str): Description of the task
        """
        try:
            task = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)

    def list_tasks(self) -> None:
        """
        List all tasks.
        """
        tasks = self.task_service.list_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Title':<30} {'Description'}")
        print("-" * 70)

        for task in tasks:
            status = "X" if task.completed else "O"
            title = task.title[:27] + "..." if len(task.title) > 30 else task.title
            description = task.description[:35] + "..." if len(task.description) > 35 else task.description
            print(f"{task.id:<4} {status:<8} {title:<30} {description}")

    def complete_task(self, task_id: int) -> None:
        """
        Mark a task as complete.

        Args:
            task_id (int): ID of the task to mark complete
        """
        success = self.task_service.mark_complete(task_id)
        if success:
            print(f"Task {task_id} marked as complete.")
        else:
            print(f"Error: Task with ID {task_id} not found.", file=sys.stderr)
            sys.exit(1)

    def incomplete_task(self, task_id: int) -> None:
        """
        Mark a task as incomplete.

        Args:
            task_id (int): ID of the task to mark incomplete
        """
        success = self.task_service.mark_incomplete(task_id)
        if success:
            print(f"Task {task_id} marked as incomplete.")
        else:
            print(f"Error: Task with ID {task_id} not found.", file=sys.stderr)
            sys.exit(1)

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None) -> None:
        """
        Update a task's details.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)
        """
        # Use the current title/description if not provided
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.", file=sys.stderr)
            sys.exit(1)

        if title is None:
            title = task.title
        if description is None:
            description = task.description

        updated_task = self.task_service.update_task(task_id, title, description)
        if updated_task:
            print(f"Task {task_id} updated successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.", file=sys.stderr)
            sys.exit(1)

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete
        """
        success = self.task_service.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.", file=sys.stderr)
            sys.exit(1)
"""
Task service for the Todo CLI application.

This module provides the business logic for task operations.
"""

from datetime import datetime
from typing import List, Optional
from ..models.task import Task, TaskCollection
from .recurrence_service import RecurrenceService
from .reminder_service import ReminderService


class TaskService:
    """
    Service class that handles business logic for task operations.
    """

    def __init__(self):
        """
        Initialize the TaskService with a TaskCollection.
        """
        self.task_collection = TaskCollection()

    def add_task(self, title: str, description: str = "", priority: str = "medium",
                 tags: List[str] = None, due_date: datetime = None,
                 recurrence_pattern: str = None, recurrence_end_date: datetime = None,
                 reminder_datetime: datetime = None) -> Task:
        """
        Add a new task.

        Args:
            title (str): Title of the task
            description (str): Description of the task (optional)
            priority (str): Priority level of the task (default: "medium")
            tags (List[str]): List of tags for the task (default: [])
            due_date (datetime): Due date for the task (default: None)
            recurrence_pattern (str): Recurrence pattern ("daily", "weekly", "monthly", or None)
            recurrence_end_date (datetime): End date for recurrence (default: None)
            reminder_datetime (datetime): Time for reminder notification (default: None)

        Returns:
            Task: The newly created task

        Raises:
            ValueError: If title is invalid or recurrence pattern is invalid
        """
        return self.task_collection.add_task(
            title, description, priority, tags, due_date,
            recurrence_pattern, recurrence_end_date, reminder_datetime
        )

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
                   description: Optional[str] = None, priority: Optional[str] = None,
                   tags: Optional[List[str]] = None, due_date: datetime = ...,
                   recurrence_pattern: str = ..., recurrence_end_date: datetime = ...,
                   reminder_datetime: datetime = ...) -> Optional[Task]:
        """
        Update a task's details.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)
            priority (Optional[str]): New priority (if provided)
            tags (Optional[List[str]]): New tags (if provided)
            due_date (datetime): New due date (if provided, use ... to skip)
            recurrence_pattern (str): New recurrence pattern (if provided, use ... to skip)
            recurrence_end_date (datetime): New end date for recurrence (if provided, use ... to skip)
            reminder_datetime (datetime): New reminder time (if provided, use ... to skip)

        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        return self.task_collection.update_task(
            task_id, title, description, priority, tags, due_date,
            recurrence_pattern, recurrence_end_date, reminder_datetime
        )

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

    def sort_by_priority(self) -> List[Task]:
        """
        Sort tasks by priority (high, medium, low).

        Returns:
            List[Task]: List of tasks sorted by priority
        """
        def priority_value(priority):
            priority_order = {"high": 0, "medium": 1, "low": 2}
            return priority_order.get(priority, 3)  # Default to low if not found

        tasks = self.task_collection.list_tasks()
        return sorted(tasks, key=lambda task: (priority_value(task.priority), task.id))

    def filter_by_status(self, status: str) -> List[Task]:
        """
        Filter tasks by completion status.

        Args:
            status (str): Status to filter by ('completed', 'pending', 'all')

        Returns:
            List[Task]: List of tasks matching the status
        """
        if status.lower() == 'completed':
            return self.task_collection.get_completed_tasks()
        elif status.lower() == 'pending':
            return self.task_collection.get_incomplete_tasks()
        else:  # 'all' or any other value
            return self.task_collection.list_tasks()

    def filter_by_priority(self, priority: str) -> List[Task]:
        """
        Filter tasks by priority level.

        Args:
            priority (str): Priority to filter by ('high', 'medium', 'low')

        Returns:
            List[Task]: List of tasks with the specified priority
        """
        if priority.lower() not in ['high', 'medium', 'low']:
            return []  # Return empty list for invalid priority

        priority = priority.lower()
        tasks = self.task_collection.list_tasks()
        return [task for task in tasks if task.priority == priority]

    def filter_by_tags(self, tags: List[str]) -> List[Task]:
        """
        Filter tasks by tags.

        Args:
            tags (List[str]): List of tags to filter by (tasks must have at least one of these tags)

        Returns:
            List[Task]: List of tasks that have at least one of the specified tags
        """
        if not tags:
            return []

        tasks = self.task_collection.list_tasks()
        filtered_tasks = []

        for task in tasks:
            # Check if the task has any of the specified tags
            if any(tag in task.tags for tag in tags):
                filtered_tasks.append(task)

        return filtered_tasks

    def filter_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Task]:
        """
        Filter tasks by due date range.

        Args:
            start_date (datetime): Start of the date range (inclusive)
            end_date (datetime): End of the date range (inclusive)

        Returns:
            List[Task]: List of tasks with due dates in the specified range
        """
        tasks = self.task_collection.list_tasks()
        filtered_tasks = []

        for task in tasks:
            if task.due_date is not None:
                if start_date <= task.due_date <= end_date:
                    filtered_tasks.append(task)

        return filtered_tasks

    def sort_by_title(self) -> List[Task]:
        """
        Sort tasks by title alphabetically.

        Returns:
            List[Task]: List of tasks sorted by title
        """
        tasks = self.task_collection.list_tasks()
        return sorted(tasks, key=lambda task: task.title.lower())

    def sort_by_due_date(self) -> List[Task]:
        """
        Sort tasks by due date.

        Returns:
            List[Task]: List of tasks sorted by due date (None dates at the end)
        """
        tasks = self.task_collection.list_tasks()
        # Sort with None dates at the end
        return sorted(tasks, key=lambda task: (task.due_date is None, task.due_date))

    def search_tasks(self, search_term: str) -> List[Task]:
        """
        Search tasks by keyword in title or description.

        Args:
            search_term (str): Keyword to search for

        Returns:
            List[Task]: List of tasks containing the search term
        """
        if not search_term:
            return []

        from ..lib.utils import case_insensitive_substring_search
        tasks = self.task_collection.list_tasks()
        filtered_tasks = []

        for task in tasks:
            if (case_insensitive_substring_search(task.title, search_term) or
                case_insensitive_substring_search(task.description, search_term)):
                filtered_tasks.append(task)

        return filtered_tasks

    def get_recurring_tasks(self) -> List[Task]:
        """
        Get all recurring tasks.

        Returns:
            List[Task]: List of recurring tasks
        """
        tasks = self.task_collection.list_tasks()
        return RecurrenceService.get_recurring_tasks(tasks)

    def check_and_generate_recurring_tasks(self) -> List[Task]:
        """
        Check all tasks and generate new instances for completed recurring tasks.

        Returns:
            List[Task]: List of new task instances that were created
        """
        tasks = self.task_collection.list_tasks()
        new_instances = RecurrenceService.check_for_new_instances(tasks)

        # Add the new instances to the collection
        for instance in new_instances:
            # Since we don't know the next ID, we'll temporarily set it to 0
            # and let the collection assign a new ID
            temp_task = self.task_collection.add_task(
                instance.title,
                instance.description,
                instance.priority,
                instance.tags,
                instance.due_date,
                instance.recurrence_pattern,
                instance.recurrence_end_date,
                instance.reminder_datetime
            )

        return new_instances

    def get_pending_reminders(self) -> List[Task]:
        """
        Get tasks with pending reminders.

        Returns:
            List[Task]: List of tasks with pending reminders
        """
        tasks = self.task_collection.list_tasks()
        return ReminderService.check_pending_reminders(tasks)

    def get_upcoming_tasks(self, hours_ahead: int = 24) -> List[Task]:
        """
        Get tasks that are due within the specified number of hours.

        Args:
            hours_ahead (int): Number of hours ahead to check for due tasks (default: 24)

        Returns:
            List[Task]: List of tasks due within the specified time window
        """
        tasks = self.task_collection.list_tasks()
        return ReminderService.check_upcoming_due_tasks(tasks, hours_ahead)

    def get_overdue_tasks(self) -> List[Task]:
        """
        Get overdue tasks.

        Returns:
            List[Task]: List of overdue tasks
        """
        tasks = self.task_collection.list_tasks()
        return ReminderService.check_overdue_tasks(tasks)

    def get_all_notifications(self, hours_ahead: int = 24) -> dict:
        """
        Get all types of notifications for all tasks.

        Args:
            hours_ahead (int): Number of hours ahead to check for due tasks (default: 24)

        Returns:
            dict: Dictionary containing lists of pending reminders, upcoming tasks, and overdue tasks
        """
        tasks = self.task_collection.list_tasks()
        return ReminderService.get_all_notifications(tasks, hours_ahead)
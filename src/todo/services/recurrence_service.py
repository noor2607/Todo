"""
Recurrence service for the Todo CLI application.

This module defines the RecurrenceService class that handles
recurring task pattern calculations and generation.
"""

from datetime import datetime, timedelta
from typing import List, Optional
from ..models.task import Task


class RecurrenceService:
    """
    Service class for handling recurring task patterns and generation.
    """

    @staticmethod
    def calculate_next_occurrence(task: Task, last_occurrence: datetime = None) -> Optional[datetime]:
        """
        Calculate the next occurrence date for a recurring task.

        Args:
            task (Task): The recurring task
            last_occurrence (datetime): The last occurrence date (defaults to current time if None)

        Returns:
            Optional[datetime]: The next occurrence date, or None if no recurrence pattern
        """
        if not task.recurrence_pattern:
            return None

        # Use the task's due date as the base if no last occurrence is provided
        if last_occurrence is None:
            if task.due_date:
                last_occurrence = task.due_date
            else:
                last_occurrence = datetime.now()

        if task.recurrence_pattern == "daily":
            return last_occurrence + timedelta(days=1)
        elif task.recurrence_pattern == "weekly":
            return last_occurrence + timedelta(weeks=1)
        elif task.recurrence_pattern == "monthly":
            # Calculate the next month by adding 1 to the month
            year = last_occurrence.year
            month = last_occurrence.month + 1

            # Handle year overflow
            if month > 12:
                year += 1
                month = 1

            # Handle day overflow for months with fewer days
            day = last_occurrence.day
            max_day = RecurrenceService._get_days_in_month(year, month)
            if day > max_day:
                day = max_day  # Use the last day of the month if the original day doesn't exist

            return last_occurrence.replace(year=year, month=month, day=day)

        return None

    @staticmethod
    def _get_days_in_month(year: int, month: int) -> int:
        """
        Get the number of days in a specific month and year.

        Args:
            year (int): The year
            month (int): The month (1-12)

        Returns:
            int: Number of days in the month
        """
        # Days in each month
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        # Adjust for leap years
        if month == 2 and RecurrenceService._is_leap_year(year):
            return 29

        return days_in_month[month - 1]

    @staticmethod
    def _is_leap_year(year: int) -> bool:
        """
        Check if a year is a leap year.

        Args:
            year (int): The year to check

        Returns:
            bool: True if leap year, False otherwise
        """
        return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

    @staticmethod
    def generate_new_instance(recurring_task: Task, next_due_date: datetime) -> Task:
        """
        Generate a new task instance from a recurring task template.

        Args:
            recurring_task (Task): The recurring task template
            next_due_date (datetime): The due date for the new instance

        Returns:
            Task: A new task instance based on the recurring task template
        """
        # Create a new task with the same properties but a new ID and due date
        # We'll use a placeholder ID that will be assigned by the TaskCollection
        new_task = Task(
            task_id=recurring_task.id,  # Will be updated by collection
            title=recurring_task.title,
            description=recurring_task.description,
            completed=False,  # New instances start as incomplete
            priority=recurring_task.priority,
            tags=recurring_task.tags.copy(),  # Copy the tags
            due_date=next_due_date,
            recurrence_pattern=recurring_task.recurrence_pattern,
            recurrence_end_date=recurring_task.recurrence_end_date,
            original_task_id=recurring_task.id,  # Track the original task
            reminder_datetime=recurring_task.reminder_datetime
        )
        return new_task

    @staticmethod
    def should_generate_new_instance(task: Task) -> bool:
        """
        Determine if a new instance should be generated for a recurring task.

        Args:
            task (Task): The recurring task to check

        Returns:
            bool: True if a new instance should be generated, False otherwise
        """
        if not task.recurrence_pattern:
            return False

        # Check if the task is completed
        if not task.completed:
            return False

        # Check if the recurrence has ended
        if task.recurrence_end_date and datetime.now() > task.recurrence_end_date:
            return False

        return True

    @staticmethod
    def get_recurring_tasks(tasks: List[Task]) -> List[Task]:
        """
        Get all recurring tasks from a list of tasks.

        Args:
            tasks (List[Task]): List of tasks to filter

        Returns:
            List[Task]: List of recurring tasks
        """
        return [task for task in tasks if task.recurrence_pattern is not None]

    @staticmethod
    def check_for_new_instances(tasks: List[Task]) -> List[Task]:
        """
        Check all tasks to see if any recurring tasks need new instances generated.

        Args:
            tasks (List[Task]): List of all tasks to check

        Returns:
            List[Task]: List of new task instances that should be created
        """
        new_instances = []

        for task in tasks:
            if RecurrenceService.should_generate_new_instance(task):
                next_due_date = RecurrenceService.calculate_next_occurrence(task)

                # Check if recurrence end date has been reached
                if next_due_date and task.recurrence_end_date and next_due_date > task.recurrence_end_date:
                    continue  # Don't create instance beyond end date

                if next_due_date:
                    new_instance = RecurrenceService.generate_new_instance(task, next_due_date)
                    new_instances.append(new_instance)

        return new_instances
"""
Reminder service for the Todo CLI application.

This module defines the ReminderService class that handles
time-based reminders and notifications for tasks.
"""

from datetime import datetime, timedelta
from typing import List, Optional
from ..models.task import Task


class ReminderService:
    """
    Service class for handling time-based reminders and notifications.
    """

    @staticmethod
    def check_pending_reminders(tasks: List[Task]) -> List[Task]:
        """
        Check for tasks that have pending reminders.

        Args:
            tasks (List[Task]): List of tasks to check for reminders

        Returns:
            List[Task]: List of tasks with pending reminders
        """
        now = datetime.now()
        pending_reminders = []

        for task in tasks:
            # Check if task has a reminder and if it's time to show it
            if task.reminder_datetime and task.reminder_datetime <= now and not task.completed:
                pending_reminders.append(task)

        return pending_reminders

    @staticmethod
    def check_upcoming_due_tasks(tasks: List[Task], hours_ahead: int = 24) -> List[Task]:
        """
        Check for tasks that are due within the specified number of hours.

        Args:
            tasks (List[Task]): List of tasks to check
            hours_ahead (int): Number of hours ahead to check for due tasks (default: 24)

        Returns:
            List[Task]: List of tasks due within the specified time window
        """
        now = datetime.now()
        time_threshold = now + timedelta(hours=hours_ahead)
        upcoming_tasks = []

        for task in tasks:
            # Check if task has a due date and is not completed
            if task.due_date and not task.completed:
                if now <= task.due_date <= time_threshold:
                    upcoming_tasks.append(task)

        return upcoming_tasks

    @staticmethod
    def check_overdue_tasks(tasks: List[Task]) -> List[Task]:
        """
        Check for tasks that are overdue.

        Args:
            tasks (List[Task]): List of tasks to check

        Returns:
            List[Task]: List of overdue tasks
        """
        now = datetime.now()
        overdue_tasks = []

        for task in tasks:
            # Check if task has a due date and is not completed
            if task.due_date and not task.completed and task.due_date < now:
                overdue_tasks.append(task)

        return overdue_tasks

    @staticmethod
    def format_reminder_notification(task: Task) -> str:
        """
        Format a reminder notification message for a task.

        Args:
            task (Task): The task to format a notification for

        Returns:
            str: Formatted reminder notification message
        """
        if task.due_date:
            due_time = task.due_date.strftime("%Y-%m-%d %H:%M")
            return f"REMINDER: '{task.title}' is due {due_time}"
        else:
            return f"REMINDER: '{task.title}' is ready for review"

    @staticmethod
    def format_upcoming_notification(task: Task, hours_ahead: int = 24) -> str:
        """
        Format an upcoming due notification message for a task.

        Args:
            task (Task): The task to format a notification for
            hours_ahead (int): Number of hours ahead for the notification

        Returns:
            str: Formatted upcoming due notification message
        """
        if task.due_date:
            due_time = task.due_date.strftime("%Y-%m-%d %H:%M")
            return f"UPCOMING: '{task.title}' is due {due_time} (within {hours_ahead} hours)"
        else:
            return f"UPCOMING: '{task.title}' has no due date"

    @staticmethod
    def format_overdue_notification(task: Task) -> str:
        """
        Format an overdue notification message for a task.

        Args:
            task (Task): The task to format a notification for

        Returns:
            str: Formatted overdue notification message
        """
        if task.due_date:
            due_time = task.due_date.strftime("%Y-%m-%d %H:%M")
            return f"OVERDUE: '{task.title}' was due {due_time}"
        else:
            return f"OVERDUE: '{task.title}' has no due date (marked as overdue)"

    @staticmethod
    def get_all_notifications(tasks: List[Task], hours_ahead: int = 24) -> dict:
        """
        Get all types of notifications for the given tasks.

        Args:
            tasks (List[Task]): List of tasks to check
            hours_ahead (int): Number of hours ahead to check for due tasks

        Returns:
            dict: Dictionary containing lists of pending reminders, upcoming tasks, and overdue tasks
        """
        return {
            "pending_reminders": ReminderService.check_pending_reminders(tasks),
            "upcoming_tasks": ReminderService.check_upcoming_due_tasks(tasks, hours_ahead),
            "overdue_tasks": ReminderService.check_overdue_tasks(tasks)
        }
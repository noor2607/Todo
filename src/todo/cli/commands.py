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

    def add_task(self, title: str, description: str = "", priority: str = "medium",
                 tags: list = None, due_date=None, recurrence_pattern: str = None,
                 recurrence_end_date=None, reminder_datetime=None) -> None:
        """
        Add a new task.

        Args:
            title (str): Title of the task
            description (str): Description of the task
            priority (str): Priority level of the task (default: "medium")
            tags (list): List of tags for the task (default: [])
            due_date: Due date for the task (default: None)
            recurrence_pattern (str): Recurrence pattern ("daily", "weekly", "monthly", or None)
            recurrence_end_date: End date for recurrence (default: None)
            reminder_datetime: Time for reminder notification (default: None)
        """
        try:
            task = self.task_service.add_task(
                title, description, priority, tags, due_date,
                recurrence_pattern, recurrence_end_date, reminder_datetime
            )
            print(f"Task added successfully with ID: {task.id}")
            # Show recurrence info if applicable
            if recurrence_pattern:
                print(f"  - Recurring: {recurrence_pattern}")
                if recurrence_end_date:
                    print(f"  - Ends: {recurrence_end_date.strftime('%Y-%m-%d')}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)

    def list_tasks(self) -> None:
        """
        List all tasks.
        """
        # Check for and generate any new recurring task instances
        self.task_service.check_and_generate_recurring_tasks()

        tasks = self.task_service.list_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<20} {'Due Date':<12} {'Recurrence':<12} {'Title':<25} {'Description'}")
        print("-" * 110)

        for task in tasks:
            status = "X" if task.completed else "O"
            priority = task.priority.upper()[:9]  # Limit to 9 chars + space
            tags = ", ".join(task.tags[:3]) if task.tags else "None"  # Show up to 3 tags
            if len(task.tags) > 3:
                tags += "..."
            due_date = task.due_date.strftime("%Y-%m-%d") if task.due_date else ""
            recurrence = task.recurrence_pattern if task.recurrence_pattern else ""

            # Highlight due dates that are upcoming or overdue
            if task.due_date:
                from datetime import datetime
                now = datetime.now()
                if task.due_date < now and not task.completed:
                    due_date = f"[OVERDUE] {due_date}"
                elif task.due_date <= now.replace(day=now.day+1) and not task.completed:
                    due_date = f"[DUE SOON] {due_date}"

            title = task.title[:22] + "..." if len(task.title) > 25 else task.title
            description = task.description[:30] + "..." if len(task.description) > 30 else task.description
            print(f"{task.id:<4} {status:<8} {priority:<10} {tags:<20} {due_date:<12} {recurrence:<12} {title:<25} {description}")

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
                   description: Optional[str] = None, priority: Optional[str] = None,
                   tags: Optional[list] = None, due_date=...,
                   recurrence_pattern=..., recurrence_end_date=...,
                   reminder_datetime=...) -> None:
        """
        Update a task's details.

        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)
            priority (Optional[str]): New priority (if provided)
            tags (Optional[list]): New tags (if provided)
            due_date: New due date (if provided, use ... to skip)
            recurrence_pattern: New recurrence pattern (if provided, use ... to skip)
            recurrence_end_date: New end date for recurrence (if provided, use ... to skip)
            reminder_datetime: New reminder time (if provided, use ... to skip)
        """
        # Use the current values if not provided
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.", file=sys.stderr)
            sys.exit(1)

        if title is None:
            title = task.title
        if description is None:
            description = task.description
        if priority is None:
            priority = task.priority
        if tags is None:
            tags = task.tags
        if due_date is ...:  # If due_date wasn't explicitly provided, use current
            due_date = task.due_date
        if recurrence_pattern is ...:  # If recurrence_pattern wasn't explicitly provided, use current
            recurrence_pattern = task.recurrence_pattern
        if recurrence_end_date is ...:  # If recurrence_end_date wasn't explicitly provided, use current
            recurrence_end_date = task.recurrence_end_date
        if reminder_datetime is ...:  # If reminder_datetime wasn't explicitly provided, use current
            reminder_datetime = task.reminder_datetime

        updated_task = self.task_service.update_task(
            task_id, title, description, priority, tags, due_date,
            recurrence_pattern, recurrence_end_date, reminder_datetime
        )
        if updated_task:
            print(f"Task {task_id} updated successfully.")
            # Show recurrence info if applicable
            if updated_task.recurrence_pattern:
                print(f"  - Recurring: {updated_task.recurrence_pattern}")
                if updated_task.recurrence_end_date:
                    print(f"  - Ends: {updated_task.recurrence_end_date.strftime('%Y-%m-%d')}")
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

    def sort_tasks(self, sort_by: str) -> None:
        """
        Sort and display tasks based on the specified criteria.

        Args:
            sort_by (str): Criteria to sort by ('priority', 'title', 'due_date', 'id')
        """
        if sort_by.lower() == 'priority':
            tasks = self.task_service.sort_by_priority()
        elif sort_by.lower() == 'title':
            tasks = self.task_service.sort_by_title()
        elif sort_by.lower() == 'due_date':
            tasks = self.task_service.sort_by_due_date()
        else:  # sort by id (default)
            tasks = sorted(self.task_service.list_tasks(), key=lambda t: t.id)

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<20} {'Due Date':<12} {'Recurrence':<12} {'Title':<25} {'Description'}")
        print("-" * 110)

        for task in tasks:
            status = "X" if task.completed else "O"
            priority = task.priority.upper()[:9]  # Limit to 9 chars + space
            tags = ", ".join(task.tags[:3]) if task.tags else "None"  # Show up to 3 tags
            if len(task.tags) > 3:
                tags += "..."
            due_date = task.due_date.strftime("%Y-%m-%d") if task.due_date else ""
            recurrence = task.recurrence_pattern if task.recurrence_pattern else ""

            # Highlight due dates that are upcoming or overdue
            if task.due_date:
                from datetime import datetime
                now = datetime.now()
                if task.due_date < now and not task.completed:
                    due_date = f"[OVERDUE] {due_date}"
                elif task.due_date <= now.replace(day=now.day+1) and not task.completed:
                    due_date = f"[DUE SOON] {due_date}"

            title = task.title[:22] + "..." if len(task.title) > 25 else task.title
            description = task.description[:30] + "..." if len(task.description) > 30 else task.description
            print(f"{task.id:<4} {status:<8} {priority:<10} {tags:<20} {due_date:<12} {recurrence:<12} {title:<25} {description}")

    def filter_tasks(self, status: str = None, priority: str = None, tags: list = None) -> None:
        """
        Filter and display tasks based on specified criteria.

        Args:
            status (str): Filter by status ('completed', 'pending')
            priority (str): Filter by priority ('high', 'medium', 'low')
            tags (list): Filter by tags (list of tag strings)
        """
        # Start with all tasks
        tasks = self.task_service.list_tasks()

        # Apply filters
        if status:
            tasks = self.task_service.filter_by_status(status)
        if priority:
            tasks = self.task_service.filter_by_priority(priority)
        if tags:
            tasks = self.task_service.filter_by_tags(tags)

        if not tasks:
            print("No tasks match the filter criteria.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<20} {'Due Date':<12} {'Recurrence':<12} {'Title':<25} {'Description'}")
        print("-" * 110)

        for task in tasks:
            status = "X" if task.completed else "O"
            priority = task.priority.upper()[:9]  # Limit to 9 chars + space
            tags = ", ".join(task.tags[:3]) if task.tags else "None"  # Show up to 3 tags
            if len(task.tags) > 3:
                tags += "..."
            due_date = task.due_date.strftime("%Y-%m-%d") if task.due_date else ""
            recurrence = task.recurrence_pattern if task.recurrence_pattern else ""

            # Highlight due dates that are upcoming or overdue
            if task.due_date:
                from datetime import datetime
                now = datetime.now()
                if task.due_date < now and not task.completed:
                    due_date = f"[OVERDUE] {due_date}"
                elif task.due_date <= now.replace(day=now.day+1) and not task.completed:
                    due_date = f"[DUE SOON] {due_date}"

            title = task.title[:22] + "..." if len(task.title) > 25 else task.title
            description = task.description[:30] + "..." if len(task.description) > 30 else task.description
            print(f"{task.id:<4} {status:<8} {priority:<10} {tags:<20} {due_date:<12} {recurrence:<12} {title:<25} {description}")

    def search_tasks(self, search_term: str) -> None:
        """
        Search and display tasks by keyword.

        Args:
            search_term (str): Keyword to search for in titles and descriptions
        """
        tasks = self.task_service.search_tasks(search_term)

        if not tasks:
            print(f"No tasks found matching '{search_term}'.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<20} {'Due Date':<12} {'Recurrence':<12} {'Title':<25} {'Description'}")
        print("-" * 110)

        for task in tasks:
            status = "X" if task.completed else "O"
            priority = task.priority.upper()[:9]  # Limit to 9 chars + space
            tags = ", ".join(task.tags[:3]) if task.tags else "None"  # Show up to 3 tags
            if len(task.tags) > 3:
                tags += "..."
            due_date = task.due_date.strftime("%Y-%m-%d") if task.due_date else ""
            recurrence = task.recurrence_pattern if task.recurrence_pattern else ""

            # Highlight due dates that are upcoming or overdue
            if task.due_date:
                from datetime import datetime
                now = datetime.now()
                if task.due_date < now and not task.completed:
                    due_date = f"[OVERDUE] {due_date}"
                elif task.due_date <= now.replace(day=now.day+1) and not task.completed:
                    due_date = f"[DUE SOON] {due_date}"

            title = task.title[:22] + "..." if len(task.title) > 25 else task.title
            description = task.description[:30] + "..." if len(task.description) > 30 else task.description
            print(f"{task.id:<4} {status:<8} {priority:<10} {tags:<20} {due_date:<12} {recurrence:<12} {title:<25} {description}")

    def list_recurring_tasks(self) -> None:
        """
        List all recurring tasks.
        """
        tasks = self.task_service.get_recurring_tasks()

        if not tasks:
            print("No recurring tasks found.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Priority':<10} {'Tags':<20} {'Due Date':<12} {'Recurrence':<12} {'End Date':<12} {'Title':<25}")
        print("-" * 120)

        for task in tasks:
            status = "X" if task.completed else "O"
            priority = task.priority.upper()[:9]  # Limit to 9 chars + space
            tags = ", ".join(task.tags[:3]) if task.tags else "None"  # Show up to 3 tags
            if len(task.tags) > 3:
                tags += "..."
            due_date = task.due_date.strftime("%Y-%m-%d") if task.due_date else ""
            recurrence = task.recurrence_pattern if task.recurrence_pattern else ""
            end_date = task.recurrence_end_date.strftime("%Y-%m-%d") if task.recurrence_end_date else ""
            title = task.title[:22] + "..." if len(task.title) > 25 else task.title
            print(f"{task.id:<4} {status:<8} {priority:<10} {tags:<20} {due_date:<12} {recurrence:<12} {end_date:<12} {title:<25}")

    def check_notifications(self) -> None:
        """
        Check and display all pending notifications (reminders, upcoming, overdue).
        """
        notifications = self.task_service.get_all_notifications()

        # Display overdue tasks
        if notifications["overdue_tasks"]:
            print("🚨 OVERDUE TASKS:")
            for task in notifications["overdue_tasks"]:
                due_date = task.due_date.strftime("%Y-%m-%d") if task.due_date else "No date"
                print(f"  - [{task.id}] {task.title} (due: {due_date})")
            print()

        # Display upcoming tasks
        if notifications["upcoming_tasks"]:
            print("🔔 UPCOMING TASKS:")
            for task in notifications["upcoming_tasks"]:
                due_date = task.due_date.strftime("%Y-%m-%d %H:%M") if task.due_date else "No date"
                print(f"  - [{task.id}] {task.title} (due: {due_date})")
            print()

        # Display pending reminders
        if notifications["pending_reminders"]:
            print("⏰ PENDING REMINDERS:")
            for task in notifications["pending_reminders"]:
                due_date = task.due_date.strftime("%Y-%m-%d %H:%M") if task.due_date else "No date"
                print(f"  - [{task.id}] {task.title} (due: {due_date})")
            print()

        # If no notifications
        if not any(notifications.values()):
            print("✅ No pending notifications.")
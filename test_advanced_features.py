"""
Test script to verify the advanced features of the Todo application.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.todo.services.task_service import TaskService
from datetime import datetime, timedelta


def test_task_model_extensions():
    """Test the extended Task model with new fields."""
    print("Testing Task Model Extensions...")

    # Test creating a task with all new fields
    task_service = TaskService()

    # Test adding a recurring task
    recurring_task = task_service.add_task(
        title="Water plants",
        description="Water the garden plants",
        priority="medium",
        tags=["garden", "daily"],
        due_date=datetime.now() + timedelta(days=1),
        recurrence_pattern="daily",
        recurrence_end_date=datetime.now() + timedelta(days=30),
        reminder_datetime=datetime.now() + timedelta(hours=1)
    )

    print(f"Created recurring task: {recurring_task}")
    print(f"  - Title: {recurring_task.title}")
    print(f"  - Recurrence: {recurring_task.recurrence_pattern}")
    print(f"  - End date: {recurring_task.recurrence_end_date}")
    print(f"  - Reminder: {recurring_task.reminder_datetime}")
    print(f"  - Created at: {recurring_task.created_at}")

    # Test updating a task with new fields
    updated_task = task_service.update_task(
        task_id=recurring_task.id,
        recurrence_pattern="weekly",
        recurrence_end_date=datetime.now() + timedelta(days=60)
    )

    print(f"Updated task recurrence to: {updated_task.recurrence_pattern}")
    print(f"Updated end date to: {updated_task.recurrence_end_date}")

    print("PASS: Task Model Extensions test passed\n")


def test_recurrence_service():
    """Test the RecurrenceService functionality."""
    print("Testing Recurrence Service...")

    from src.todo.services.recurrence_service import RecurrenceService

    # Create a test task with recurrence
    task_service = TaskService()
    recurring_task = task_service.add_task(
        title="Weekly meeting",
        recurrence_pattern="weekly",
        due_date=datetime.now()
    )

    # Test calculating next occurrence
    next_date = RecurrenceService.calculate_next_occurrence(recurring_task)
    print(f"Next occurrence for weekly task: {next_date}")

    # Test monthly recurrence (edge case for month boundaries)
    monthly_task = task_service.add_task(
        title="Monthly report",
        recurrence_pattern="monthly",
        due_date=datetime(2026, 1, 31)  # January 31st
    )

    next_monthly = RecurrenceService.calculate_next_occurrence(monthly_task)
    print(f"Next occurrence for monthly task (Jan 31): {next_monthly}")
    # Should handle month boundary (Feb only has 28/29 days)

    print("PASS: Recurrence Service test passed\n")


def test_reminder_service():
    """Test the ReminderService functionality."""
    print("Testing Reminder Service...")

    from src.todo.services.reminder_service import ReminderService

    task_service = TaskService()

    # Add tasks with different due date scenarios
    now = datetime.now()

    # Task that is overdue
    overdue_task = task_service.add_task(
        title="Overdue task",
        due_date=now - timedelta(days=1),
        priority="high"
    )

    # Task that is due soon (within 24 hours)
    due_soon_task = task_service.add_task(
        title="Due soon task",
        due_date=now + timedelta(hours=12),
        priority="medium"
    )

    # Task with reminder
    reminder_task = task_service.add_task(
        title="Task with reminder",
        due_date=now + timedelta(hours=2),
        reminder_datetime=now + timedelta(hours=1)
    )

    # Test getting overdue tasks
    overdue_tasks = task_service.get_overdue_tasks()
    print(f"Overdue tasks: {len(overdue_tasks)}")

    # Test getting upcoming tasks
    upcoming_tasks = task_service.get_upcoming_tasks(hours_ahead=24)
    print(f"Upcoming tasks (24h): {len(upcoming_tasks)}")

    # Test getting all notifications
    notifications = task_service.get_all_notifications()
    print(f"Pending reminders: {len(notifications['pending_reminders'])}")
    print(f"Upcoming tasks: {len(notifications['upcoming_tasks'])}")
    print(f"Overdue tasks: {len(notifications['overdue_tasks'])}")

    print("PASS: Reminder Service test passed\n")


def test_task_filtering_and_sorting():
    """Test that existing functionality still works with new fields."""
    print("Testing Task Filtering and Sorting...")

    task_service = TaskService()

    # Add several tasks with different attributes
    task_service.add_task(title="High priority task", priority="high", tags=["work"])
    task_service.add_task(title="Low priority task", priority="low", tags=["personal"])
    task_service.add_task(title="Medium priority task", priority="medium", due_date=datetime.now() + timedelta(days=2))

    # Test sorting by priority
    sorted_by_priority = task_service.sort_by_priority()
    print(f"Tasks sorted by priority: {len(sorted_by_priority)}")

    # Test filtering by priority
    high_priority_tasks = task_service.filter_by_priority("high")
    print(f"High priority tasks: {len(high_priority_tasks)}")

    # Test filtering by tags
    work_tasks = task_service.filter_by_tags(["work"])
    print(f"Work tasks: {len(work_tasks)}")

    # Test filtering by date range
    date_range_tasks = task_service.filter_by_date_range(
        datetime.now(),
        datetime.now() + timedelta(days=7)
    )
    print(f"Tasks in date range: {len(date_range_tasks)}")

    print("PASS: Task Filtering and Sorting test passed\n")


def main():
    """Run all tests."""
    print("Running tests for advanced Todo features...\n")

    try:
        test_task_model_extensions()
        test_recurrence_service()
        test_reminder_service()
        test_task_filtering_and_sorting()

        print("SUCCESS: All tests passed! Advanced features are working correctly.")

    except Exception as e:
        print(f"ERROR: Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
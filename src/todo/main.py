"""
Main entry point for the Todo CLI application with interactive menu.
"""

import sys
import os

# Add the src directory to the Python path to handle imports correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.todo.cli.commands import CommandHandler


def display_welcome():
    """Display the welcome screen."""
    print("\n" + "="*50)
    print("Welcome — Todo Console Memory App")
    print("="*50)


def display_main_menu():
    """Display the main menu options."""
    print("\nMain Menu:")
    print("1. Help")
    print("2. Exit")


def display_help_menu():
    """Display the help menu with all available actions."""
    print("\nAvailable Actions:")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Mark Incomplete")
    print("7. Sort Tasks")
    print("8. Filter Tasks")
    print("9. Search Tasks")
    print("10. List Recurring Tasks")
    print("11. Check Notifications")
    print("12. Back to Main Menu")


def get_user_input(prompt):
    """Get user input with proper error handling."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\nOperation cancelled by user.")
        sys.exit(0)


def handle_add_task(handler):
    """Handle adding a new task."""
    print("\n--- Add Task ---")
    title = get_user_input("Enter task title: ")
    if not title:
        print("Title cannot be empty.")
        return

    description = get_user_input("Enter task description (optional, press Enter to skip): ")

    # Get priority
    priority = get_user_input("Enter task priority (high/medium/low, default: medium): ").strip().lower()
    if not priority:
        priority = "medium"
    elif priority not in ["high", "medium", "low"]:
        print(f"Invalid priority '{priority}', using 'medium' as default.")
        priority = "medium"

    # Get tags
    tags_input = get_user_input("Enter tags separated by commas (optional, press Enter to skip): ")
    tags = []
    if tags_input.strip():
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        # Validate tags count
        if len(tags) > 10:
            print("Too many tags, using only first 10.")
            tags = tags[:10]

    # Get due date
    due_date_input = get_user_input("Enter due date (YYYY-MM-DD, MM/DD/YYYY, DD/MM/YYYY, or press Enter to skip): ")
    from datetime import datetime
    due_date = None
    if due_date_input.strip():
        from src.todo.lib.utils import parse_date
        due_date = parse_date(due_date_input)
        if due_date is None:
            print(f"Invalid date format '{due_date_input}', no due date will be set.")

    # Ask if user wants to set up recurrence
    setup_recurrence = get_user_input("Set up recurrence? (y/n, default: n): ").strip().lower()
    recurrence_pattern = None
    recurrence_end_date = None
    if setup_recurrence == 'y':
        print("Recurrence options:")
        print("  1. Daily")
        print("  2. Weekly")
        print("  3. Monthly")
        recurrence_choice = get_user_input("Select recurrence pattern (1-3, or press Enter for none): ")
        if recurrence_choice == "1":
            recurrence_pattern = "daily"
        elif recurrence_choice == "2":
            recurrence_pattern = "weekly"
        elif recurrence_choice == "3":
            recurrence_pattern = "monthly"
        else:
            recurrence_pattern = None

        if recurrence_pattern:
            end_date_input = get_user_input("Enter end date for recurrence (YYYY-MM-DD, or press Enter for no end date): ")
            if end_date_input.strip():
                from src.todo.lib.utils import parse_date
                recurrence_end_date = parse_date(end_date_input)
                if recurrence_end_date is None:
                    print(f"Invalid date format '{end_date_input}', no end date will be set.")

    # Ask if user wants to set up a reminder
    setup_reminder = get_user_input("Set up a reminder? (y/n, default: n): ").strip().lower()
    reminder_datetime = None
    if setup_reminder == 'y':
        reminder_input = get_user_input("Enter reminder date/time (YYYY-MM-DD HH:MM, or press Enter to skip): ")
        if reminder_input.strip():
            from src.todo.lib.utils import parse_date
            # Try to parse the reminder datetime
            reminder_datetime = parse_date(reminder_input)
            if reminder_datetime is None:
                print(f"Invalid date/time format '{reminder_input}', no reminder will be set.")

    handler.add_task(title, description, priority, tags, due_date,
                     recurrence_pattern, recurrence_end_date, reminder_datetime)


def handle_list_tasks(handler):
    """Handle listing all tasks."""
    print("\n--- List Tasks ---")
    handler.list_tasks()


def handle_update_task(handler):
    """Handle updating a task."""
    print("\n--- Update Task ---")
    try:
        task_id = int(get_user_input("Enter task ID to update: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return

    # Get current task to show existing values
    current_task = handler.task_service.get_task(task_id)
    if not current_task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current title: {current_task.title}")
    new_title = get_user_input(f"Enter new title (or press Enter to keep '{current_task.title}'): ")
    if new_title == "":
        new_title = current_task.title

    print(f"Current description: {current_task.description}")
    new_description = get_user_input(f"Enter new description (or press Enter to keep '{current_task.description}'): ")
    if new_description == "":
        new_description = current_task.description

    print(f"Current priority: {current_task.priority}")
    new_priority = get_user_input(f"Enter new priority (high/medium/low, or press Enter to keep '{current_task.priority}'): ")
    if new_priority == "":
        new_priority = current_task.priority
    elif new_priority.lower() not in ["high", "medium", "low"]:
        print(f"Invalid priority '{new_priority}', keeping current value '{current_task.priority}'.")
        new_priority = current_task.priority
    else:
        new_priority = new_priority.lower()

    print(f"Current tags: {', '.join(current_task.tags) if current_task.tags else 'None'}")
    new_tags_input = get_user_input(f"Enter new tags separated by commas (or press Enter to keep current): ")
    if new_tags_input == "":
        new_tags = current_task.tags
    else:
        new_tags = [tag.strip() for tag in new_tags_input.split(",") if tag.strip()]
        # Validate tags count
        if len(new_tags) > 10:
            print("Too many tags, using only first 10.")
            new_tags = new_tags[:10]

    print(f"Current due date: {current_task.due_date.strftime('%Y-%m-%d') if current_task.due_date else 'None'}")
    new_due_date_input = get_user_input(f"Enter new due date (YYYY-MM-DD, MM/DD/YYYY, DD/MM/YYYY, or press Enter to keep current): ")
    if new_due_date_input == "":
        new_due_date = current_task.due_date
    else:
        from src.todo.lib.utils import parse_date
        new_due_date = parse_date(new_due_date_input)
        if new_due_date is None:
            print(f"Invalid date format '{new_due_date_input}', keeping current value.")
            new_due_date = current_task.due_date

    # Update recurrence pattern if it exists
    print(f"Current recurrence: {current_task.recurrence_pattern or 'None'}")
    new_recurrence = get_user_input(f"Enter new recurrence (daily/weekly/monthly, or press Enter to keep current): ")
    if new_recurrence == "":
        new_recurrence_pattern = current_task.recurrence_pattern
    elif new_recurrence.lower() in ["daily", "weekly", "monthly"]:
        new_recurrence_pattern = new_recurrence.lower()
    else:
        print(f"Invalid recurrence '{new_recurrence}', keeping current value.")
        new_recurrence_pattern = current_task.recurrence_pattern

    # Update recurrence end date if it exists
    print(f"Current recurrence end date: {current_task.recurrence_end_date.strftime('%Y-%m-%d') if current_task.recurrence_end_date else 'None'}")
    new_recurrence_end_date_input = get_user_input(f"Enter new recurrence end date (YYYY-MM-DD, or press Enter to keep current): ")
    if new_recurrence_end_date_input == "":
        new_recurrence_end_date = current_task.recurrence_end_date
    elif new_recurrence_end_date_input.strip():
        from src.todo.lib.utils import parse_date
        new_recurrence_end_date = parse_date(new_recurrence_end_date_input)
        if new_recurrence_end_date is None:
            print(f"Invalid date format '{new_recurrence_end_date_input}', keeping current value.")
            new_recurrence_end_date = current_task.recurrence_end_date
    else:
        new_recurrence_end_date = None

    # Update reminder if it exists
    print(f"Current reminder: {current_task.reminder_datetime.strftime('%Y-%m-%d %H:%M') if current_task.reminder_datetime else 'None'}")
    new_reminder_input = get_user_input(f"Enter new reminder date/time (YYYY-MM-DD HH:MM, or press Enter to keep current): ")
    if new_reminder_input == "":
        new_reminder_datetime = current_task.reminder_datetime
    elif new_reminder_input.strip():
        from src.todo.lib.utils import parse_date
        new_reminder_datetime = parse_date(new_reminder_input)
        if new_reminder_datetime is None:
            print(f"Invalid date/time format '{new_reminder_input}', keeping current value.")
            new_reminder_datetime = current_task.reminder_datetime
    else:
        new_reminder_datetime = None

    handler.update_task(task_id, new_title, new_description, new_priority, new_tags, new_due_date,
                        new_recurrence_pattern, new_recurrence_end_date, new_reminder_datetime)


def handle_delete_task(handler):
    """Handle deleting a task."""
    print("\n--- Delete Task ---")
    try:
        task_id = int(get_user_input("Enter task ID to delete: "))
        handler.delete_task(task_id)
    except ValueError:
        print("Invalid task ID. Please enter a number.")


def handle_mark_complete(handler):
    """Handle marking a task as complete."""
    print("\n--- Mark Complete ---")
    try:
        task_id = int(get_user_input("Enter task ID to mark complete: "))
        handler.complete_task(task_id)
    except ValueError:
        print("Invalid task ID. Please enter a number.")


def handle_mark_incomplete(handler):
    """Handle marking a task as incomplete."""
    print("\n--- Mark Incomplete ---")
    try:
        task_id = int(get_user_input("Enter task ID to mark incomplete: "))
        handler.incomplete_task(task_id)
    except ValueError:
        print("Invalid task ID. Please enter a number.")

def handle_sort_tasks(handler):
    """Handle sorting tasks."""
    print("\n--- Sort Tasks ---")
    print("Sort options:")
    print("1. By Priority (High to Low)")
    print("2. By Title (Alphabetically)")
    print("3. By Due Date")
    print("4. By ID")

    choice = get_user_input("Select sorting option (1-4): ")

    if choice == "1":
        handler.sort_tasks("priority")
    elif choice == "2":
        handler.sort_tasks("title")
    elif choice == "3":
        handler.sort_tasks("due_date")
    elif choice == "4":
        handler.sort_tasks("id")
    else:
        print("Invalid choice. Please select 1-4.")

def handle_filter_tasks(handler):
    """Handle filtering tasks."""
    print("\n--- Filter Tasks ---")
    print("Filter options:")
    print("1. By Status (Completed/Pending)")
    print("2. By Priority (High/Medium/Low)")
    print("3. By Tags")
    print("4. By Status and Priority")
    print("5. By Status and Tags")
    print("6. By Priority and Tags")

    choice = get_user_input("Select filtering option (1-6): ")

    if choice == "1":
        status = get_user_input("Enter status (completed/pending): ").lower()
        if status in ["completed", "pending"]:
            handler.filter_tasks(status=status)
        else:
            print("Invalid status. Please enter 'completed' or 'pending'.")
    elif choice == "2":
        priority = get_user_input("Enter priority (high/medium/low): ").lower()
        if priority in ["high", "medium", "low"]:
            handler.filter_tasks(priority=priority)
        else:
            print("Invalid priority. Please enter 'high', 'medium', or 'low'.")
    elif choice == "3":
        tags_input = get_user_input("Enter tags separated by commas: ")
        if tags_input.strip():
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
            handler.filter_tasks(tags=tags)
        else:
            print("No tags provided.")
    elif choice == "4":
        status = get_user_input("Enter status (completed/pending): ").lower()
        priority = get_user_input("Enter priority (high/medium/low): ").lower()
        if status in ["completed", "pending"] and priority in ["high", "medium", "low"]:
            handler.filter_tasks(status=status, priority=priority)
        else:
            print("Invalid status or priority.")
    elif choice == "5":
        status = get_user_input("Enter status (completed/pending): ").lower()
        tags_input = get_user_input("Enter tags separated by commas: ")
        if status in ["completed", "pending"] and tags_input.strip():
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
            handler.filter_tasks(status=status, tags=tags)
        else:
            print("Invalid status or no tags provided.")
    elif choice == "6":
        priority = get_user_input("Enter priority (high/medium/low): ").lower()
        tags_input = get_user_input("Enter tags separated by commas: ")
        if priority in ["high", "medium", "low"] and tags_input.strip():
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
            handler.filter_tasks(priority=priority, tags=tags)
        else:
            print("Invalid priority or no tags provided.")
    else:
        print("Invalid choice. Please select 1-6.")

def handle_search_tasks(handler):
    """Handle searching tasks."""
    print("\n--- Search Tasks ---")
    search_term = get_user_input("Enter search term: ")
    if search_term.strip():
        handler.search_tasks(search_term)
    else:
        print("No search term provided.")

def handle_list_recurring_tasks(handler):
    """Handle listing recurring tasks."""
    print("\n--- List Recurring Tasks ---")
    handler.list_recurring_tasks()

def handle_check_notifications(handler):
    """Handle checking notifications."""
    print("\n--- Check Notifications ---")
    handler.check_notifications()


def main() -> None:
    """
    Main function for the Todo CLI application with interactive menu.
    """
    command_handler = CommandHandler()

    while True:
        display_welcome()
        display_main_menu()

        choice = get_user_input("\nSelect an option (1-2): ")

        if choice == "1":  # Help
            while True:
                # Check for and display notifications at the start of help menu
                command_handler.check_notifications()

                display_help_menu()
                action_choice = get_user_input("\nSelect an action (1-12): ")

                if action_choice == "1":
                    handle_add_task(command_handler)
                elif action_choice == "2":
                    handle_list_tasks(command_handler)
                elif action_choice == "3":
                    handle_update_task(command_handler)
                elif action_choice == "4":
                    handle_delete_task(command_handler)
                elif action_choice == "5":
                    handle_mark_complete(command_handler)
                elif action_choice == "6":
                    handle_mark_incomplete(command_handler)
                elif action_choice == "7":
                    handle_sort_tasks(command_handler)
                elif action_choice == "8":
                    handle_filter_tasks(command_handler)
                elif action_choice == "9":
                    handle_search_tasks(command_handler)
                elif action_choice == "10":
                    handle_list_recurring_tasks(command_handler)
                elif action_choice == "11":
                    handle_check_notifications(command_handler)
                elif action_choice == "12":  # Back to main menu
                    break
                else:
                    print("Invalid choice. Please select 1-12.")

                # Pause to let user see the result
                if action_choice in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"]:
                    input("\nPress Enter to continue...")

        elif choice == "2":  # Exit
            print("Thank you for using Todo Console Memory App. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
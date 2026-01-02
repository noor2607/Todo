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
    print("7. Back to Main Menu")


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
    handler.add_task(title, description)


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

    handler.update_task(task_id, new_title, new_description)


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
                display_help_menu()
                action_choice = get_user_input("\nSelect an action (1-7): ")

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
                elif action_choice == "7":  # Back to main menu
                    break
                else:
                    print("Invalid choice. Please select 1-7.")

                # Pause to let user see the result
                if action_choice in ["1", "2", "3", "4", "5", "6"]:
                    input("\nPress Enter to continue...")

        elif choice == "2":  # Exit
            print("Thank you for using Todo Console Memory App. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
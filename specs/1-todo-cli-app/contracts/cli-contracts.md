# API Contracts: Todo CLI Application

**Feature**: Todo CLI Application (1-todo-cli-app)
**Date**: 2025-12-31

## CLI Command Contracts

### Add Task Command
- **Command**: `todo add <title> <description>`
- **Input**:
  - title (string, required): Task title (1-255 chars)
  - description (string, optional): Task description (0-1000 chars)
- **Output**: Success message with assigned task ID
- **Errors**: Validation error if title is empty

### List Tasks Command
- **Command**: `todo list`
- **Input**: None
- **Output**: Formatted list of all tasks with ID, title, description, and status
- **Errors**: None (shows "No tasks found" if empty)

### Complete Task Command
- **Command**: `todo complete <id>`
- **Input**:
  - id (integer, required): Task ID to mark as complete
- **Output**: Success confirmation message
- **Errors**: Task not found error if ID doesn't exist

### Incomplete Task Command
- **Command**: `todo incomplete <id>`
- **Input**:
  - id (integer, required): Task ID to mark as incomplete
- **Output**: Success confirmation message
- **Errors**: Task not found error if ID doesn't exist

### Update Task Command
- **Command**: `todo update <id> <new_title> <new_description>`
- **Input**:
  - id (integer, required): Task ID to update
  - new_title (string, required): New task title (1-255 chars)
  - new_description (string, optional): New task description (0-1000 chars)
- **Output**: Success confirmation message
- **Errors**: Task not found error if ID doesn't exist

### Delete Task Command
- **Command**: `todo delete <id>`
- **Input**:
  - id (integer, required): Task ID to delete
- **Output**: Success confirmation message
- **Errors**: Task not found error if ID doesn't exist
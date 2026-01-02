# Data Model: Todo CLI Application

**Feature**: Todo CLI Application (1-todo-cli-app)
**Date**: 2025-12-31

## Entity: Task

**Description**: Represents a single todo item in the application

**Fields**:
- `id` (integer): Unique identifier for the task, auto-incrementing starting from 1
- `title` (string): Title or name of the task, required field
- `description` (string): Detailed description of the task, optional field
- `completed` (boolean): Status indicating whether the task is completed, defaults to False

**Validation Rules**:
- `id` must be a positive integer
- `title` must not be empty or None
- `title` length must be between 1 and 255 characters
- `description` length must be between 0 and 1000 characters if provided
- `completed` must be a boolean value (True/False)

**State Transitions**:
- `incomplete` → `complete`: When user marks task as complete
- `complete` → `incomplete`: When user marks task as incomplete

**Relationships**:
- None (standalone entity)

## Entity: TaskCollection

**Description**: In-memory storage container for all tasks in the application

**Fields**:
- `tasks` (list/dict): Collection of Task objects, indexed by ID
- `next_id` (integer): Counter for generating next available ID

**Operations**:
- Add new task to collection
- Retrieve task by ID
- Update task by ID
- Delete task by ID
- List all tasks
- Find all completed tasks
- Find all incomplete tasks
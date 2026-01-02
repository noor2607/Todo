# Quickstart Guide: Todo CLI Application

**Feature**: Todo CLI Application (1-todo-cli-app)
**Date**: 2025-12-31

## Prerequisites

- Python 3.8 or higher
- UV package manager (for project setup)

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies with UV:
   ```bash
   uv sync
   ```

3. Run the application:
   ```bash
   uv run python -m src.todo.main
   ```

## Usage Examples

### Add a new task
```bash
python -m src.todo.main add "Buy groceries" "Milk, bread, eggs"
```

### List all tasks
```bash
python -m src.todo.main list
```

### Mark a task as complete
```bash
python -m src.todo.main complete 1
```

### Mark a task as incomplete
```bash
python -m src.todo.main incomplete 1
```

### Update a task
```bash
python -m src.todo.main update 1 "New title" "New description"
```

### Delete a task
```bash
python -m src.todo.main delete 1
```

## Development

To run tests:
```bash
uv run pytest
```

To run tests with coverage:
```bash
uv run pytest --cov=src.todo
```

## Project Structure
- `src/todo/main.py` - Application entry point
- `src/todo/models/task.py` - Task data model
- `src/todo/services/task_service.py` - Business logic
- `src/todo/cli/commands.py` - CLI command definitions
- `tests/` - Test files organized by module
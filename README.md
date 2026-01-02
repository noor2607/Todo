# Todo CLI Application

A simple in-memory console-based Python Todo application that allows users to manage tasks from the command line.

## Features

- Add tasks with title and description
- List all tasks with their status
- Mark tasks as complete/incomplete
- Update task details
- Delete tasks by ID
- All data stored in memory only (no persistence)

## Prerequisites

- Python 3.8 or higher
- UV package manager

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies with UV:
   ```bash
   uv sync
   ```

## Usage

The application runs as an interactive console menu:

```bash
uv run python -m src.todo.main
```

### Main Menu
The application starts with a main menu:
- Option 1: Help (access all functionality)
- Option 2: Exit (quit the application)

### Help Menu
After selecting "Help", you'll see these options:
- Option 1: Add Task
- Option 2: List Tasks
- Option 3: Update Task
- Option 4: Delete Task
- Option 5: Mark Complete
- Option 6: Mark Incomplete
- Option 7: Back to Main Menu

## Architecture

The application follows a clean architecture pattern with:

- **Models**: Task and TaskCollection in `src/todo/models/task.py`
- **Services**: Business logic in `src/todo/services/task_service.py`
- **CLI**: Command handling in `src/todo/cli/commands.py`
- **Main**: Entry point in `src/todo/main.py`

## Testing

To run tests:
```bash
uv run pytest
```

To run tests with coverage:
```bash
uv run pytest --cov=src.todo
```

## Project Structure

```
src/
├── todo/
│   ├── __init__.py
│   ├── main.py          # CLI entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py      # Task data model
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py  # Business logic for task operations
│   └── cli/
│       ├── __init__.py
│       └── commands.py   # CLI command definitions
├── pyproject.toml       # UV project configuration
└── uv.lock              # Dependency lock file
```

## Design Principles

- **Console-First Interface**: All functionality accessible through CLI
- **In-Memory Operation**: No persistent storage, all data in memory
- **Test-First**: TDD with pytest, 80%+ code coverage
- **No External Dependencies**: Python standard library only
- **Minimalist Design**: Core functionality only, no bells and whistles
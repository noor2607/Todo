# Quickstart: Todo Application Intermediate Features

## Development Setup

1. Ensure you're in the project directory with Python 3.8+ installed
2. Activate your virtual environment: `source .venv/bin/activate` (Linux/Mac) or `.venv\Scripts\activate` (Windows)
3. Navigate to the project root directory

## Key Files to Modify

### Core Models
- `src/todo/models/task.py` - Extend Task model with priority, tags, due_date
- Add new validation methods for the new fields

### Business Logic
- `src/todo/services/task_service.py` - Add search, filter, sort functionality
- Update existing methods to handle new fields

### CLI Interface
- `src/todo/cli/commands.py` - Add new command handlers for new features
- Update display methods to show new fields

### Main Application
- `src/todo/main.py` - Add new menu options and input handlers
- Update display functions to show additional information

## New Features Implementation Order

1. **Extend Task Model** - Add priority, tags, due_date fields with validation
2. **Update Task Service** - Add search, filter, sort methods
3. **Enhance CLI Commands** - Add handlers for new functionality
4. **Update Main Interface** - Add menu options and display enhancements
5. **Testing** - Write unit tests for all new functionality

## Testing

Run tests with: `python -m pytest tests/`

Key test areas:
- Task model validation for new fields
- Search functionality with various inputs
- Filter operations by different criteria
- Sort operations in different orders
- CLI command handling for new features

## Validation Rules

- Priority: "high", "medium", "low" only
- Tags: Up to 10 tags, max 50 chars each
- Due dates: Valid datetime objects or None
- Search: Case-insensitive substring matching
- Filtering: Support AND and OR operations as specified
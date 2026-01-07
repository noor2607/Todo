# Data Model: Todo Application Intermediate Features

## Task Entity Extension

### Fields
- **id** (int): Unique identifier for the task (existing)
- **title** (str): Title of the task (existing)
- **description** (str): Description of the task (existing)
- **completed** (bool): Completion status of the task (existing)
- **priority** (str): Priority level of the task - "high", "medium", or "low" (new)
- **tags** (list of str): List of tags/categories associated with the task (new)
- **due_date** (datetime or None): Optional due date for the task (new)

### Validation Rules
- **priority**: Must be one of "high", "medium", or "low" (case-insensitive)
- **tags**: Each tag must be a non-empty string, maximum 50 characters per tag, maximum 10 tags per task
- **due_date**: If provided, must be a valid date in the future or past (no validation for future-only)
- **title**: Still subject to existing validation (1-255 characters)
- **description**: Still subject to existing validation (0-1000 characters)

### State Transitions
- **priority**: Can be changed at any time through update operation
- **tags**: Can be added, removed, or modified at any time through update operation
- **due_date**: Can be set, changed, or cleared at any time through update operation
- **completed**: Existing state transition rules remain unchanged

## Filter Criteria Entity

### Fields
- **status** (str or None): Filter by completion status - "completed", "pending", or None (all)
- **priority** (str or None): Filter by priority level - "high", "medium", "low", or None (all)
- **tags** (list of str or None): Filter by tags - tasks must have at least one of the specified tags
- **date_range** (tuple of datetime or None): Filter by due date range - (start_date, end_date)

## Sort Criteria Entity

### Fields
- **field** (str): Field to sort by - "due_date", "priority", "title", or "id"
- **order** (str): Sort order - "asc" (ascending) or "desc" (descending)

## Relationships
- Task has a one-to-many relationship with tags (one task can have multiple tags)
- Tags have no direct relationship with other tasks (tags are just strings associated with tasks)
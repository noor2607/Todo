# Data Model: Todo Application Advanced Features

## Core Entities

### Task
```python
class Task:
    id: str (UUID)
    title: str
    description: str (optional)
    status: str (pending, completed, overdue)
    priority: str (high, medium, low)
    tags: List[str]
    created_date: datetime
    completed_date: datetime (optional)
    due_date: datetime (optional)
    recurrence_pattern: RecurrencePattern (optional)
    reminder_time: datetime (optional)
    parent_task_id: str (for recurring tasks - ID of the template task)
```

### RecurrencePattern
```python
class RecurrencePattern:
    pattern_type: str (daily, weekly, monthly)
    interval: int (for complex patterns like "every 3 days")
    end_date: datetime (optional - when recurrence should stop)
    occurrence_count: int (optional - max number of occurrences)
    days_of_week: List[int] (for weekly patterns - 0=Monday, 6=Sunday)
    day_of_month: int (for monthly patterns)
```

### TaskInstance
```python
class TaskInstance:
    id: str (UUID)
    template_task_id: str (references the original recurring task)
    due_date: datetime (specific to this instance)
    status: str (pending, completed, overdue)
    created_date: datetime
    completed_date: datetime (optional)
    reminder_triggered: bool (whether the reminder was shown)
```

## Data Relationships

- A single `Task` with recurrence pattern can generate multiple `TaskInstance` objects
- Each `TaskInstance` refers back to its template `Task` via `template_task_id`
- Non-recurring tasks exist as single `Task` objects without instances
- Due dates and reminders are managed at both the template level (for recurring tasks) and instance level

## Storage Structure

Since all data is stored in-memory:
- `tasks`: Dict[str, Task] - stores all template tasks (including recurring ones)
- `task_instances`: Dict[str, TaskInstance] - stores all instances of recurring tasks
- `active_reminders`: List[Tuple[str, datetime]] - tracks upcoming reminders by task ID and time

## Validation Rules

1. If a task has a recurrence pattern, it serves as a template for generating instances
2. Due dates must be in the future when set
3. Recurrence patterns must have valid parameters (e.g., day_of_month must be valid for monthly patterns)
4. Reminder times must be before the due date
5. Completed recurring task instances trigger creation of the next instance based on the pattern
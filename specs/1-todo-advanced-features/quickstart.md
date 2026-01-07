# Quickstart Guide: Todo Application Advanced Features

## Overview
This guide provides a quick introduction to the advanced features of the Todo application: recurring tasks, due dates, and time-based reminders.

## Setting Up Recurring Tasks

### Creating a Daily Recurring Task
```bash
todo add "Morning jog" --recurrence daily
```

### Creating a Weekly Recurring Task
```bash
todo add "Team meeting" --recurrence weekly --day monday
```

### Creating a Monthly Recurring Task
```bash
todo add "Pay rent" --recurrence monthly --day 1
```

## Adding Due Dates to Tasks

### Setting a Due Date
```bash
todo add "Submit report" --due-date 2026-01-15
```

### Adding Due Date to Existing Task
```bash
todo edit 1 --due-date 2026-01-20
```

## Setting Up Reminders

### With Due Date
```bash
todo add "Doctor appointment" --due-date 2026-01-10 --reminder 24h
```

### For Existing Task
```bash
todo edit 2 --reminder 1h
```

## Viewing Tasks with Advanced Features

### View All Tasks with Due Dates
```bash
todo list --filter due
```

### View Tasks by Due Date
```bash
todo list --sort due-date
```

### View Recurring Tasks
```bash
todo list --filter recurring
```

## Key Commands Summary

| Command | Description |
|---------|-------------|
| `todo add "task" --recurrence daily` | Create daily recurring task |
| `todo add "task" --recurrence weekly --day monday` | Create weekly recurring task |
| `todo add "task" --recurrence monthly --day 1` | Create monthly recurring task |
| `todo add "task" --due-date YYYY-MM-DD` | Add due date to task |
| `todo edit ID --due-date YYYY-MM-DD` | Modify due date of existing task |
| `todo list --filter due` | Show tasks with due dates |
| `todo list --filter recurring` | Show recurring tasks |
| `todo list --filter overdue` | Show overdue tasks |
| `todo list --sort due-date` | Sort tasks by due date |

## Important Notes

- All dates should be in YYYY-MM-DD format
- Recurring tasks generate new instances automatically when previous ones are completed
- Tasks due within 24 hours will be highlighted in yellow
- Overdue tasks will be marked in red
- All data is stored in memory and will be lost when the application closes
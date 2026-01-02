<!--
Sync Impact Report:
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections (new constitution)
Removed sections: N/A
Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
Follow-up TODOs: None
-->

# Todo CLI Constitution

## Core Principles

### I. Console-First Interface
Every feature must be accessible through a command-line interface; User interactions follow standard CLI patterns with clear text input/output protocols; stdin/args → stdout for data, errors → stderr; Support both human-readable and JSON formats for data interchange.

### II. In-Memory Operation
All data operations must occur in memory with no persistent storage; No file I/O, database connections, or external service dependencies; Application state is ephemeral and lost on program termination; Simplicity over persistence for rapid prototyping and testing.

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced; Every feature must have unit tests before implementation; Code coverage minimum 80% for all core functionality.

### IV. Task Management Core
Core functionality must support: adding tasks with title and description, listing all tasks with status, updating task details, deleting tasks by ID, and marking tasks as complete/incomplete; Task ID must be unique integer; Each task must have title, description, and completion status; No advanced features like categories, due dates, or priorities.

### V. No External Dependencies
Application must run with Python standard library only; No third-party packages beyond basic CLI parsing; No network calls, external APIs, or service integrations; All functionality self-contained within the application codebase.

### VI. Minimalist Design
Start simple, follow YAGNI principles; No feature creep beyond basic task management; No authentication, authorization, or multi-user support; Focus on core CLI functionality without bells and whistles.

## Project Structure
All source code must be organized under /src directory; Specification history must be maintained in specs-history directory; UV project structure required with proper pyproject.toml configuration; Test files must be co-located with source files or in dedicated test directories.

## Development Workflow
All features must follow red-green-refactor TDD cycle; Code reviews required for all pull requests; All tests must pass before merging; Commits must reference specific task IDs from tasks.md; Clear documentation required for all public interfaces.

## Governance
This constitution supersedes all other development practices; Amendments require explicit documentation and team approval; All pull requests must verify compliance with these principles; Complexity must be justified against these core principles; Use this document as the primary guidance for development decisions.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
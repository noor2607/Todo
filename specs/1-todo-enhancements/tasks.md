# Tasks: Todo Application Intermediate Features

## Feature Overview
Extend the existing in-memory console-based Python Todo application to support intermediate level organization and usability features including priorities, tags, search, filtering, and sorting.

## Implementation Strategy
- **MVP**: Start with Task Prioritization (US1) as the core feature
- **Incremental Delivery**: Each user story builds upon the previous one
- **Test-First**: All new functionality must have unit tests before implementation
- **Backwards Compatibility**: Preserve existing functionality while adding new features

## Dependencies
- **User Story 1 (P1)**: Core functionality - no dependencies
- **User Story 2 (P1)**: Depends on extended Task model from US1
- **User Story 3 (P2)**: Depends on extended Task model from US1
- **User Story 4 (P2)**: Depends on extended Task model and filtering infrastructure from US2
- **User Story 5 (P3)**: Depends on extended Task model and filtering infrastructure from US2

## Parallel Execution Examples
- **US1 Parallel Tasks**: Task model extension [P], Task service updates [P], CLI command updates [P]
- **US2 Parallel Tasks**: Tag validation [P], Filtering methods [P], CLI filter interface [P]
- **US3 Parallel Tasks**: Search implementation [P], CLI search interface [P]

---

## Phase 1: Setup and Foundation

- [X] T001 Create lib/utils.py for date parsing and utility functions
- [X] T002 Update existing tests to work with extended Task model (prepare for changes)
- [X] T003 Create new test files for extended functionality: tests/unit/test_task.py, tests/unit/test_task_service.py, tests/unit/test_cli.py

## Phase 2: Foundational Extensions

- [X] T004 [P] Extend Task model with priority, tags, and due_date fields in src/todo/models/task.py
- [X] T005 [P] Add validation methods for new fields in src/todo/models/task.py
- [X] T006 [P] Update TaskCollection to handle new fields in src/todo/models/task.py
- [X] T007 [P] Add priority, tags, due_date support to Task.to_dict() and from_dict() methods
- [X] T008 [P] Update TaskService to handle new fields in src/todo/services/task_service.py

## Phase 3: User Story 1 - Task Prioritization (Priority: P1)

**Goal**: Users can assign priority levels (high, medium, low) to tasks and view them sorted by priority.

**Independent Test**: Users can create tasks with priority levels, view tasks sorted by priority, and clearly see which tasks are high priority when viewing their task list.

- [X] T009 [P] [US1] Add priority parameter to add_task method in TaskService
- [X] T010 [P] [US1] Add priority parameter to add_task method in CommandHandler
- [X] T011 [P] [US1] Update CLI input to accept priority when adding tasks in src/todo/main.py
- [X] T012 [US1] Add priority parameter to update_task method in TaskService
- [X] T013 [US1] Add priority parameter to update_task method in CommandHandler
- [X] T014 [US1] Update CLI input to accept priority when updating tasks in src/todo/main.py
- [X] T015 [US1] Update list_tasks display to show priority levels in src/todo/cli/commands.py
- [X] T016 [US1] Update list_tasks display to show priority levels in src/todo/main.py
- [X] T017 [US1] Add sort_by_priority method to TaskService
- [X] T018 [US1] Add priority sorting option to CLI interface in src/todo/main.py
- [X] T019 [US1] Add unit tests for priority functionality in tests/unit/test_task.py
- [X] T020 [US1] Add unit tests for priority functionality in tests/unit/test_task_service.py
- [X] T021 [US1] Add unit tests for priority functionality in tests/unit/test_cli.py

## Phase 4: User Story 2 - Task Tagging and Categorization (Priority: P1)

**Goal**: Users can tag tasks with categories (work, home, personal, etc.) and filter by category.

**Independent Test**: Users can assign tags to tasks and filter their task list by specific tags to see only relevant tasks.

- [ ] T022 [P] [US2] Add tags parameter to add_task method in TaskService
- [ ] T023 [P] [US2] Add tags parameter to add_task method in CommandHandler
- [ ] T024 [P] [US2] Update CLI input to accept tags when adding tasks in src/todo/main.py
- [ ] T025 [US2] Add tags parameter to update_task method in TaskService
- [ ] T026 [US2] Add tags parameter to update_task method in CommandHandler
- [ ] T027 [US2] Update CLI input to accept tags when updating tasks in src/todo/main.py
- [ ] T028 [US2] Update list_tasks display to show tags in src/todo/cli/commands.py
- [ ] T029 [US2] Update list_tasks display to show tags in src/todo/main.py
- [ ] T030 [US2] Add filter_by_tags method to TaskService
- [ ] T031 [US2] Add tag filtering option to CLI interface in src/todo/main.py
- [ ] T032 [US2] Add validation for tags in lib/utils.py
- [ ] T033 [US2] Add unit tests for tagging functionality in tests/unit/test_task.py
- [ ] T034 [US2] Add unit tests for tagging functionality in tests/unit/test_task_service.py
- [ ] T035 [US2] Add unit tests for tagging functionality in tests/unit/test_cli.py

## Phase 5: User Story 3 - Task Search Functionality (Priority: P2)

**Goal**: Users can search tasks by keyword to quickly find specific tasks.

**Independent Test**: Users can enter search keywords and see only tasks that match the search criteria in their title or description.

- [ ] T036 [P] [US3] Add search_tasks method to TaskService in src/todo/services/task_service.py
- [ ] T037 [P] [US3] Add search_tasks method to CommandHandler in src/todo/cli/commands.py
- [ ] T038 [US3] Add search interface to CLI in src/todo/main.py
- [ ] T039 [US3] Add case-insensitive search utility function in lib/utils.py
- [ ] T040 [US3] Add unit tests for search functionality in tests/unit/test_task_service.py
- [ ] T041 [US3] Add unit tests for search functionality in tests/unit/test_cli.py

## Phase 6: User Story 4 - Task Filtering (Priority: P2)

**Goal**: Users can filter tasks by status (completed, pending), priority (high, medium, low), or date.

**Independent Test**: Users can apply filters by status, priority, or date and see only the relevant tasks.

- [ ] T042 [P] [US4] Add filter_tasks method to TaskService in src/todo/services/task_service.py
- [ ] T043 [P] [US4] Add filter_by_status method to TaskService
- [ ] T044 [P] [US4] Add filter_by_priority method to TaskService
- [ ] T045 [US4] Add filter_by_date_range method to TaskService
- [ ] T046 [US4] Add filter_tasks method to CommandHandler in src/todo/cli/commands.py
- [ ] T047 [US4] Add filtering interface to CLI in src/todo/main.py
- [ ] T048 [US4] Add date parsing utility in lib/utils.py
- [ ] T049 [US4] Add unit tests for filtering functionality in tests/unit/test_task_service.py
- [ ] T050 [US4] Add unit tests for filtering functionality in tests/unit/test_cli.py

## Phase 7: User Story 5 - Task Sorting (Priority: P3)

**Goal**: Users can sort tasks by due date, by priority level, or alphabetically by title.

**Independent Test**: Users can select different sorting options and see their task list reorder accordingly.

- [ ] T051 [P] [US5] Add sort_tasks method to TaskService in src/todo/services/task_service.py
- [ ] T052 [P] [US5] Add sort_by_due_date method to TaskService
- [ ] T053 [US5] Add sort_by_title method to TaskService
- [ ] T054 [US5] Add sort_by_priority method (enhanced) to TaskService
- [ ] T055 [US5] Add sorting interface to CLI in src/todo/main.py
- [ ] T056 [US5] Add unit tests for sorting functionality in tests/unit/test_task_service.py
- [ ] T057 [US5] Add unit tests for sorting functionality in tests/unit/test_cli.py

## Phase 8: Polish & Cross-Cutting Concerns

- [ ] T058 Update main menu to include new feature options in src/todo/main.py
- [ ] T059 Update help menu to include instructions for all new features in src/todo/main.py
- [ ] T060 Add comprehensive error handling for new features in src/todo/cli/commands.py
- [ ] T061 Update task display format to show all new fields in a readable way in src/todo/cli/commands.py
- [ ] T062 Add integration tests covering combined usage of new features in tests/integration/
- [ ] T063 Perform end-to-end testing of all user stories
- [ ] T064 Update documentation to reflect new functionality
- [ ] T065 Run full test suite to ensure no regressions
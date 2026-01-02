---
description: "Task list for Todo CLI Application implementation"
---

# Tasks: Todo CLI Application

**Input**: Design documents from `/specs/1-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test tasks included per constitution requirement for test-first approach.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan in src/todo/
- [ ] T002 Initialize Python project with pyproject.toml for UV
- [ ] T003 [P] Create directory structure: src/todo/{models,services,cli}, tests/{test_models,test_services,test_cli}

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task model in src/todo/models/task.py
- [x] T005 Create TaskCollection model in src/todo/models/task.py
- [x] T006 Create TaskService in src/todo/services/task_service.py
- [x] T007 Setup CLI argument parser in src/todo/main.py
- [x] T008 Create CLI command handler in src/todo/cli/commands.py
- [x] T009 Setup basic error handling and logging infrastructure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and description via CLI, assigning unique IDs

**Independent Test**: User can run `todo add "Buy groceries" "Milk, bread, eggs"` and see confirmation with unique ID, then verify task appears in list

### Tests for User Story 1 (Test-first approach required) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for Task model validation in tests/test_models/test_task.py
- [x] T011 [P] [US1] Unit test for TaskService.add_task method in tests/test_services/test_task_service.py
- [x] T012 [P] [US1] Integration test for add command in tests/test_cli/test_commands.py

### Implementation for User Story 1

- [x] T013 [P] [US1] Implement Task validation rules in src/todo/models/task.py
- [x] T014 [US1] Implement TaskService.add_task method in src/todo/services/task_service.py
- [x] T015 [US1] Implement add command in src/todo/cli/commands.py
- [x] T016 [US1] Integrate add command with main CLI in src/todo/main.py
- [x] T017 [US1] Add validation and error handling for add command

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List All Tasks (Priority: P1)

**Goal**: Enable users to see all tasks with their ID, title, description, and completion status

**Independent Test**: User can run `todo list` and see formatted list of all tasks, or "No tasks found" message if empty

### Tests for User Story 2 (Test-first approach required) ⚠️

- [x] T018 [P] [US2] Unit test for TaskService.list_tasks method in tests/test_services/test_task_service.py
- [x] T019 [P] [US2] Integration test for list command in tests/test_cli/test_commands.py

### Implementation for User Story 2

- [x] T020 [US2] Implement TaskService.list_tasks method in src/todo/services/task_service.py
- [x] T021 [US2] Implement list command in src/todo/cli/commands.py
- [x] T022 [US2] Integrate list command with main CLI in src/todo/main.py
- [x] T023 [US2] Add formatting for task display with ID, title, description, and status

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to update task status by marking tasks as complete or incomplete by ID

**Independent Test**: User can run `todo complete 1` and see confirmation, then verify status change in task list

### Tests for User Story 3 (Test-first approach required) ⚠️

- [x] T024 [P] [US3] Unit test for TaskService.mark_complete method in tests/test_services/test_task_service.py
- [x] T025 [P] [US3] Unit test for TaskService.mark_incomplete method in tests/test_services/test_task_service.py
- [x] T026 [P] [US3] Integration test for complete/incomplete commands in tests/test_cli/test_commands.py

### Implementation for User Story 3

- [x] T027 [US3] Implement TaskService.mark_complete method in src/todo/services/task_service.py
- [x] T028 [US3] Implement TaskService.mark_incomplete method in src/todo/services/task_service.py
- [x] T029 [US3] Implement complete command in src/todo/cli/commands.py
- [x] T030 [US3] Implement incomplete command in src/todo/cli/commands.py
- [x] T031 [US3] Integrate complete/incomplete commands with main CLI in src/todo/main.py

**Checkpoint**: All user stories 1, 2, and 3 should now be independently functional

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Enable users to modify task title and description by ID

**Independent Test**: User can run `todo update 1 "New title" "New description"` and see confirmation, then verify changes in task list

### Tests for User Story 4 (Test-first approach required) ⚠️

- [x] T032 [P] [US4] Unit test for TaskService.update_task method in tests/test_services/test_task_service.py
- [x] T033 [P] [US4] Integration test for update command in tests/test_cli/test_commands.py

### Implementation for User Story 4

- [x] T034 [US4] Implement TaskService.update_task method in src/todo/services/task_service.py
- [x] T035 [US4] Implement update command in src/todo/cli/commands.py
- [x] T036 [US4] Integrate update command with main CLI in src/todo/main.py
- [x] T037 [US4] Add validation for update parameters

**Checkpoint**: All user stories 1, 2, 3, and 4 should now be independently functional

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove tasks by ID

**Independent Test**: User can run `todo delete 1` and see confirmation, then verify task no longer appears in task list

### Tests for User Story 5 (Test-first approach required) ⚠️

- [x] T038 [P] [US5] Unit test for TaskService.delete_task method in tests/test_services/test_task_service.py
- [x] T039 [P] [US5] Integration test for delete command in tests/test_cli/test_commands.py

### Implementation for User Story 5

- [x] T040 [US5] Implement TaskService.delete_task method in src/todo/services/task_service.py
- [x] T041 [US5] Implement delete command in src/todo/cli/commands.py
- [x] T042 [US5] Integrate delete command with main CLI in src/todo/main.py
- [x] T043 [US5] Add error handling for non-existent task IDs

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T044 [P] Documentation updates in README.md
- [x] T045 Code cleanup and refactoring across all modules
- [x] T046 [P] Additional unit tests to achieve 80%+ coverage in tests/
- [x] T047 Error handling improvements across all commands
- [x] T048 Run quickstart.md validation to ensure all commands work as documented
- [x] T049 Final integration testing of all features together

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for Task model validation in tests/test_models/test_task.py"
Task: "Unit test for TaskService.add_task method in tests/test_services/test_task_service.py"
Task: "Integration test for add command in tests/test_cli/test_commands.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Implement Task validation rules in src/todo/models/task.py"
Task: "Implement TaskService.add_task method in src/todo/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
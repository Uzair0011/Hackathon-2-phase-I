# Todo Console App - Implementation Tasks

## Feature Overview

A Python 3.13+ command-line Todo application that stores tasks in memory only. This is a hackathon MVP that strictly follows clean code principles, proper Python structure, and Spec-Kit Plus conventions.

## Dependencies

- User Story 2 (View Tasks) depends on User Story 1 (Add Task) for basic task creation
- User Stories 3, 4, 5 depend on User Story 1 for basic task creation
- All user stories depend on foundational setup tasks

## Parallel Execution Examples

- Task model and validation can be developed in parallel with CLI interface
- Individual feature methods (add, update, delete, mark) can be developed in parallel after foundational setup
- Error handling can be implemented alongside each feature

## Implementation Strategy

1. **MVP First**: Implement basic add and view functionality to establish core architecture
2. **Incremental Delivery**: Add features one by one with complete error handling
3. **Test-Driven**: Each feature should be testable independently before moving to the next

## Phase 1: Setup

- [X] T001 Create project structure with src/ directory
- [X] T002 Create src/main.py file with basic Python file structure
- [X] T003 Set up basic project documentation (README.md)

## Phase 2: Foundational

- [X] T004 [P] Define Task entity structure in src/main.py
- [X] T005 [P] Implement TodoApp class structure with in-memory storage
- [X] T006 [P] Set up ID counter for sequential ID assignment
- [X] T007 [P] Create basic CLI loop structure with menu display

## Phase 3: User Story 1 - Add Task [US1]

- [X] T008 [US1] Implement add_task method with title validation (255 char limit)
- [X] T009 [US1] Implement description parameter handling for add_task
- [X] T010 [US1] Add sequential ID assignment logic to add_task
- [X] T011 [US1] Implement success message for add_task
- [X] T012 [US1] Add error handling for empty titles in add_task
- [X] T013 [US1] Add error handling for title length in add_task
- [X] T014 [US1] Implement whitespace-only title validation
- [X] T015 [US1] Add CLI interface for Add Task option (option 1)

**User Story 1 Test Criteria**: User can add a new task with title and optional description, receive a success message with assigned ID, and see appropriate error messages for invalid inputs.

## Phase 4: User Story 2 - View Tasks [US2]

- [X] T016 [US2] Implement view_tasks method to display all tasks
- [X] T017 [US2] Add status indicator formatting ([ ] for incomplete, [x] for complete)
- [X] T018 [US2] Implement proper display format with ID, title, description, status
- [X] T019 [US2] Add handling for empty task list ("No tasks in the list.")
- [X] T020 [US2] Add clear separation between tasks in display
- [X] T021 [US2] Add "(No description)" display for empty descriptions
- [X] T022 [US2] Add CLI interface for View Tasks option (option 2)

**User Story 2 Test Criteria**: User can view all tasks with proper formatting, clear status indicators, and appropriate message for empty lists.

## Phase 5: User Story 3 - Update Task [US3]

- [X] T023 [US3] Implement update_task method with task lookup by ID
- [X] T024 [US3] Add partial update capability (update only provided fields)
- [X] T025 [US3] Implement title validation for updates (255 char limit, non-empty)
- [X] T026 [US3] Add success message for update_task
- [X] T027 [US3] Add error handling for non-existent task IDs
- [X] T028 [US3] Add error handling for empty titles in updates
- [X] T029 [US3] Add CLI interface for Update Task option (option 3)
- [X] T030 [US3] Implement input prompts for task ID, new title, and new description

**User Story 3 Test Criteria**: User can update task title and/or description by ID, with appropriate error handling for invalid inputs and non-existent tasks.

## Phase 6: User Story 4 - Delete Task [US4]

- [X] T031 [US4] Implement delete_task method with task lookup by ID
- [X] T032 [US4] Add task removal from in-memory list
- [X] T033 [US4] Implement success message for delete_task
- [X] T034 [US4] Add error handling for non-existent task IDs
- [X] T035 [US4] Ensure remaining tasks retain their original IDs
- [X] T036 [US4] Add CLI interface for Delete Task option (option 4)
- [X] T037 [US4] Implement input prompt for task ID

**User Story 4 Test Criteria**: User can delete a task by ID, with appropriate success message and error handling for non-existent tasks.

## Phase 7: User Story 5 - Mark Complete/Incomplete [US5]

- [X] T038 [US5] Implement mark_task method with task lookup by ID
- [X] T039 [US5] Add completion status toggle logic
- [X] T040 [US5] Implement success message with new status ("complete" or "incomplete")
- [X] T041 [US5] Add error handling for non-existent task IDs
- [X] T042 [US5] Add CLI interface for Mark Task option (option 5)
- [X] T043 [US5] Implement input prompt for task ID

**User Story 5 Test Criteria**: User can toggle task completion status by ID, with appropriate success message and error handling for non-existent tasks.

## Phase 8: Error Handling & Input Validation

- [X] T044 Add validation for non-numeric input when task ID expected
- [X] T045 Add error handling for invalid menu options
- [X] T046 Implement consistent error message formatting
- [X] T047 Add graceful handling of keyboard interrupts (Ctrl+C)

## Phase 9: Polish & Cross-Cutting Concerns

- [X] T048 Add welcome message on application startup
- [X] T049 Review and improve all user-facing messages for clarity
- [X] T050 Add input sanitization where appropriate
- [X] T051 Perform final code review for PEP 8 compliance
- [X] T052 Test complete application flow with all 5 features
- [X] T053 Add proper exit handling for option 0
- [X] T054 Update README.md with usage instructions
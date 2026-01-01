# Todo Console App - Implementation Plan

## Technical Context

- **Feature**: The Evolution of Todo – Phase 1 (In-Memory Python Console App)
- **Language**: Python 3.13+
- **Storage**: In-memory only (no persistence)
- **Interface**: Command-line menu system
- **Dependencies**: Python standard library only
- **Architecture**: Single-file application with modular structure
- **User Interaction**: Menu-driven console interface

## Architecture Sketch

### High-level Structure
The application will be structured as a single Python module with logical separation of concerns:
- **Main Application Class**: `TodoApp` manages the application state and orchestrates operations
- **Data Layer**: In-memory list of task dictionaries
- **Business Logic Layer**: Methods for each of the 5 core operations
- **CLI Layer**: Menu system and user input handling

### Module Responsibilities
- **Models**: Task data structure and validation (within the main class)
- **Services**: Core business logic (add, update, delete, view, mark operations)
- **CLI**: User interface and input handling (menu system, validation)

### Data Flow
1. User interacts with menu system
2. CLI layer parses user input and validates format
3. Business logic layer processes the request against in-memory data
4. Results are formatted and returned to CLI layer for display
5. Application loop continues until user exits

### Task State Management
- Tasks stored in a Python list of dictionaries
- Each task: `{"id": int, "title": str, "description": str, "completed": bool}`
- Sequential ID assignment using a counter that increments with each new task
- Deleted IDs are not reused (maintains ID integrity)

## Section Structure

### File Organization
- `src/main.py`: Main application with TodoApp class and CLI interface
- `specs/1-todo-console-app/data-model.md`: Task entity specification
- `specs/1-todo-console-app/research.md`: Technical decisions and research
- `specs/1-todo-console-app/contracts/`: API contracts (internal function contracts)
- `specs/1-todo-console-app/quickstart.md`: Setup and usage instructions

### Feature-to-Module Mapping
- **Add Task**: `TodoApp.add_task()` method
- **View Tasks**: `TodoApp.view_tasks()` method
- **Update Task**: `TodoApp.update_task()` method
- **Delete Task**: `TodoApp.delete_task()` method
- **Mark Complete/Incomplete**: `TodoApp.mark_task()` method
- **CLI Interface**: `TodoApp.run()` and helper methods

## Constitution Check

### I. In-Memory Data Storage
✅ All task data stored in memory only using Python list of dictionaries

### II. Command-Line Interface Focus
✅ Text-based menu interface for all operations with clear user prompts

### III. Test-First (NON-NEGOTIABLE)
✅ Implementation will follow test-driven approach with validation for each feature

### IV. Input Validation and Error Handling
✅ All user inputs validated with appropriate error messages for edge cases

### V. Clean Code and PEP 8 Compliance
✅ Code will follow Python PEP 8 standards with meaningful names and proper structure

### VI. Minimal Dependencies
✅ Using only Python standard library modules with no external dependencies

## Research

### Decision: In-memory data structure choice
- **Rationale**: Using a Python list of dictionaries for simplicity and direct access
- **Alternatives considered**: Dictionary with ID as key, custom class objects
- **Chosen**: List of dictionaries allows for easy iteration and maintains insertion order

### Decision: Task ID generation strategy
- **Rationale**: Maintain a counter that increments with each new task, never reuse IDs
- **Alternatives considered**: Using list index, random ID generation, UUIDs
- **Chosen**: Sequential counter starting from 1, no reuse after deletion

### Decision: Error handling strategy for invalid IDs
- **Rationale**: Return boolean success/failure and print user-friendly messages
- **Alternatives considered**: Exception handling, return error codes
- **Chosen**: Boolean return with console output for simplicity

### Decision: CLI interaction pattern
- **Rationale**: Menu-based loop provides clear, consistent user experience
- **Alternatives considered**: Command-line arguments, continuous prompt
- **Chosen**: Numbered menu system (1-5 for features, 0 to exit)

### Decision: Separation of concerns
- **Rationale**: Separate business logic from UI for testability and maintainability
- **Alternatives considered**: All-in-one functions, multiple classes
- **Chosen**: Single class with methods for each operation, clear separation of concerns

## Phase 0: Outline & Research

### Research Tasks Completed
- Python 3.13+ standard library capabilities
- Best practices for CLI applications
- In-memory data structure options
- Error handling patterns for console apps
- Menu system design patterns

## Phase 1: Design & Contracts

### Data Model
- Task Entity: `{"id": int, "title": str, "description": str, "completed": bool}`
- ID: Unique, sequential, non-reusable after deletion
- Title: Required, non-empty, max 255 chars
- Description: Optional, max 1000 chars
- Completed: Boolean, default False

### API Contracts
- `add_task(title: str, description: str = "") -> Optional[int]`
- `delete_task(task_id: int) -> bool`
- `update_task(task_id: int, new_title: Optional[str] = None, new_description: Optional[str] = None) -> bool`
- `view_tasks() -> None`
- `mark_task(task_id: int) -> bool`

### Quickstart Guide
1. Install Python 3.13+
2. Run: `python src/main.py`
3. Follow the menu prompts to interact with tasks

## Phase 2: Implementation Strategy

### Foundation Layer
- Create `TodoApp` class structure
- Implement in-memory storage mechanism
- Set up basic CLI loop

### Analysis Layer
- Implement validation for each operation
- Add error handling for edge cases
- Create helper methods for common operations

### Synthesis Layer
- Integrate all components
- Add user-friendly messages
- Complete menu system
- Test all functionality

## Key Decisions

### In-memory data structure choice
- **Decision**: Use Python list of dictionaries
- **Options**: List of dicts, dict with ID as key, custom class objects
- **Trade-offs**: List of dicts is simple but requires search; dict provides O(1) access but more complex to iterate
- **Final choice**: List of dictionaries for simplicity and readability

### Task ID generation strategy
- **Decision**: Sequential counter that doesn't reuse IDs
- **Options**: Sequential counter, list index as ID, UUID generation
- **Trade-offs**: Sequential is simple but IDs grow forever; list index reuses but confuses users
- **Final choice**: Sequential counter that only increments, no reuse

### Error handling strategy for invalid IDs
- **Decision**: Return success/failure boolean and print messages
- **Options**: Return codes, exceptions, boolean with print
- **Trade-offs**: Exceptions are more robust but complex; return codes require checking; boolean with print is simple
- **Final choice**: Boolean return with console output for user feedback

### CLI interaction pattern
- **Decision**: Menu-based numbered system
- **Options**: Menu system, command-line arguments, continuous prompt
- **Trade-offs**: Menu is clear but verbose; arguments are efficient but less discoverable
- **Final choice**: Numbered menu system for clarity and ease of use

### Separation of concerns
- **Decision**: Single class with methods for each operation
- **Options**: All-in-one functions, multiple classes, single class with methods
- **Trade-offs**: Multiple classes is more modular but overkill; functions are simple but harder to maintain
- **Final choice**: Single class with well-defined methods

## Testing & Validation Strategy

### Validation Checks
- Each feature works as specified in the requirements
- Error conditions handled gracefully
- All edge cases covered

### Manual Testing via Console
- Add multiple tasks and verify IDs are sequential
- View tasks and verify correct display format
- Update tasks and verify changes persist
- Delete tasks and verify they're removed
- Mark tasks and verify status toggles

### Edge Cases
- Empty task list: Verify appropriate message
- Invalid task ID: Verify error message
- Updating/deleting non-existent tasks: Verify error handling
- Marking completion multiple times: Verify toggling behavior
- Empty titles: Verify error message
- Whitespace-only titles: Verify they're allowed
- Non-numeric input where numeric expected: Verify error handling

### Feature Verification
- All 5 core features accessible through CLI
- Success messages match specification
- Error messages are user-friendly
- Application maintains state correctly

## Quality Validation

### Clean Code Principles
- Functions are short and focused (single responsibility)
- Meaningful variable and function names
- Proper indentation and formatting (PEP 8)
- Comments only where necessary for clarity

### Readability and Naming
- Clear, descriptive method names
- Consistent naming conventions
- Logical code organization

### Code Hygiene
- No unused imports or variables
- No dead code or unreachable statements
- Minimal complexity in each function
- Proper separation of business logic and UI

### Specification Adherence
- All requirements from spec implemented
- No ambiguity in implementation approach
- Edge cases handled as specified
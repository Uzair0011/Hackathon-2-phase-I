# Todo Console App Specification

## Feature Overview

A Python 3.13+ command-line Todo application that stores tasks in memory only. This is a hackathon MVP that strictly follows clean code principles, proper Python structure, and Spec-Kit Plus conventions.

## Data Models

### Task Entity
- **id**: Unique integer (auto-increment, sequential IDs that are not reused after deletion)
- **title**: String (required, non-empty, non-whitespace)
- **description**: String (optional, may be empty string, displayed as "(No description)" when empty)
- **completed**: Boolean (default: False)

### Task Storage
- In-memory list of task dictionaries
- No persistence to disk
- Tasks remain in memory for the duration of the application session

## Functional Requirements

### 1. Add Task
- User provides a title (required) and description (optional)
- System assigns a unique sequential ID (auto-increment from 1)
- Task is stored with completed status set to False by default
- Success message: "Task added successfully with ID: {id}"
- Error handling:
  - Empty title: "Error: Title cannot be empty"
  - Title too long: "Error: Title exceeds maximum length of 255 characters"

### 2. View Tasks
- Display all tasks in the system with clear status indicators
- Format: "[ ]" for incomplete tasks, "[x]" for completed tasks
- Show: ID, title, description, and completion status
- If no tasks exist: "No tasks in the list."
- Tasks are displayed in a readable format with clear separation

### 3. Update Task
- User provides a task ID and new title and/or description
- System updates the specified fields if the task exists
- Only update fields that are provided (partial updates allowed)
- Success message: "Task with ID {id} updated successfully"
- Error handling:
  - Task not found: "Error: Task with ID {id} does not exist"
  - Empty title: "Error: Title cannot be empty"

### 4. Delete Task
- User provides a task ID
- System removes the task from the list if it exists
- Remaining tasks retain their original IDs
- Success message: "Task with ID {id} deleted successfully"
- Error handling:
  - Task not found: "Error: Task with ID {id} does not exist"

### 5. Mark Complete/Incomplete
- User provides a task ID
- System toggles the completion status of the task
- Success message: "Task with ID {id} marked as {status}" where status is "complete" or "incomplete"
- Error handling:
  - Task not found: "Error: Task with ID {id} does not exist"

## Application Behavior

### CLI Flow
1. Welcome message displayed on startup
2. Main menu presented with options:
   - 1: Add Task
   - 2: View Tasks
   - 3: Update Task
   - 4: Delete Task
   - 5: Mark Complete/Incomplete
   - 0: Exit
3. User selects option and provides required input
4. System processes the request and displays appropriate response
5. Menu is shown again until user selects Exit (0)

### Error Handling
- Invalid input formats (e.g., non-numeric IDs when numeric expected): "Error: Task ID must be a number"
- Non-existent task IDs: "Error: Task with ID {id} does not exist"
- Empty inputs where not allowed: "Error: [Field] cannot be empty"
- Invalid menu options: Display error message and return to main menu
- Titles with only whitespace: "Error: Title cannot be empty"
- All error messages are user-friendly and actionable

## User Scenarios & Testing

### Scenario 1: Adding a new task
1. User selects option 1 (Add Task)
2. User enters a title "Buy groceries"
3. User enters a description "Milk, bread, eggs"
4. System assigns ID and adds task to list
5. Success message displayed with assigned ID

### Scenario 2: Viewing all tasks
1. User selects option 2 (View Tasks)
2. System displays all tasks with status indicators
3. Each task shows ID, title, description, and completion status

### Scenario 3: Updating a task
1. User selects option 3 (Update Task)
2. User enters task ID
3. User provides new title and/or description
4. System updates the task
5. Success message displayed

### Scenario 4: Deleting a task
1. User selects option 4 (Delete Task)
2. User enters task ID
3. System removes the task from the list
4. Success message displayed

### Scenario 5: Marking task status
1. User selects option 5 (Mark Complete/Incomplete)
2. User enters task ID
3. System toggles the completion status
4. Success message displayed with new status

## Success Criteria

- Users can add new tasks with unique IDs in under 5 seconds
- Task list displays all items with clear completion status indicators
- Update operations complete successfully 95% of the time when valid inputs are provided
- All error conditions are handled gracefully with appropriate user messages
- Application maintains responsive menu interface with no more than 2-second response time for basic operations
- All 5 core features are accessible through the command-line interface

## Clarifications

### Session 2026-01-01
- Q: What happens to deleted task IDs? → A: New tasks continue with the next available sequential ID (no ID reuse)
- Q: Are titles with only whitespace allowed? → A: Allow titles with only whitespace characters
- Q: How should empty descriptions be handled? → A: Store empty descriptions as empty strings and display them as "(No description)"
- Q: How to handle invalid menu options? → A: Display an error message and return to the main menu
- Q: How to handle non-numeric input when a task ID is expected? → A: Display "Error: Task ID must be a number" and return to the main menu

## Constraints and Assumptions

### Constraints
- No database or file persistence - all data is stored in memory only
- No external dependencies beyond Python 3.13+ standard library
- Console-based interaction only (no GUI)
- Single-user application (no concurrent users)
- Maximum title length: 255 characters
- Maximum description length: 1000 characters

### Assumptions
- Python 3.13+ is available on the target system
- UV is used for environment management
- Application runs in a standard terminal environment
- User input is provided via stdin
- All operations are synchronous (no background processing)
- Task IDs start at 1 and increment sequentially, and deleted IDs are not reused
- Application state is lost when the program exits
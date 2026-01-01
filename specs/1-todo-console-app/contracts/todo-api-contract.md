# Todo Console App - API Contract

## Internal Function Contracts

### Task Management Functions

#### `add_task(title: str, description: str = "") -> Optional[int]`
- **Purpose**: Add a new task to the in-memory list
- **Input**:
  - `title`: Required string (non-empty, max 255 chars)
  - `description`: Optional string (max 1000 chars)
- **Output**:
  - Returns new task ID if successful
  - Returns None if validation fails
- **Side Effects**: Adds task to in-memory list, increments ID counter
- **Preconditions**: Title is valid
- **Postconditions**: New task exists in the list with completed=False

#### `delete_task(task_id: int) -> bool`
- **Purpose**: Remove a task from the in-memory list by ID
- **Input**: `task_id`: Positive integer that exists in the list
- **Output**: True if deletion successful, False if task not found
- **Side Effects**: Removes task from in-memory list
- **Preconditions**: Task with given ID exists
- **Postconditions**: Task no longer exists in the list

#### `update_task(task_id: int, new_title: Optional[str] = None, new_description: Optional[str] = None) -> bool`
- **Purpose**: Update title and/or description of an existing task
- **Input**:
  - `task_id`: Positive integer that exists in the list
  - `new_title`: Optional new title (if provided, must be valid)
  - `new_description`: Optional new description
- **Output**: True if update successful, False if task not found
- **Side Effects**: Modifies existing task in the list
- **Preconditions**: Task with given ID exists
- **Postconditions**: Task fields updated as specified

#### `view_tasks() -> None`
- **Purpose**: Display all tasks in the console
- **Input**: None
- **Output**: Prints formatted task list to console
- **Side Effects**: None on data, outputs to console
- **Preconditions**: None
- **Postconditions**: Tasks displayed to user

#### `mark_task(task_id: int) -> bool`
- **Purpose**: Toggle the completion status of a task
- **Input**: `task_id`: Positive integer that exists in the list
- **Output**: True if toggle successful, False if task not found
- **Side Effects**: Changes completion status of existing task
- **Preconditions**: Task with given ID exists
- **Postconditions**: Task completion status toggled

### CLI Functions

#### `run() -> None`
- **Purpose**: Main application loop with menu interface
- **Input**: None (reads from stdin)
- **Output**: Interactive menu system
- **Side Effects**: Multiple (all application functionality)
- **Preconditions**: Console is available for input/output
- **Postconditions**: Application terminates when user exits

#### `_handle_add_task() -> None`
- **Purpose**: Handle the add task workflow with user input
- **Input**: None (reads from stdin)
- **Output**: Prompts user and calls add_task
- **Side Effects**: May add a task to the list

#### `_handle_update_task() -> None`
- **Purpose**: Handle the update task workflow with user input
- **Input**: None (reads from stdin)
- **Output**: Prompts user and calls update_task
- **Side Effects**: May update a task in the list

#### `_handle_delete_task() -> None`
- **Purpose**: Handle the delete task workflow with user input
- **Input**: None (reads from stdin)
- **Output**: Prompts user and calls delete_task
- **Side Effects**: May remove a task from the list

#### `_handle_mark_task() -> None`
- **Purpose**: Handle the mark task workflow with user input
- **Input**: None (reads from stdin)
- **Output**: Prompts user and calls mark_task
- **Side Effects**: May toggle completion status of a task

## Error Handling Contracts

### Validation Errors
- Functions validate inputs and return appropriate success/failure indicators
- User-friendly error messages printed to console
- Application state unchanged when validation fails

### Lookup Errors
- Functions that require existing task IDs return False when ID not found
- Appropriate error messages printed to console
- Application state unchanged when lookup fails

## Data Contracts

### Task Dictionary Format
- All tasks stored as dictionaries with keys: "id", "title", "description", "completed"
- ID is a unique positive integer
- Title is a non-empty string (after validation)
- Description is a string (may be empty)
- Completed is a boolean value
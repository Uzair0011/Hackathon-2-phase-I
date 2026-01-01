# Todo Console App - Quickstart Guide

## Setup

### Prerequisites
- Python 3.13 or higher
- UV package manager (optional, for virtual environment management)

### Environment Setup
1. Clone or download the project
2. Navigate to the project directory
3. (Optional) Create a virtual environment:
   ```bash
   uv venv  # or use python -m venv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

### Running the Application
```bash
python src/main.py
```

## Basic Usage

### Main Menu
Once the application starts, you'll see the main menu:
```
--- Todo Menu ---
1: Add Task
2: View Task List
3: Update Task
4: Delete Task
5: Mark Task Complete/Incomplete
0: Exit
------------------
```

### Adding a Task
1. Select option `1`
2. Enter a title for the task
3. Optionally enter a description
4. The system will assign an ID and confirm the addition

### Viewing Tasks
1. Select option `2`
2. All tasks will be displayed with their status
3. Format: `[ ]` for incomplete, `[x]` for complete

### Updating a Task
1. Select option `3`
2. Enter the task ID to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

### Deleting a Task
1. Select option `4`
2. Enter the task ID to delete
3. The task will be removed from the list

### Marking Task Completion
1. Select option `5`
2. Enter the task ID to toggle
3. The completion status will be toggled

## Error Handling

### Common Error Messages
- `"Error: Title cannot be empty"` - Title must contain non-whitespace characters
- `"Error: Task with ID {id} does not exist"` - No task with the given ID
- `"Error: Task ID must be a number"` - Non-numeric input provided where numeric expected

### Recovery
- Invalid inputs will return to the main menu
- The application maintains its state after errors
- Simply retry the operation with valid input

## Data Persistence
- All data is stored in memory only
- Tasks are lost when the application exits
- No save or load functionality exists

## Exit
- Select option `0` to exit the application
- All tasks will be lost upon exit
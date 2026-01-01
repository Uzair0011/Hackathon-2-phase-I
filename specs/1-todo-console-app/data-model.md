# Todo Console App - Data Model

## Task Entity

### Structure
```python
{
    "id": int,           # Unique sequential identifier (non-reusable after deletion)
    "title": str,        # Required task title (non-empty, max 255 chars)
    "description": str,  # Optional task description (max 1000 chars)
    "completed": bool    # Completion status (default: False)
}
```

### Field Definitions

#### ID
- **Type**: Integer
- **Constraints**: Unique, positive, sequential
- **Generation**: Auto-increment from 1, no reuse after deletion
- **Validation**: Must be a positive integer that exists in the task list

#### Title
- **Type**: String
- **Constraints**: Required, non-empty, max 255 characters
- **Validation**: Must not be empty or contain only whitespace
- **Default**: None (required field)

#### Description
- **Type**: String
- **Constraints**: Optional, max 1000 characters
- **Validation**: May be empty string
- **Default**: Empty string ("")
- **Display**: When empty, shown as "(No description)"

#### Completed
- **Type**: Boolean
- **Constraints**: True or False only
- **Default**: False
- **Behavior**: Toggled between True/False by mark operation

### State Transitions
- **New Task**: `completed = False` (default)
- **Mark Operation**: `completed = not completed` (toggle behavior)
- **Update Operation**: Only `title` and `description` change, `completed` remains

## In-Memory Storage Structure

### Task Collection
- **Type**: Python List
- **Content**: List of Task Entity dictionaries
- **Access Pattern**: Iteration for viewing, search by ID for operations
- **Persistence**: In-memory only, lost on application exit

### ID Management
- **Next ID Tracker**: Integer counter starting at 1
- **Assignment**: Increment counter with each new task
- **Reuse Policy**: IDs are never reused after deletion
- **Sequence**: Always maintains next available sequential number

## Validation Rules

### Title Validation
- Must not be empty after stripping whitespace
- Must not exceed 255 characters
- May contain any valid string characters

### Description Validation
- May be empty
- Must not exceed 1000 characters
- May contain any valid string characters

### ID Validation
- Must be a positive integer
- Must exist in the current task list
- Used for lookup operations only

## Relationships
- No relationships between tasks
- All tasks are independent entities
- No parent-child or linking relationships

## Lifecycle

### Creation
1. User provides title (required) and description (optional)
2. System assigns next available sequential ID
3. Task created with `completed = False`
4. Task added to in-memory list

### Update
1. User provides existing task ID
2. User provides new title and/or description
3. System updates only provided fields
4. ID and completion status remain unchanged

### Deletion
1. User provides existing task ID
2. System removes task from list
3. Remaining tasks retain their original IDs
4. Next new task continues with next sequential ID

### Completion Toggle
1. User provides existing task ID
2. System toggles completion status
3. Task remains in the same position in the list
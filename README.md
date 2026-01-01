# The Evolution of Todo - Phase 1: Todo In-Memory Python Console App

A simple command-line Todo application built in Python that stores tasks in memory (no persistence). Demonstrates core task management features via a terminal interface.

## Features

- **Add Task**: Add new tasks with title and description
- **View Task List**: Display all tasks with ID, title, description, and status
- **Update Task**: Update task title and/or description
- **Delete Task**: Remove tasks by ID
- **Mark Complete/Incomplete**: Toggle task completion status

## Setup

### Prerequisites

- Python 3.13 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo-console-app
   ```

2. Run the application:
   ```bash
   python src/main.py
   ```

## Usage

The application runs in a loop with a menu interface:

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
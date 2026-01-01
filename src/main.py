#!/usr/bin/env python3
"""
Todo Console Application
Part of "The Evolution of Todo" - Phase 1: Todo In-Memory Python Console App

A simple command-line Todo application that stores tasks in memory with no persistence.
Features include: Add, Delete, Update, View, and Mark tasks as complete/incomplete.
"""

import sys
from typing import List, Dict, Optional


class TodoApp:
    """Main Todo application class managing in-memory task storage and operations."""

    def __init__(self):
        """Initialize the Todo application with an empty task list."""
        self.tasks: List[Dict] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Optional[int]:
        """
        Add a new task to the in-memory list.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            The ID of the newly created task, or None if invalid input
        """
        # Validate title is not empty after stripping whitespace
        if not title or not title.strip():
            print("Error: Title cannot be empty")
            return None

        # Validate title length
        if len(title) > 255:
            print("Error: Title exceeds maximum length of 255 characters")
            return None

        # Create task dictionary
        task = {
            "id": self.next_id,
            "title": title.strip(),
            "description": description.strip(),
            "completed": False
        }

        # Add task to list and increment ID counter
        self.tasks.append(task)
        task_id = self.next_id
        self.next_id += 1

        print(f"Task added successfully with ID: {task_id}")
        return task_id

    def _handle_add_task(self):
        """Handle the add task workflow with user input."""
        try:
            title = input("Enter task title: ").strip()
            description = input("Enter task description (optional): ").strip()
            self.add_task(title, description)
        except KeyboardInterrupt:
            print("\nAdd task operation cancelled.")
        except Exception as e:
            print(f"Error adding task: {e}")

    def view_tasks(self):
        """Display all tasks in a formatted list."""
        if not self.tasks:
            print("No tasks in the list.")
            return

        print("Current Tasks:")
        for task in self.tasks:
            status = "[x]" if task["completed"] else "[ ]"
            desc = task["description"] if task["description"] else "(No description)"
            print(f"{status} ID: {task['id']} - {task['title']} - {desc}")
            print("---")

    def update_task(self, task_id: int, new_title: Optional[str] = None,
                   new_description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description by its ID.

        Args:
            task_id: The ID of the task to update
            new_title: New title (if provided)
            new_description: New description (if provided)

        Returns:
            True if task was updated, False if task not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                # Update title if provided
                if new_title is not None:
                    if not new_title or not new_title.strip():
                        print("Error: Title cannot be empty")
                        return False

                    if len(new_title) > 255:
                        print("Error: Title exceeds maximum length of 255 characters")
                        return False

                    task["title"] = new_title.strip()

                # Update description if provided
                if new_description is not None:
                    task["description"] = new_description.strip()

                print(f"Task with ID {task_id} updated successfully")
                return True

        print(f"Error: Task with ID {task_id} does not exist")
        return False

    def _handle_update_task(self):
        """Handle the update task workflow with user input."""
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number")
                return

            task_id = int(task_id_input)
            task = self.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} does not exist")
                return

            print(f"Current task: {task['title']}")
            new_title = input("Enter new title (or press Enter to keep current): ").strip()
            new_title = new_title if new_title else None

            new_description = input("Enter new description (or press Enter to keep current): ").strip()
            new_description = new_description if new_description else None

            # Only update if at least one field is provided
            if new_title is not None or new_description is not None:
                self.update_task(task_id, new_title, new_description)
            else:
                print("No changes provided, task not updated.")

        except KeyboardInterrupt:
            print("\nUpdate task operation cancelled.")
        except Exception as e:
            print(f"Error updating task: {e}")

    def get_task_by_id(self, task_id: int) -> Optional[Dict]:
        """
        Helper method to get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task dictionary if found, None otherwise
        """
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was deleted, False if task not found
        """
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                self.tasks.pop(i)
                print(f"Task with ID {task_id} deleted successfully")
                return True

        print(f"Error: Task with ID {task_id} does not exist")
        return False

    def _handle_delete_task(self):
        """Handle the delete task workflow with user input."""
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number")
                return

            task_id = int(task_id_input)
            self.delete_task(task_id)
        except KeyboardInterrupt:
            print("\nDelete task operation cancelled.")
        except Exception as e:
            print(f"Error deleting task: {e}")

    def mark_task(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task by its ID.

        Args:
            task_id: The ID of the task to mark

        Returns:
            True if task status was toggled, False if task not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = not task["completed"]
                status = "complete" if task["completed"] else "incomplete"
                print(f"Task with ID {task_id} marked as {status}")
                return True

        print(f"Error: Task with ID {task_id} does not exist")
        return False

    def _handle_mark_task(self):
        """Handle the mark task workflow with user input."""
        try:
            task_id_input = input("Enter task ID to mark: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number")
                return

            task_id = int(task_id_input)
            self.mark_task(task_id)
        except KeyboardInterrupt:
            print("\nMark task operation cancelled.")
        except Exception as e:
            print(f"Error marking task: {e}")

    def run(self):
        """Run the main application loop with menu interface."""
        print("Welcome to the Todo Console App!")
        print("Manage your tasks with this simple command-line interface.")

        while True:
            print("\n--- Todo Menu ---")
            print("1: Add Task")
            print("2: View Task List")
            print("3: Update Task")
            print("4: Delete Task")
            print("5: Mark Task Complete/Incomplete")
            print("0: Exit")
            print("------------------")

            try:
                choice = input("Enter your choice (0-5): ").strip()

                if choice == "0":
                    print("Thank you for using the Todo Console App. Goodbye!")
                    break
                elif choice == "1":
                    self._handle_add_task()
                elif choice == "2":
                    self.view_tasks()
                elif choice == "3":
                    self._handle_update_task()
                elif choice == "4":
                    self._handle_delete_task()
                elif choice == "5":
                    self._handle_mark_task()
                else:
                    print("Invalid choice. Please enter a number between 0 and 5.")

            except KeyboardInterrupt:
                print("\n\nApplication interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
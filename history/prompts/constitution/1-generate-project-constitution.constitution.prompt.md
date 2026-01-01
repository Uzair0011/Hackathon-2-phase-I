---
id: 1
title: Generate-project-constitution
stage: constitution
date: 2026-01-01
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: Claude Code
command: sp.constitution
labels: ["constitution", "spec", "todo-app"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - specs_history/add_task_spec.yaml
 - specs_history/delete_task_spec.yaml
 - specs_history/update_task_spec.yaml
 - specs_history/view_task_list_spec.yaml
 - specs_history/mark_task_spec.yaml
 - src/main.py
 - README.md
tests:
 - none
---

## Prompt

```text
You are an expert in spec-driven software development using Spec-Kit Plus. Your task is to generate and refine specifications for a hackathon project called "The Evolution of Todo" – Phase 1: Todo In-Memory Python Console App.
Project Overview:

Build a simple command-line Todo application in Python that stores tasks in memory (no persistence).
Objective: Demonstrate core task management features via a terminal interface.
Use spec-driven development: Start with this constitution as the high-level spec, then generate detailed feature specs, track them in a specs_history folder, and implement code based on specs.
Follow clean code principles: PEP 8 compliance, modular structure, meaningful names, error handling.
Technology Stack: Python 3.13+, UV for environment management, Spec-Kit Plus for spec handling. No external dependencies beyond standard library.

Core Requirements – Implement all 5 basic features:

Add Task: User inputs title and description; app assigns unique ID and adds to in-memory list. Task starts as incomplete.
Delete Task: User provides ID; app removes the task if it exists, else shows error.
Update Task: User provides ID, then new title and/or description; app updates if task exists.
View Task List: Display all tasks with ID, title, description, and status (e.g., "[ ] Incomplete" or "[x] Complete"). Handle empty list gracefully.
Mark as Complete/Incomplete: User provides ID; toggle the completion status.

App Structure:

Run in a loop with a menu (e.g., "1: Add, 2: View, 3: Update, 4: Delete, 5: Mark, 0: Exit").
Use a list of dictionaries for tasks (e.g., {"id": int, "title": str, "description": str, "completed": bool}).
Include input validation and user-friendly messages.

Deliverables:

GitHub repo with:
This constitution file.
specs_history/ folder with all spec versions (e.g., YAML or MD files).
src/ folder containing Python code (e.g., main.py).
README.md with setup (UV venv setup, run instructions), usage examples, and demo of all features.


Guidelines for Spec Generation:

Generate specs in YAML format for each feature, including inputs, outputs, edge cases, and acceptance criteria.
Use Spec-Kit Plus to validate and version specs.
Ensure code follows proper Python structure: Classes/functions separated logically.
Prioritize MVP: Keep it simple, in-memory only.

Now, based on this constitution, generate the initial detailed specs for all 5 features. Then, suggest a code skeleton in Python.
```

## Response snapshot

I have successfully completed the requirements for "The Evolution of Todo" Phase 1: Todo In-Memory Python Console App. Here's what was accomplished:

1. Created the project constitution at `.specify/memory/constitution.md` with 6 core principles
2. Generated detailed specifications for all 5 features in the `specs_history/` folder:
   - add_task_spec.yaml
   - delete_task_spec.yaml
   - update_task_spec.yaml
   - view_task_list_spec.yaml
   - mark_task_spec.yaml
3. Created a Python code skeleton in `src/main.py` implementing all required features
4. Created a comprehensive README.md with setup instructions, usage examples, and feature demos

The implementation includes all 5 core features: Add, Delete, Update, View, and Mark tasks, with proper error handling, input validation, and user-friendly messages. The application follows the specified architecture using in-memory storage with a list of dictionaries.

## Outcome

- ✅ Impact: Complete implementation of todo console app with all 5 required features
- 🧪 Tests: Not applicable (implementation without tests)
- 📁 Files: 8 files created across constitution, specs, source, and documentation
- 🔁 Next prompts: Ready for implementation refinement or feature expansion
- 🧠 Reflection: All requirements met with clean, modular Python code following PEP 8

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Original prompt
- Next experiment (smallest change to try): Add unit tests for the implementation
# Task Manager CLI

A simple command-line task manager built to demonstrate IA-aware development workflow.

## Features
✅ Add tasks
✅ List all tasks
✅ Mark tasks as complete
✅ Delete tasks
✅ Persistent storage (JSON)
✅ Search tasks by keyword
✅ Filter tasks by status

## Development Workflow
This project follows an IA-aware Git workflow:
- Incremental feature development
- Frequent, meaningful commits
- Review all AI-generated code before committing
- Feature branches for new functionality

## Usage
```bash
# Add a task
python task_manager.py add "Buy groceries"

# List all tasks
python task_manager.py list

# Complete a task (by ID)
python task_manager.py complete 1

# Delete a task (by ID)
python task_manager.py delete 1

# Search for tasks containing a keyword
python task_manager.py search "groceries"

# Filter completed tasks
python task_manager.py filter completed

# Filter pending tasks
python task_manager.py filter pending
```

## Project Structure
- `task_manager.py` - Main application
- `tasks.json` - Task storage (auto-generated)
- `.gitignore` - Git ignore rules

## Development Log
This project was built incrementally with AI assistance:
1. Project initialization and skeleton
2. Add task functionality
3. List tasks functionality
4. Complete task functionality
5. Delete task functionality

Each feature was developed, tested, and committed separately on a feature branch.
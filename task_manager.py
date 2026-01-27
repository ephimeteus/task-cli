#!/usr/bin/env python3
"""
Task Manager CLI - A simple command-line task manager
"""

import sys
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from JSON file"""
    if not os.path.exists(TASKS_FILE):
        return []
    
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks):
    """Save tasks to JSON file"""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    """Add a new task"""
    tasks = load_tasks()
    
    task = {
        "id": len(tasks) + 1,
        "description": description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    
    tasks.append(task)
    save_tasks(tasks)
    
    print(f"✓ Task added: {description} (ID: {task['id']})")

def list_tasks():
    """List all tasks"""
    tasks = load_tasks()
    
    if not tasks:
        print("No tasks yet! Add one with: python task_manager.py add '<description>'")
        return
    
    print("\n📋 Your Tasks:\n")
    for task in tasks:
        status = "✓" if task["completed"] else " "
        print(f"  [{status}] {task['id']}. {task['description']}")
    print()

def complete_task(task_id):
    """Mark a task as complete"""
    tasks = load_tasks()
    
    try:
        task_id = int(task_id)
    except ValueError:
        print("Error: Task ID must be a number")
        sys.exit(1)
    
    # Find the task
    task_found = False
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            task_found = True
            print(f"✓ Task completed: {task['description']}")
            break
    
    if not task_found:
        print(f"Error: Task with ID {task_id} not found")
        sys.exit(1)
    
    save_tasks(tasks)

def delete_task(task_id):
    """Delete a task"""
    tasks = load_tasks()
    
    try:
        task_id = int(task_id)
    except ValueError:
        print("Error: Task ID must be a number")
        sys.exit(1)
    
    # Find and remove the task
    initial_count = len(tasks)
    tasks = [task for task in tasks if task["id"] != task_id]
    
    if len(tasks) == initial_count:
        print(f"Error: Task with ID {task_id} not found")
        sys.exit(1)
    
    # Re-index remaining tasks
    for i, task in enumerate(tasks, 1):
        task["id"] = i
    
    save_tasks(tasks)
    print(f"✓ Task {task_id} deleted")

def main():
    """Main entry point for the task manager"""
    if len(sys.argv) < 2:
        print("Usage: python task_manager.py <command> [args]")
        print("Commands: add, list, complete, delete")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide a task description")
            sys.exit(1)
        description = " ".join(sys.argv[2:])
        add_task(description)
    elif command == "list":
        list_tasks()
    elif command == "complete":
        if len(sys.argv) < 3:
            print("Error: Please provide a task ID")
            sys.exit(1)
        complete_task(sys.argv[2])
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Please provide a task ID")
            sys.exit(1)
        delete_task(sys.argv[2])
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
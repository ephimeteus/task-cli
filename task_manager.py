#!/usr/bin/env python3
"""
Task Manager CLI - A simple command-line task manager
"""

import sys
import json
import os
from datetime import datetime
from colorama import Fore, Style, init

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
    
    print(f"{Fore.GREEN}✓ Task added: {description} (ID: {task['id']}){Style.RESET_ALL}")

def list_tasks():
    """List all tasks"""
    tasks = load_tasks()
    
    if not tasks:
        print(f"{Fore.YELLOW}No tasks yet! Add one with: python task_manager.py add '<description>'{Style.RESET_ALL}")
        return
    
    print(f"\n{Fore.BLUE}📋 Your Tasks:{Style.RESET_ALL}\n")
    for task in tasks:
        if task["completed"]:
            print(f"  {Fore.GREEN}[✓] {task['id']}. {task['description']}{Style.RESET_ALL}")
        else:
            print(f"  {Fore.YELLOW}[ ] {task['id']}. {task['description']}{Style.RESET_ALL}")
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
            print(f"{Fore.GREEN}✓ Task completed: {task['description']}{Style.RESET_ALL}")
            break
    
    if not task_found:
        print(f"{Fore.RED}Error: Task with ID {task_id} not found{Style.RESET_ALL}")
        sys.exit(1)
    
    save_tasks(tasks)

def delete_task(task_id):
    """Delete a task"""
    tasks = load_tasks()
    
    try:
        task_id = int(task_id)
    except ValueError:
        print(f"{Fore.RED}Error: Task ID must be a number{Style.RESET_ALL}")
        sys.exit(1)
    
    # Find and remove the task
    initial_count = len(tasks)
    tasks = [task for task in tasks if task["id"] != task_id]
    
    if len(tasks) == initial_count:
        print(f"{Fore.RED}Error: Task with ID {task_id} not found{Style.RESET_ALL}")
        sys.exit(1)
    
    # Re-index remaining tasks
    for i, task in enumerate(tasks, 1):
        task["id"] = i
    
    save_tasks(tasks)
    print(f"{Fore.GREEN}✓ Task {task_id} deleted{Style.RESET_ALL}")

def search_tasks(keyword):
    """Search tasks by keyword in description"""
    tasks = load_tasks()
    
    if not tasks:
        print("No tasks to search!")
        return
    
    # Case-insensitive search
    keyword_lower = keyword.lower()
    matching_tasks = [task for task in tasks if keyword_lower in task["description"].lower()]
    
    if not matching_tasks:
        print(f"\n{Fore.YELLOW}🔍 No tasks found matching '{keyword}'{Style.RESET_ALL}")
        return
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}🔍 Search results for '{keyword}':{Style.RESET_ALL}\n")
    for task in matching_tasks:
        if task["completed"]:
            status = f"{Fore.GREEN}✓{Style.RESET_ALL}"
            print(f"  [{status}] {Fore.GREEN}{task['id']}. {task['description']}{Style.RESET_ALL}")
        else:
            status = " "
            print(f"  [{status}] {task['id']}. {task['description']}")
    print()

def filter_tasks(status):
    """Filter tasks by completion status"""
    tasks = load_tasks()
    
    if not tasks:
        print("No tasks to filter!")
        return
    
    if status == "completed":
        filtered_tasks = [task for task in tasks if task["completed"]]
        title = "Completed Tasks"
        color = Fore.GREEN
    elif status == "pending":
        filtered_tasks = [task for task in tasks if not task["completed"]]
        title = "Pending Tasks"
        color = Fore.YELLOW
    else:
        print(f"{Fore.RED}Error: Invalid filter. Use 'completed' or 'pending'{Style.RESET_ALL}")
        sys.exit(1)
    
    if not filtered_tasks:
        print(f"\n{Fore.YELLOW}No {status} tasks found{Style.RESET_ALL}")
        return
    
    print(f"\n{color}{Style.BRIGHT}📋 {title}:{Style.RESET_ALL}\n")
    for task in filtered_tasks:
        if task["completed"]:
            status_icon = f"{Fore.GREEN}✓{Style.RESET_ALL}"
            print(f"  [{status_icon}] {Fore.GREEN}{task['id']}. {task['description']}{Style.RESET_ALL}")
        else:
            status_icon = " "
            print(f"  [{status_icon}] {task['id']}. {task['description']}")
    print()

def main():
    """Main entry point for the task manager"""
    if len(sys.argv) < 2:
        print("Usage: python task_manager.py <command> [args]")
        print("Commands: add, list, complete, delete, search, filter")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "add":
        if len(sys.argv) < 3:
            print(f"{Fore.RED}Error: Please provide a task description{Style.RESET_ALL}")
            sys.exit(1)
        description = " ".join(sys.argv[2:])
        add_task(description)
    elif command == "list":
        list_tasks()
    elif command == "complete":
        if len(sys.argv) < 3:
            print(f"{Fore.RED}Error: Please provide a task ID{Style.RESET_ALL}")
            sys.exit(1)
        complete_task(sys.argv[2])
    elif command == "delete":
        if len(sys.argv) < 3:
            print(f"{Fore.RED}Error: Please provide a task ID{Style.RESET_ALL}")
            sys.exit(1)
        delete_task(sys.argv[2])
    elif command == "search":
        if len(sys.argv) < 3:
            print(f"{Fore.RED}Error: Please provide a search keyword{Style.RESET_ALL}")
            sys.exit(1)
        keyword = " ".join(sys.argv[2:])
        search_tasks(keyword)
    elif command == "filter":
        if len(sys.argv) < 3:
            print(f"{Fore.RED}Error: Please specify filter type (completed or pending){Style.RESET_ALL}")
            sys.exit(1)
        filter_tasks(sys.argv[2])
    else:
        print(f"{Fore.RED}Unknown command: {command}{Style.RESET_ALL}")
        sys.exit(1)
if __name__ == "__main__":
    main()
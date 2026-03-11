#!/usr/bin/env python3
"""
OpenClaw Task Scheduler Skill
AI Task Scheduler Tool
"""

import json
import argparse
import os
from datetime import datetime
from typing import List, Dict


TASKS_FILE = "scheduler_tasks.json"


def load_tasks() -> List[Dict]:
    """Load tasks from file"""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []


def save_tasks(tasks: List[Dict]):
    """Save tasks to file"""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)


def add_task(name: str, command: str, schedule: str = None):
    """Add a new task"""
    tasks = load_tasks()
    
    task = {
        "name": name,
        "command": command,
        "schedule": schedule or "manual",
        "created": datetime.now().isoformat(),
        "last_run": None,
        "status": "pending"
    }
    
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{name}' added successfully")


def list_tasks():
    """List all tasks"""
    tasks = load_tasks()
    
    print("=" * 60)
    print("Scheduled Tasks")
    print("=" * 60)
    
    if not tasks:
        print("No tasks scheduled")
        return
    
    for i, task in enumerate(tasks, 1):
        print(f"\n{i}. {task['name']}")
        print(f"   Command: {task['command']}")
        print(f"   Schedule: {task['schedule']}")
        print(f"   Status: {task['status']}")
        print(f"   Created: {task['created']}")
        if task.get('last_run'):
            print(f"   Last Run: {task['last_run']}")


def run_task(name: str):
    """Run a specific task"""
    tasks = load_tasks()
    
    for task in tasks:
        if task['name'] == name:
            task['last_run'] = datetime.now().isoformat()
            task['status'] = 'running'
            save_tasks(tasks)
            
            print(f"Running task: {name}")
            print(f"Command: {task['command']}")
            print("Task executed (simulated)")
            
            task['status'] = 'completed'
            save_tasks(tasks)
            return
    
    print(f"Task '{name}' not found")


def delete_task(name: str):
    """Delete a task"""
    tasks = load_tasks()
    original_count = len(tasks)
    tasks = [t for t in tasks if t['name'] != name]
    
    if len(tasks) < original_count:
        save_tasks(tasks)
        print(f"Task '{name}' deleted")
    else:
        print(f"Task '{name}' not found")


def main():
    parser = argparse.ArgumentParser(description='OpenClaw Task Scheduler')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Add task
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('--name', '-n', required=True, help='Task name')
    add_parser.add_argument('--command', '-c', required=True, help='Command to run')
    add_parser.add_argument('--schedule', '-s', help='Cron schedule')
    
    # List tasks
    subparsers.add_parser('list', help='List all tasks')
    
    # Run task
    run_parser = subparsers.add_parser('run', help='Run a task')
    run_parser.add_argument('--name', '-n', required=True, help='Task name')
    
    # Delete task
    del_parser = subparsers.add_parser('delete', help='Delete a task')
    del_parser.add_argument('--name', '-n', required=True, help='Task name')
    
    args = parser.parse_args()
    
    if args.command == 'add':
        add_task(args.name, args.command, args.schedule)
    elif args.command == 'list':
        list_tasks()
    elif args.command == 'run':
        run_task(args.name)
    elif args.command == 'delete':
        delete_task(args.name)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()

"""Task management service with in-memory storage."""
from typing import Dict, List, Optional
from src.models.task import Task


# Module-level storage
tasks: Dict[int, Task] = {}
next_id: int = 1


def add_task(title: str, description: Optional[str] = None) -> Task:
    """
    Create a new task and add it to storage.

    Args:
        title: Task title (required, non-empty)
        description: Optional task description

    Returns:
        Task: The newly created task with auto-generated ID

    Raises:
        ValueError: If title is empty or invalid
    """
    global next_id

    # Create task with auto-incremented ID
    task = Task(
        id=next_id,
        title=title,
        description=description,
        is_completed=False
    )

    # Store task and increment ID
    tasks[next_id] = task
    next_id += 1

    return task


def get_all_tasks() -> List[Task]:
    """
    Retrieve all tasks from storage.

    Returns:
        List[Task]: List of all tasks, ordered by ID
    """
    return list(tasks.values())


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
    """
    Update an existing task's title and/or description.

    Args:
        task_id: ID of the task to update
        title: New title (if provided and non-empty)
        description: New description (if provided)

    Returns:
        Task: The updated task

    Raises:
        KeyError: If task_id does not exist
        ValueError: If title is empty string
    """
    # Validate task exists
    if task_id not in tasks:
        raise KeyError(f"Task with ID {task_id} not found")

    task = tasks[task_id]

    # Update title if provided
    if title is not None:
        if not title.strip():
            raise ValueError("Task title cannot be empty")
        task.title = title.strip()

    # Update description if provided
    if description is not None:
        task.description = description.strip() if description.strip() else None

    return task


def toggle_complete(task_id: int) -> Task:
    """
    Toggle the completion status of a task.

    Args:
        task_id: ID of the task to toggle

    Returns:
        Task: The updated task with toggled completion status

    Raises:
        KeyError: If task_id does not exist
    """
    # Validate task exists
    if task_id not in tasks:
        raise KeyError(f"Task with ID {task_id} not found")

    # Toggle completion status
    task = tasks[task_id]
    task.is_completed = not task.is_completed

    return task


def delete_task(task_id: int) -> bool:
    """
    Delete a task from storage.

    Args:
        task_id: ID of the task to delete

    Returns:
        bool: True if task was deleted successfully

    Raises:
        KeyError: If task_id does not exist
    """
    # Validate task exists
    if task_id not in tasks:
        raise KeyError(f"Task with ID {task_id} not found")

    # Delete task
    del tasks[task_id]

    return True

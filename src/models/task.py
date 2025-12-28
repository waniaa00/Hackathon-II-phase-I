"""Task data model for todo application."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique identifier (auto-assigned, immutable)
        title: Task title (required, non-empty)
        description: Optional task details
        is_completed: Completion status (default: False)
    """
    id: int
    title: str
    description: Optional[str] = None
    is_completed: bool = False

    def __post_init__(self):
        """Validate task data after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if self.id <= 0:
            raise ValueError("Task ID must be positive")

"""Task display utilities with Rich tables."""
from typing import List
from rich.table import Table
from src.models.task import Task
from src.ui.console import console, COLOR_COMPLETED, COLOR_PENDING


def render_task_table(tasks: List[Task]):
    """
    Render tasks in a Rich table format.

    Args:
        tasks: List of Task objects to display

    The table includes:
    - ID column (cyan)
    - Title column (white)
    - Description column (dim white)
    - Status column with symbols (✔ green for completed, ✖ yellow for pending)
    """
    # Create Rich table
    table = Table(title="[bold cyan]Task List[/bold cyan]", show_header=True, header_style="bold magenta")

    # Add columns
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Title", style="white")
    table.add_column("Description", style="dim white")
    table.add_column("Status", justify="center")

    # Add rows
    for task in tasks:
        # Determine status symbol and color
        if task.is_completed:
            status = f"[{COLOR_COMPLETED}]✔[/{COLOR_COMPLETED}]"
        else:
            status = f"[{COLOR_PENDING}]✖[/{COLOR_PENDING}]"

        # Add row
        table.add_row(
            str(task.id),
            task.title,
            task.description or "",
            status
        )

    # Render table
    console.print(table)

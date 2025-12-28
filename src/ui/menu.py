"""Menu rendering and navigation."""
from typing import Optional
from rich.panel import Panel
from src.ui.console import console, COLOR_ERROR, COLOR_SUCCESS, COLOR_INFO
from src.services.task_manager import add_task, get_all_tasks, update_task, toggle_complete, delete_task
from src.ui.task_display import render_task_table


def display_menu() -> int:
    """
    Display main menu and get user choice.

    Returns:
        int: User's menu selection (1-6)
    """
    console.print("\n" + "=" * 50)
    console.print("[bold cyan]Todo App - Main Menu[/bold cyan]")
    console.print("=" * 50)
    console.print("1. [green]Add Task[/green]")
    console.print("2. [cyan]View Tasks[/cyan]")
    console.print("3. [yellow]Update Task[/yellow]")
    console.print("4. [red]Delete Task[/red]")
    console.print("5. [magenta]Mark Task Complete/Pending[/magenta]")
    console.print("6. [bold red]Exit[/bold red]")
    console.print("=" * 50)

    while True:
        try:
            choice = int(console.input("[cyan]Select option (1-6): [/cyan]"))
            if 1 <= choice <= 6:
                return choice
            else:
                console.print(Panel(
                    "Please enter a number between 1 and 6",
                    title="Error",
                    style=COLOR_ERROR
                ))
        except ValueError:
            console.print(Panel(
                "Invalid input. Please enter a number.",
                title="Error",
                style=COLOR_ERROR
            ))
        except KeyboardInterrupt:
            console.print("\n[yellow]Exiting...[/yellow]")
            return 6  # Exit option


def handle_add_task():
    """
    Handle the Add Task workflow.

    Prompts user for title and description, validates input,
    creates task, and displays success/error feedback.
    """
    console.print("\n[bold cyan]Add New Task[/bold cyan]")

    while True:
        try:
            # Prompt for title
            title = console.input("[cyan]Enter task title: [/cyan]").strip()

            # Validate non-empty title
            if not title:
                console.print(Panel(
                    "Task title cannot be empty. Please try again.",
                    title="Error",
                    style=COLOR_ERROR
                ))
                continue

            # Prompt for description (optional)
            description = console.input("[cyan]Enter task description (optional): [/cyan]").strip()
            if not description:
                description = None

            # Create task
            task = add_task(title, description)

            # Display success panel
            console.print(Panel(
                f"Task created successfully with ID [bold]{task.id}[/bold]",
                title="Success",
                style=COLOR_SUCCESS
            ))
            break

        except ValueError as e:
            console.print(Panel(
                f"Invalid input: {e}",
                title="Error",
                style=COLOR_ERROR
            ))
        except KeyboardInterrupt:
            console.print("\n[yellow]Cancelled[/yellow]")
            break


def handle_view_tasks():
    """
    Handle the View Tasks workflow.

    Retrieves all tasks and displays them in a Rich table,
    or shows an empty state message if no tasks exist.
    """
    console.print("\n[bold cyan]View All Tasks[/bold cyan]\n")

    # Get all tasks
    tasks = get_all_tasks()

    # Check for empty state
    if not tasks:
        console.print(Panel(
            "No tasks yet. Add your first task to get started!",
            title="Info",
            style=COLOR_INFO
        ))
    else:
        # Render task table
        render_task_table(tasks)


def get_task_id_input() -> Optional[int]:
    """
    Helper to get and validate task ID from user input.

    Returns:
        Optional[int]: The task ID if valid, None if cancelled

    Handles:
        - Non-numeric input (ValueError)
        - KeyboardInterrupt (Ctrl+C)
    """
    while True:
        try:
            task_id_str = console.input("[cyan]Enter task ID: [/cyan]").strip()
            if not task_id_str:
                console.print(Panel(
                    "Task ID cannot be empty. Please try again.",
                    title="Error",
                    style=COLOR_ERROR
                ))
                continue

            task_id = int(task_id_str)
            if task_id <= 0:
                console.print(Panel(
                    "Task ID must be a positive number.",
                    title="Error",
                    style=COLOR_ERROR
                ))
                continue

            return task_id

        except ValueError:
            console.print(Panel(
                "Invalid input. Please enter a numeric task ID.",
                title="Error",
                style=COLOR_ERROR
            ))
        except KeyboardInterrupt:
            console.print("\n[yellow]Cancelled[/yellow]")
            return None


def handle_update_task():
    """
    Handle the Update Task workflow.

    Prompts for task ID, new title, and new description.
    Updates only the fields where user provides input.
    """
    console.print("\n[bold cyan]Update Task[/bold cyan]")

    # Get task ID
    task_id = get_task_id_input()
    if task_id is None:
        return

    try:
        # Prompt for new title (optional)
        console.print("[dim]Press Enter to keep current value[/dim]")
        new_title = console.input("[cyan]Enter new title (or press Enter to skip): [/cyan]").strip()
        new_title = new_title if new_title else None

        # Prompt for new description (optional)
        new_description = console.input("[cyan]Enter new description (or press Enter to skip): [/cyan]").strip()
        new_description = new_description if new_description else None

        # Check if any updates provided
        if new_title is None and new_description is None:
            console.print(Panel(
                "No changes provided. Task not updated.",
                title="Info",
                style=COLOR_INFO
            ))
            return

        # Update task
        updated_task = update_task(task_id, title=new_title, description=new_description)

        # Display success
        console.print(Panel(
            f"Task {task_id} updated successfully",
            title="Success",
            style=COLOR_SUCCESS
        ))

    except KeyError:
        console.print(Panel(
            f"Task with ID {task_id} not found",
            title="Error",
            style=COLOR_ERROR
        ))
    except ValueError as e:
        console.print(Panel(
            f"Invalid input: {e}",
            title="Error",
            style=COLOR_ERROR
        ))
    except KeyboardInterrupt:
        console.print("\n[yellow]Cancelled[/yellow]")


def handle_toggle_complete():
    """
    Handle the Toggle Complete workflow.

    Prompts for task ID and toggles its completion status.
    Displays success message with current status symbol.
    """
    console.print("\n[bold cyan]Toggle Task Completion[/bold cyan]")

    # Get task ID
    task_id = get_task_id_input()
    if task_id is None:
        return

    try:
        # Toggle completion
        updated_task = toggle_complete(task_id)

        # Determine status display
        if updated_task.is_completed:
            status_text = "[green]✔ Completed[/green]"
        else:
            status_text = "[yellow]✖ Pending[/yellow]"

        # Display success with status
        console.print(Panel(
            f"Task {task_id} is now: {status_text}",
            title="Success",
            style=COLOR_SUCCESS
        ))

    except KeyError:
        console.print(Panel(
            f"Task with ID {task_id} not found",
            title="Error",
            style=COLOR_ERROR
        ))
    except KeyboardInterrupt:
        console.print("\n[yellow]Cancelled[/yellow]")


def handle_delete_task():
    """
    Handle the Delete Task workflow.

    Prompts for task ID and permanently deletes the task.
    Displays confirmation message.
    """
    console.print("\n[bold cyan]Delete Task[/bold cyan]")

    # Get task ID
    task_id = get_task_id_input()
    if task_id is None:
        return

    try:
        # Delete task
        delete_task(task_id)

        # Display success (bold red as per spec)
        console.print(Panel(
            f"Task {task_id} deleted successfully",
            title="Deleted",
            style="bold red"
        ))

    except KeyError:
        console.print(Panel(
            f"Task with ID {task_id} not found",
            title="Error",
            style=COLOR_ERROR
        ))
    except KeyboardInterrupt:
        console.print("\n[yellow]Cancelled[/yellow]")

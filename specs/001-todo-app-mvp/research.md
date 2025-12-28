# Research: In-Memory Console Todo App with Rich UI

**Feature**: 001-todo-app-mvp
**Date**: 2025-12-28
**Purpose**: Document best practices and design decisions for UV, Rich, Python in-memory storage, and console application patterns.

## 1. Python UV Package Manager Setup

### Decision: Use UV for dependency management

**Rationale**:
- Constitutional requirement (Principle VIII: UV package manager mandatory)
- Modern Python packaging tool with fast dependency resolution
- Built-in virtual environment management
- Simpler than traditional pip + venv workflow

**Best Practices**:

```bash
# Initialize new Python project
uv init todo-app

# Add dependencies
uv add rich

# Run application
uv run src/main.py

# Project structure created by UV
# pyproject.toml - Project metadata and dependencies
# .python-version - Python version specification
```

**pyproject.toml Structure**:

```toml
[project]
name = "todo-app"
version = "0.1.0"
description = "In-memory console todo app with Rich UI"
requires-python = ">=3.10"
dependencies = [
    "rich>=13.0.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

**Alternatives Considered**:
- **pip + venv**: Traditional approach, more manual setup, slower resolution
  - Rejected: UV provides better DX and aligns with constitutional requirement
- **Poetry**: Feature-rich but heavier than needed for MVP
  - Rejected: Overkill for single-dependency project
- **Pipenv**: Deprecated in favor of modern tools
  - Rejected: UV is more actively maintained

---

## 2. Rich Library Best Practices

### Decision: Use Rich Console, Table, and Panel components

**Rationale**:
- Constitutional requirement (Principle III: Rich library for all output)
- Professional terminal styling with minimal code
- Cross-platform compatibility (Windows, macOS, Linux)
- Automatic terminal width detection and responsive rendering

**Rich Components Usage**:

### 2.1 Console Initialization

```python
from rich.console import Console

# Global console instance for consistent styling
console = Console()

# Basic output with colors
console.print("Success message", style="bold green")
console.print("Error message", style="bold red")
console.print("Pending task", style="yellow")
```

**Best Practice**: Create one global Console instance to avoid re-initialization overhead.

### 2.2 Table for Task Lists

```python
from rich.table import Table

def render_task_list(tasks):
    table = Table(title="Tasks", show_header=True, header_style="bold magenta")

    # Define columns
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Title", style="white")
    table.add_column("Status", justify="center")

    # Add rows
    for task in tasks:
        status_symbol = "✔" if task.is_completed else "✖"
        status_color = "green" if task.is_completed else "yellow"

        table.add_row(
            str(task.id),
            task.title,
            f"[{status_color}]{status_symbol}[/{status_color}]"
        )

    return table

# Usage
console.print(render_task_list(tasks))
```

**Best Practices**:
- Use `show_header=True` for column labels
- Right-justify numeric columns (IDs)
- Use color tags `[green]text[/green]` for inline styling
- Auto-sizing handles terminal width automatically

### 2.3 Panel for Messages

```python
from rich.panel import Panel

# Success message
console.print(Panel("Task added successfully! ID: 1", title="Success", style="green"))

# Error message
console.print(Panel("Invalid task ID. Please try again.", title="Error", style="bold red"))

# Info message
console.print(Panel("No tasks yet. Add your first task!", title="Info", style="blue"))
```

**Best Practices**:
- Use Panels for important messages (success, errors, warnings)
- Title parameter for message category
- Style parameter for color coding (green=success, red=error, yellow=warning)

### 2.4 Color Scheme (from spec requirements)

| Message Type | Color | Component | Usage |
|--------------|-------|-----------|-------|
| Success | Green | Panel, styled text | Task added, updated, deleted, completed |
| Error | Red | Panel | Invalid input, task not found |
| Warning/Pending | Yellow | Table row, styled text | Pending tasks, cautionary messages |
| Completed | Green | Table row | Completed tasks |
| Info | Blue/Cyan | Panel, table headers | Informational messages |

**Alternatives Considered**:
- **colorama**: Lower-level color library, more manual
  - Rejected: Rich provides higher-level abstractions
- **termcolor**: Simple coloring but no tables/panels
  - Rejected: Insufficient for rich UX requirements
- **Plain print()**: No styling
  - Rejected: Violates constitutional principle III

---

## 3. In-Memory Data Structure Selection

### Decision: Use Dictionary for task storage with integer keys

**Rationale**:
- O(1) lookup for update/delete/toggle operations by ID
- Efficient for up to 1000 tasks (spec scale requirement)
- Simple key-value mapping (ID → Task)
- Easy iteration for view_all operation

**Implementation Pattern**:

```python
from dataclasses import dataclass
from typing import Dict, Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str]
    is_completed: bool = False

# In-memory storage
tasks: Dict[int, Task] = {}
next_id: int = 1  # Auto-increment counter

# CRUD operations
def add_task(title: str, description: Optional[str] = None) -> Task:
    global next_id
    task = Task(id=next_id, title=title, description=description)
    tasks[next_id] = task
    next_id += 1
    return task

def get_all_tasks() -> list[Task]:
    return list(tasks.values())

def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
    if task_id not in tasks:
        return False
    if title is not None:
        tasks[task_id].title = title
    if description is not None:
        tasks[task_id].description = description
    return True

def delete_task(task_id: int) -> bool:
    if task_id not in tasks:
        return False
    del tasks[task_id]
    return True

def toggle_complete(task_id: int) -> bool:
    if task_id not in tasks:
        return False
    tasks[task_id].is_completed = not tasks[task_id].is_completed
    return True
```

**Performance Analysis**:
- Lookup (get by ID): O(1)
- Insert (add task): O(1)
- Update (modify task): O(1)
- Delete (remove task): O(1)
- View all: O(n) for iteration
- Memory: ~200 bytes per task × 1000 = ~200KB (well under 100MB constraint)

**Alternatives Considered**:
- **List storage**: Sequential access, O(n) lookup
  - Rejected: Inefficient for ID-based operations (update, delete, toggle)
  - Would require linear search for every non-view operation
- **SQLite in-memory**: Adds dependency, overkill for simple CRUD
  - Rejected: Violates constitutional principle VIII (no extra dependencies)
- **OrderedDict**: Preserves insertion order
  - Rejected: Python 3.7+ dicts maintain insertion order natively

### Decision: Use Python dataclass for Task model

**Rationale**:
- Type safety with type hints
- Automatic `__init__`, `__repr__`, `__eq__` methods
- Immutability option with `frozen=True` for fields
- Clean, readable syntax
- Part of Python standard library (no extra dependency)

**Dataclass Features Used**:

```python
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    is_completed: bool = False

    def __post_init__(self):
        # Validation after initialization
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty")
```

**Alternatives Considered**:
- **NamedTuple**: Immutable but conflicts with update operations
  - Rejected: Tasks need to be mutable for update/toggle operations
- **Dict**: Flexible but no type safety
  - Rejected: Prone to typos, no IDE autocomplete, harder to maintain
- **Class with manual `__init__`**: More boilerplate
  - Rejected: Dataclass provides same functionality with less code

---

## 4. Console Input Validation Patterns

### Decision: Try-except blocks with re-prompting on errors

**Rationale**:
- Constitutional principle VII: Graceful error handling, no crashes
- User-friendly error messages with Rich styling
- Application continues running after errors

**Input Validation Pattern**:

```python
def get_task_id() -> int:
    """Get and validate task ID from user input."""
    while True:
        try:
            task_id_input = console.input("[cyan]Enter task ID: [/cyan]")
            task_id = int(task_id_input)
            if task_id <= 0:
                console.print(Panel("Task ID must be positive", title="Error", style="bold red"))
                continue
            return task_id
        except ValueError:
            console.print(Panel("Invalid input. Please enter a number.", title="Error", style="bold red"))
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled[/yellow]")
            return None

def get_non_empty_string(prompt: str) -> str:
    """Get non-empty string from user input."""
    while True:
        try:
            value = console.input(f"[cyan]{prompt}: [/cyan]").strip()
            if not value:
                console.print(Panel("This field cannot be empty", title="Error", style="bold red"))
                continue
            return value
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled[/yellow]")
            return None
```

**Error Handling Strategy**:
1. **Type validation**: Catch `ValueError` for int conversion
2. **Range validation**: Check positive numbers, valid menu options
3. **Empty string validation**: Check for empty/whitespace-only input
4. **Graceful exit**: Catch `KeyboardInterrupt` (Ctrl+C) and return to menu

**Menu Loop Pattern**:

```python
def main():
    console.print(Panel("Todo App - Data will be lost on exit", title="Warning", style="yellow"))

    while True:
        try:
            choice = display_menu()

            if choice == 1:
                handle_add_task()
            elif choice == 2:
                handle_view_tasks()
            elif choice == 3:
                handle_update_task()
            elif choice == 4:
                handle_delete_task()
            elif choice == 5:
                handle_toggle_complete()
            elif choice == 6:
                console.print("[green]Goodbye![/green]")
                break

        except KeyboardInterrupt:
            console.print("\n[yellow]Exiting...[/yellow]")
            break
        except Exception as e:
            console.print(Panel(f"Unexpected error: {e}", title="Error", style="bold red"))
```

**Best Practices**:
- Specific exception handling (ValueError, KeyboardInterrupt)
- Generic Exception as fallback to prevent crashes
- Re-prompt on validation failures (don't exit to menu)
- Visual feedback with Rich Panels for all errors

**Alternatives Considered**:
- **Assert statements**: Not recommended for user input validation
  - Rejected: Can be disabled with Python -O flag, not user-friendly
- **Custom validation functions returning bool**: More verbose
  - Rejected: Try-except is more Pythonic for input validation

---

## 5. Cross-Platform Terminal Compatibility

### Decision: Rely on Rich's built-in cross-platform support

**Rationale**:
- Rich automatically handles terminal capability detection
- Unicode symbol support (✔, ✖) works on modern terminals
- Graceful degradation on limited terminals
- No platform-specific code required

**Terminal Compatibility Matrix**:

| Terminal | Windows | macOS | Linux | Unicode | Colors | Tables |
|----------|---------|-------|-------|---------|--------|--------|
| Windows Terminal | ✅ | N/A | N/A | ✅ | ✅ | ✅ |
| iTerm2 | N/A | ✅ | N/A | ✅ | ✅ | ✅ |
| GNOME Terminal | N/A | N/A | ✅ | ✅ | ✅ | ✅ |
| macOS Terminal | N/A | ✅ | N/A | ✅ | ✅ | ✅ |
| CMD (legacy) | ⚠️ | N/A | N/A | ⚠️ | Limited | ⚠️ |
| PowerShell | ✅ | N/A | N/A | ✅ | ✅ | ✅ |

**Recommendations**:
- **Minimum**: Windows Terminal (Windows 10+), iTerm2/Terminal.app (macOS), GNOME Terminal (Linux)
- **Not recommended**: Legacy CMD on Windows (use PowerShell or Windows Terminal)
- **Fallback**: Rich handles degradation automatically

**Terminal Width Handling**:

```python
# Rich automatically detects terminal width
console = Console()  # Auto-detects width

# Manual override if needed (not recommended)
console = Console(width=80)

# Tables auto-size to fit terminal
table = Table()  # Will adjust to console width
```

**Unicode Symbol Fallbacks**:
- Rich provides automatic fallback for terminals without Unicode support
- Symbols (✔, ✖) degrade to ASCII (√, x) on limited terminals
- No application code changes required

**Best Practices**:
- Use Rich Console for all output (handles platform differences)
- Test on target platforms during implementation
- Document minimum terminal requirements in quickstart.md
- No need for platform detection code (Rich handles it)

**Alternatives Considered**:
- **Platform-specific rendering**: Detect OS and adjust output
  - Rejected: Rich handles this automatically
- **ASCII-only mode**: No colors or symbols
  - Rejected: Defeats purpose of Rich library, violates constitutional UX requirement

---

## 6. ID Generation Strategy

### Decision: Simple counter starting at 1, incremented on each add

**Rationale**:
- Deterministic (constitutional principle V)
- Human-readable and predictable
- No threading concerns (single-user, single-session)
- Survives task deletions (IDs not reused)

**Implementation**:

```python
# Module-level state
next_id: int = 1
tasks: Dict[int, Task] = {}

def add_task(title: str, description: Optional[str] = None) -> Task:
    global next_id
    task = Task(id=next_id, title=title, description=description)
    tasks[next_id] = task
    next_id += 1  # Increment for next task
    return task
```

**Properties**:
- **Uniqueness**: Guaranteed by auto-increment
- **Immutability**: IDs never change after assignment
- **Predictability**: User can guess next ID (1, 2, 3, ...)
- **No reuse**: Deleted task IDs are not recycled
- **Thread-safety**: Not applicable (single-threaded console app)

**ID Exhaustion Analysis**:
- Python int has no practical limit (arbitrary precision)
- At 1000 tasks per session (practical limit), no exhaustion risk
- Even at 1 million tasks, int can handle it

**Alternatives Considered**:
- **UUID**: Universally unique but not human-readable
  - Rejected: Overkill for single-session app, user-unfriendly IDs
- **Reuse deleted IDs**: Track gaps in ID sequence
  - Rejected: Non-deterministic, confusing for users
- **Hash-based IDs**: Hash of title + timestamp
  - Rejected: Collisions possible, not sequential

---

## 7. Menu Navigation Design

### Decision: Numbered menu with while-loop and switch-case logic

**Rationale**:
- Clear, explicit options (constitutional principle IX)
- Standard console app pattern
- Easy to navigate with number input
- Rich formatting for visual hierarchy

**Menu Structure**:

```python
def display_menu() -> int:
    """Display main menu and get user choice."""
    console.print("\n" + "="*50)
    console.print("[bold cyan]Todo App - Main Menu[/bold cyan]")
    console.print("="*50)
    console.print("1. [green]Add Task[/green]")
    console.print("2. [cyan]View Tasks[/cyan]")
    console.print("3. [yellow]Update Task[/yellow]")
    console.print("4. [red]Delete Task[/red]")
    console.print("5. [magenta]Mark Task Complete/Pending[/magenta]")
    console.print("6. [bold red]Exit[/bold red]")
    console.print("="*50)

    while True:
        try:
            choice = int(console.input("[cyan]Select option (1-6): [/cyan]"))
            if 1 <= choice <= 6:
                return choice
            else:
                console.print(Panel("Please enter a number between 1 and 6", title="Error", style="bold red"))
        except ValueError:
            console.print(Panel("Invalid input. Please enter a number.", title="Error", style="bold red"))
        except KeyboardInterrupt:
            console.print("\n[yellow]Exiting...[/yellow]")
            return 6  # Exit option
```

**Best Practices**:
- Visual separators (=====) for menu boundaries
- Color coding by operation type (green=add, red=delete, etc.)
- Range validation (1-6)
- Re-prompt on invalid input (don't return to main loop)
- Ctrl+C handling (treat as exit)

**Alternatives Considered**:
- **Command-line arguments**: `todo add "Task title"`
  - Rejected: Spec requires interactive menu, not CLI arguments
- **Interactive prompts** (e.g., click, prompt_toolkit): More complex libraries
  - Rejected: Rich + input() sufficient, fewer dependencies
- **Single-letter commands** (a/v/u/d/m/e): Less explicit
  - Rejected: Numbers are clearer for console beginners

---

## Summary of Design Decisions

| Decision Area | Choice | Rationale | Alternative Rejected |
|---------------|--------|-----------|---------------------|
| Package Manager | UV | Constitutional requirement, modern tooling | pip+venv (slower), Poetry (overkill) |
| Terminal Styling | Rich (Console, Table, Panel) | Constitutional requirement, full-featured | colorama (lower-level), termcolor (limited) |
| Data Storage | Dict[int, Task] | O(1) lookup, efficient for ID-based ops | List (O(n) lookup), SQLite (extra dependency) |
| Task Model | Dataclass | Type safety, clean syntax, stdlib | Dict (no types), NamedTuple (immutable) |
| Input Validation | Try-except with re-prompting | Graceful errors, keeps app running | Assert (not user-friendly), bool returns (verbose) |
| ID Generation | Auto-increment counter | Deterministic, human-readable | UUID (not readable), reuse IDs (confusing) |
| Menu System | Numbered options with while-loop | Clear, explicit, standard pattern | CLI args (not interactive), letter commands (less clear) |
| Platform Compat | Rich built-in handling | Automatic, no custom code | Platform detection (unnecessary) |

All decisions align with constitutional principles and spec requirements. No violations or complexity justifications needed.

---

## Next Steps

This research document provides the foundation for Phase 1 design artifacts:
1. **data-model.md**: Task entity and storage implementation details
2. **contracts/cli-interface.md**: Console interaction specifications
3. **quickstart.md**: Installation and usage guide referencing UV and Rich setup

Proceed to Phase 1 with confidence that all technical unknowns are resolved.

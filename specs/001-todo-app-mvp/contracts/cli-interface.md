# CLI Interface Contract: In-Memory Console Todo App

**Feature**: 001-todo-app-mvp
**Date**: 2025-12-28
**Prerequisites**: [spec.md](../spec.md), [data-model.md](../data-model.md)

## Overview

This document specifies the console-based user interface contract for the todo application, including menu structure, input/output formats, Rich styling requirements, and error handling patterns.

## Application Entry Point

### Startup Sequence

```
[Application Launch]
    ↓
[Display Warning Panel]
    ↓
[Display Main Menu]
    ↓
[Wait for User Input]
```

### Startup Warning (Required)

**Purpose**: Inform users that data will be lost on exit (constitutional requirement II: In-Memory State)

**Format**: Rich Panel with yellow style

```
┌── Warning ─────────────────────────────────────────────┐
│ Todo App - All data will be lost when you exit        │
│ This is an in-memory application with no persistence  │
└────────────────────────────────────────────────────────┘
```

**Implementation**:
```python
console.print(Panel(
    "Todo App - All data will be lost when you exit\nThis is an in-memory application with no persistence",
    title="Warning",
    style="yellow"
))
```

---

## Main Menu Contract

### Menu Display

**Purpose**: Present all available operations with clear visual hierarchy

**Format**: Rich-formatted numbered list with color coding

```
==================================================
Todo App - Main Menu
==================================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Pending
6. Exit
==================================================
Select option (1-6):
```

**Rich Styling**:
- Title: `[bold cyan]Todo App - Main Menu[/bold cyan]`
- Option 1 (Add): `[green]Add Task[/green]`
- Option 2 (View): `[cyan]View Tasks[/cyan]`
- Option 3 (Update): `[yellow]Update Task[/yellow]`
- Option 4 (Delete): `[red]Delete Task[/red]`
- Option 5 (Toggle): `[magenta]Mark Task Complete/Pending[/magenta]`
- Option 6 (Exit): `[bold red]Exit[/bold red]`
- Prompt: `[cyan]Select option (1-6): [/cyan]`

### Menu Input Validation

| Input | Validation | Response |
|-------|------------|----------|
| Valid (1-6) | Accept | Execute corresponding operation |
| Out of range (0, 7, etc.) | Reject | Red error panel, re-prompt |
| Non-numeric (abc, etc.) | Reject | Red error panel, re-prompt |
| Empty (just Enter) | Reject | Red error panel, re-prompt |
| Ctrl+C | Catch | Exit gracefully |

**Error Message** (invalid input):
```
┌── Error ───────────────────────────────────────┐
│ Please enter a number between 1 and 6         │
└────────────────────────────────────────────────┘
```

### Menu Navigation Flow

```
[Main Menu] → [User Selection] → [Operation] → [Result Display] → [Return to Main Menu]
                                      ↓
                                   [Error?]
                                      ↓
                              [Error Panel] → [Return to Main Menu]
```

**Loop Behavior**:
- Menu displayed continuously until user selects Exit (6)
- After each operation, return to menu
- Errors do not exit application (constitutional principle VII)
- Ctrl+C at menu triggers graceful exit

---

## Operation 1: Add Task

### User Story Reference
- Spec User Story 1 (P1): Add and View Tasks

### Input Flow

```
[Add Task Selected]
    ↓
[Prompt for Title] → [Validate Non-Empty]
    ↓                       ↓
[Prompt for Description]  [Error Panel] → [Re-prompt Title]
    ↓
[Create Task]
    ↓
[Display Success Panel]
    ↓
[Return to Menu]
```

### Input Prompts

**Title Prompt**:
```
Enter task title: _
```
**Styling**: `[cyan]Enter task title: [/cyan]`

**Description Prompt**:
```
Enter task description (optional, press Enter to skip): _
```
**Styling**: `[cyan]Enter task description (optional, press Enter to skip): [/cyan]`

### Input Validation

| Field | Validation | Error Message |
|-------|------------|---------------|
| Title | Non-empty, non-whitespace-only | "Task title cannot be empty" |
| Description | Any value or empty | No validation |

**Title Validation Error**:
```
┌── Error ───────────────────────────────────────┐
│ Task title cannot be empty                     │
│ Please provide a valid title.                  │
└────────────────────────────────────────────────┘
```

### Success Output

**Format**: Rich Panel with green style, highlighted task ID

```
┌── Success ─────────────────────────────────────┐
│ Task added successfully!                       │
│ Task ID: 1                                     │
│ Title: Buy groceries                           │
└────────────────────────────────────────────────┘
```

**Implementation**:
```python
console.print(Panel(
    f"Task added successfully!\nTask ID: [bold]{task.id}[/bold]\nTitle: {task.title}",
    title="Success",
    style="green"
))
```

### Edge Cases

| Scenario | Behavior | Output |
|----------|----------|--------|
| Empty title | Reject | Red error panel, re-prompt |
| Whitespace-only title | Reject | Red error panel, re-prompt |
| Long title (500+ chars) | Accept | Success panel (may truncate in table view) |
| Special characters in title | Accept | Success panel |
| Empty description | Accept | Task created with description=None |
| Ctrl+C during input | Cancel | Yellow "Operation cancelled", return to menu |

---

## Operation 2: View Tasks

### User Story Reference
- Spec User Story 1 (P1): Add and View Tasks

### Input Flow

```
[View Tasks Selected]
    ↓
[Check if tasks exist]
    ↓
┌──────┴──────┐
│             │
[Has Tasks]  [Empty]
    ↓           ↓
[Display    [Display
 Table]      Info Panel]
    ↓           ↓
[Return to Menu]
```

### Output: Task Table

**Format**: Rich Table with bordered style

```
┌──────────────────────── Tasks ────────────────────────┐
│  ID │ Title                       │ Status             │
├─────┼─────────────────────────────┼────────────────────┤
│   1 │ Buy groceries               │ ✖                  │
│   2 │ Write documentation         │ ✔                  │
│   3 │ Review pull requests        │ ✖                  │
└─────┴─────────────────────────────┴────────────────────┘
```

**Table Specifications**:
- **Title**: "Tasks" (magenta, bold)
- **Columns**:
  - ID: Right-justified, cyan color
  - Title: Left-justified, white color
  - Status: Center-justified, color-coded
- **Borders**: Yes (Rich default bordered style)
- **Header**: Bold magenta

**Status Column Styling**:
| Status | Symbol | Color | Rich Format |
|--------|--------|-------|-------------|
| Pending | ✖ | Yellow | `[yellow]✖[/yellow]` |
| Completed | ✔ | Green | `[green]✔[/green]` |

**Implementation**:
```python
table = Table(title="Tasks", show_header=True, header_style="bold magenta")

table.add_column("ID", style="cyan", justify="right")
table.add_column("Title", style="white")
table.add_column("Status", justify="center")

for task in tasks:
    status_symbol = "✔" if task.is_completed else "✖"
    status_color = "green" if task.is_completed else "yellow"

    table.add_row(
        str(task.id),
        task.title,
        f"[{status_color}]{status_symbol}[/{status_color}]"
    )

console.print(table)
```

### Output: Empty State

**Format**: Rich Panel with blue info style

```
┌── Info ────────────────────────────────────────┐
│ No tasks yet. Add your first task!             │
└────────────────────────────────────────────────┘
```

**Implementation**:
```python
if not tasks:
    console.print(Panel(
        "No tasks yet. Add your first task!",
        title="Info",
        style="blue"
    ))
```

### Edge Cases

| Scenario | Behavior | Output |
|----------|----------|--------|
| Zero tasks | Display info panel | "No tasks yet" message |
| One task | Display table with 1 row | Standard table |
| 100+ tasks | Display full table | Rich handles scrolling/wrapping |
| Long task title (>50 chars) | Wrap or truncate | Table auto-sizes to terminal width |
| Terminal width < 60 chars | Compressed table | Rich handles responsive layout |

---

## Operation 3: Update Task

### User Story Reference
- Spec User Story 2 (P2): Update Task Details

### Input Flow

```
[Update Task Selected]
    ↓
[Prompt for Task ID] → [Validate ID Exists]
    ↓                       ↓
[Prompt for New Title]   [Error Panel] → [Return to Menu]
    ↓
[Prompt for New Description]
    ↓
[Update Task]
    ↓
[Display Success Panel]
    ↓
[Return to Menu]
```

### Input Prompts

**Task ID Prompt**:
```
Enter task ID to update: _
```
**Styling**: `[cyan]Enter task ID to update: [/cyan]`

**Title Prompt**:
```
Enter new title (or press Enter to keep current): _
```
**Styling**: `[cyan]Enter new title (or press Enter to keep current): [/cyan]`

**Description Prompt**:
```
Enter new description (or press Enter to keep current): _
```
**Styling**: `[cyan]Enter new description (or press Enter to keep current): [/cyan]`

### Input Validation

| Field | Validation | Error Message |
|-------|------------|---------------|
| Task ID | Must exist in storage | "Task not found. Please check the ID." |
| Task ID | Must be numeric | "Invalid input. Please enter a number." |
| Task ID | Must be positive | "Task ID must be positive" |
| New Title | If provided, must be non-empty | "Title cannot be empty" |
| New Description | Any value | No validation |

**Task Not Found Error**:
```
┌── Error ───────────────────────────────────────┐
│ Task not found. Please check the ID.          │
└────────────────────────────────────────────────┘
```

### Success Output

**Format**: Rich Panel with green style

```
┌── Success ─────────────────────────────────────┐
│ Task updated successfully!                     │
│ Task ID: 1                                     │
└────────────────────────────────────────────────┘
```

### Edge Cases

| Scenario | Behavior | Output |
|----------|----------|--------|
| Invalid task ID | Error | Red error panel, return to menu |
| Empty title (keep current) | Accept | Title unchanged |
| Empty description (keep current) | Accept | Description unchanged |
| Both fields empty | Accept | No changes made, success panel |
| Non-numeric ID | Error | Red error panel, re-prompt |
| Negative ID | Error | Red error panel, re-prompt |
| Update completed task | Accept | Title/description updated, status preserved |
| Ctrl+C during input | Cancel | Yellow "Operation cancelled", return to menu |

---

## Operation 4: Delete Task

### User Story Reference
- Spec User Story 4 (P4): Delete Tasks

### Input Flow

```
[Delete Task Selected]
    ↓
[Prompt for Task ID] → [Validate ID Exists]
    ↓                       ↓
[Delete Task]            [Error Panel] → [Return to Menu]
    ↓
[Display Confirmation]
    ↓
[Return to Menu]
```

### Input Prompts

**Task ID Prompt**:
```
Enter task ID to delete: _
```
**Styling**: `[cyan]Enter task ID to delete: [/cyan]`

### Input Validation

| Field | Validation | Error Message |
|-------|------------|---------------|
| Task ID | Must exist in storage | "Task not found. Please check the ID." |
| Task ID | Must be numeric | "Invalid input. Please enter a number." |
| Task ID | Must be positive | "Task ID must be positive" |

### Success Output

**Format**: Rich Panel with bold red style (emphasis on destructive action)

```
┌── Deleted ─────────────────────────────────────┐
│ Task deleted successfully!                     │
│ Task ID: 1                                     │
└────────────────────────────────────────────────┘
```

**Styling**: Bold red to emphasize irreversible action

**Implementation**:
```python
console.print(Panel(
    f"Task deleted successfully!\nTask ID: [bold]{task_id}[/bold]",
    title="Deleted",
    style="bold red"
))
```

### Edge Cases

| Scenario | Behavior | Output |
|----------|----------|--------|
| Invalid task ID | Error | Red error panel, return to menu |
| Non-numeric ID | Error | Red error panel, re-prompt |
| Negative ID | Error | Red error panel, re-prompt |
| Delete last remaining task | Accept | Task deleted, empty state on next view |
| Delete then attempt operations on same ID | Error | "Task not found" on subsequent operations |
| Ctrl+C during input | Cancel | Yellow "Operation cancelled", return to menu |

**Note**: No confirmation prompt before deletion per spec (immediate deletion). Confirmation is shown *after* deletion via bold red panel.

---

## Operation 5: Mark Task Complete/Pending

### User Story Reference
- Spec User Story 3 (P3): Mark Task Completion

### Input Flow

```
[Mark Complete Selected]
    ↓
[Prompt for Task ID] → [Validate ID Exists]
    ↓                       ↓
[Toggle is_completed]    [Error Panel] → [Return to Menu]
    ↓
[Display Success Panel]
    ↓
[Return to Menu]
```

### Input Prompts

**Task ID Prompt**:
```
Enter task ID to toggle completion: _
```
**Styling**: `[cyan]Enter task ID to toggle completion: [/cyan]`

### Input Validation

| Field | Validation | Error Message |
|-------|------------|---------------|
| Task ID | Must exist in storage | "Task not found. Please check the ID." |
| Task ID | Must be numeric | "Invalid input. Please enter a number." |
| Task ID | Must be positive | "Task ID must be positive" |

### Success Output

**Format**: Rich Panel with green style, indicating new status

```
┌── Success ─────────────────────────────────────┐
│ Task status updated!                           │
│ Task ID: 1                                     │
│ New status: ✔ Completed                        │
└────────────────────────────────────────────────┘
```

**Status Display**:
- If toggled to completed: `✔ Completed` (green)
- If toggled to pending: `✖ Pending` (yellow)

**Implementation**:
```python
status_text = "✔ Completed" if task.is_completed else "✖ Pending"
status_color = "green" if task.is_completed else "yellow"

console.print(Panel(
    f"Task status updated!\nTask ID: [bold]{task_id}[/bold]\nNew status: [{status_color}]{status_text}[/{status_color}]",
    title="Success",
    style="green"
))
```

### Edge Cases

| Scenario | Behavior | Output |
|----------|----------|--------|
| Invalid task ID | Error | Red error panel, return to menu |
| Toggle pending → completed | Accept | Success panel, "✔ Completed" |
| Toggle completed → pending | Accept | Success panel, "✖ Pending" |
| Multiple toggles on same task | Accept | Each toggle flips status |
| Non-numeric ID | Error | Red error panel, re-prompt |
| Ctrl+C during input | Cancel | Yellow "Operation cancelled", return to menu |

---

## Operation 6: Exit

### User Story Reference
- Spec User Story 5 (P1): Navigate Application Menu

### Flow

```
[Exit Selected]
    ↓
[Display Goodbye Message]
    ↓
[Terminate Application]
```

### Output

**Format**: Green styled text

```
Goodbye! All data has been lost (in-memory only).
```

**Styling**: `[green]Goodbye! All data has been lost (in-memory only).[/green]`

**Implementation**:
```python
console.print("[green]Goodbye! All data has been lost (in-memory only).[/green]")
sys.exit(0)
```

### Edge Cases

| Scenario | Behavior | Output |
|----------|----------|--------|
| Exit with tasks in progress | Accept | All data lost, goodbye message |
| Exit with empty task list | Accept | Goodbye message |
| Ctrl+C at any point | Equivalent to Exit | Goodbye message |

---

## Error Handling Patterns

### Global Error Handling

All operations MUST handle errors gracefully per constitutional principle VII:

1. **Invalid Input**: Red error panel, re-prompt or return to menu
2. **Task Not Found**: Red error panel, return to menu
3. **Keyboard Interrupt (Ctrl+C)**: Yellow cancellation message, return to menu or exit
4. **Unexpected Errors**: Red error panel with exception message, return to menu

### Error Panel Format

**Standard Error**:
```
┌── Error ───────────────────────────────────────┐
│ [Specific error message here]                  │
└────────────────────────────────────────────────┘
```

**Cancellation (Ctrl+C)**:
```
Operation cancelled
```
**Styling**: `[yellow]Operation cancelled[/yellow]`

### Error Categories

| Error Type | Panel Style | Return Behavior | Re-prompt |
|------------|-------------|-----------------|-----------|
| Invalid Input | Red | Re-prompt | Yes |
| Task Not Found | Red | Return to menu | No |
| Empty Title | Red | Re-prompt | Yes |
| Keyboard Interrupt | Yellow | Return to menu | No |
| Unexpected Error | Red | Return to menu | No |

---

## Rich Styling Reference

### Color Scheme Summary

| Element | Color | Rich Style | Usage |
|---------|-------|------------|-------|
| Success messages | Green | `style="green"` | Task added, updated, deleted, toggled |
| Error messages | Red | `style="bold red"` | Invalid input, task not found |
| Warning messages | Yellow | `style="yellow"` | Startup warning, cancellations |
| Info messages | Blue | `style="blue"` | Empty task list |
| Menu title | Cyan | `[bold cyan]` | Main menu header |
| Prompts | Cyan | `[cyan]` | All user input prompts |
| Pending tasks | Yellow | `[yellow]` | ✖ symbol and row color |
| Completed tasks | Green | `[green]` | ✔ symbol and row color |
| Delete confirmation | Bold Red | `style="bold red"` | Deletion confirmed panel |
| Table headers | Magenta | `header_style="bold magenta"` | Table column headers |

### Component Usage

| Component | Purpose | Example |
|-----------|---------|---------|
| `Console` | Global output handler | `console.print()` |
| `Panel` | Boxed messages (success, error, info) | Success/error feedback |
| `Table` | Task list display | View tasks operation |
| `styled text` | Inline color/formatting | Menu options, prompts |

---

## Cross-Platform Compatibility

### Terminal Requirements

**Minimum**:
- Width: 60 characters
- Height: 20 lines
- Unicode support: Yes (for ✔, ✖ symbols)
- Color support: 8+ colors

**Recommended Terminals**:
- Windows: Windows Terminal, PowerShell
- macOS: iTerm2, Terminal.app
- Linux: GNOME Terminal, Konsole, xterm

**Not Recommended**:
- Windows CMD (legacy): Limited Unicode support
- Very old terminals: May not support Rich rendering

### Fallback Behavior

Rich automatically handles:
- Terminal width detection (tables auto-size)
- Unicode fallback (✔ → √, ✖ → x on limited terminals)
- Color fallback (degrades to fewer colors if needed)

**No application code changes required** for cross-platform support.

---

## Performance Requirements

From spec success criteria (SC-001, NFR):

| Operation | Max Time | Notes |
|-----------|----------|-------|
| Display Menu | <100ms | Instant render |
| Add Task | <5s | Including user input time |
| View Tasks | <100ms | For up to 1000 tasks |
| Update Task | <5s | Including user input time |
| Delete Task | <5s | Including user input time |
| Toggle Complete | <5s | Including user input time |

**All rendering operations** (console.print, table rendering) complete in <100ms for spec compliance.

---

## References

- **Specification**: [spec.md](../spec.md)
- **Data Model**: [data-model.md](../data-model.md)
- **Research**: [research.md](../research.md)
- **Constitution**: [.specify/memory/constitution.md](../../../.specify/memory/constitution.md)

---

## Next Steps

This CLI interface contract provides the foundation for:
1. **tasks.md**: Implementation tasks for UI components
2. **src/ui/menu.py**: Main menu rendering implementation
3. **src/ui/console.py**: Rich console wrapper
4. **src/ui/task_display.py**: Task table rendering
5. **Integration tests**: User flow validation against these contracts

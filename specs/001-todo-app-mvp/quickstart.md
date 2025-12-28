# Quickstart Guide: In-Memory Console Todo App

**Feature**: 001-todo-app-mvp
**Date**: 2025-12-28
**Version**: 0.1.0

## Overview

This guide walks you through installing, running, and using the in-memory console todo application. The app provides a Rich-styled terminal interface for managing tasks during a single session.

**Important**: All data is stored in memory only and will be lost when you exit the application.

---

## Prerequisites

### Required

- **Python**: Version 3.10 or higher
  - Check your version: `python --version` or `python3 --version`
  - Download from: https://www.python.org/downloads/

- **UV**: Python package manager
  - Installation guide: https://github.com/astral-sh/uv#installation
  - Quick install (Unix/macOS): `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Quick install (Windows): `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`

### Recommended

- **Modern Terminal Emulator**:
  - Windows: Windows Terminal (Windows 10/11)
  - macOS: iTerm2 or Terminal.app
  - Linux: GNOME Terminal, Konsole, or similar
- **Terminal Width**: 60+ characters for optimal table display
- **Unicode Support**: For ✔ and ✖ symbols

---

## Installation

### Step 1: Clone or Navigate to Project

```bash
cd /path/to/hackathon-prac/Hackathon-II/phase-I
```

### Step 2: Initialize UV Project (if not already done)

```bash
uv init todo-app
```

This creates:
- `pyproject.toml` - Project configuration
- `.python-version` - Python version specification

### Step 3: Add Dependencies

```bash
uv add rich
```

This installs the Rich library for terminal styling.

### Step 4: Verify Installation

```bash
uv run python --version
```

You should see Python 3.10 or higher.

---

## Running the Application

### Start the App

```bash
uv run src/main.py
```

**Alternative** (if UV is not in PATH):
```bash
python -m uv run src/main.py
```

### Expected Startup

You'll see a warning panel followed by the main menu:

```
┌── Warning ─────────────────────────────────────────────┐
│ Todo App - All data will be lost when you exit        │
│ This is an in-memory application with no persistence  │
└────────────────────────────────────────────────────────┘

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

---

## Usage Examples

### Example 1: Adding Your First Task

1. Select option `1` (Add Task)
2. Enter title when prompted: `Buy groceries`
3. Enter description (optional): `Milk, bread, eggs` or press Enter to skip
4. See success confirmation:

```
┌── Success ─────────────────────────────────────┐
│ Task added successfully!                       │
│ Task ID: 1                                     │
│ Title: Buy groceries                           │
└────────────────────────────────────────────────┘
```

### Example 2: Viewing Tasks

1. Select option `2` (View Tasks)
2. See task table:

```
┌──────────────────────── Tasks ────────────────────────┐
│  ID │ Title                       │ Status             │
├─────┼─────────────────────────────┼────────────────────┤
│   1 │ Buy groceries               │ ✖                  │
└─────┴─────────────────────────────┴────────────────────┘
```

**Legend**:
- ✖ (yellow) = Pending task
- ✔ (green) = Completed task

### Example 3: Marking a Task Complete

1. Select option `5` (Mark Task Complete/Pending)
2. Enter task ID: `1`
3. See status update:

```
┌── Success ─────────────────────────────────────┐
│ Task status updated!                           │
│ Task ID: 1                                     │
│ New status: ✔ Completed                        │
└────────────────────────────────────────────────┘
```

4. View tasks again to see the green checkmark

### Example 4: Updating a Task

1. Select option `3` (Update Task)
2. Enter task ID: `1`
3. Enter new title: `Buy groceries and supplies` (or press Enter to keep current)
4. Enter new description: `Add fruits` (or press Enter to keep current)
5. See confirmation:

```
┌── Success ─────────────────────────────────────┐
│ Task updated successfully!                     │
│ Task ID: 1                                     │
└────────────────────────────────────────────────┘
```

### Example 5: Deleting a Task

1. Select option `4` (Delete Task)
2. Enter task ID: `1`
3. See confirmation:

```
┌── Deleted ─────────────────────────────────────┐
│ Task deleted successfully!                     │
│ Task ID: 1                                     │
└────────────────────────────────────────────────┘
```

**Note**: Deletion is immediate and cannot be undone during the session.

### Example 6: Exiting the Application

1. Select option `6` (Exit)
2. See goodbye message:

```
Goodbye! All data has been lost (in-memory only).
```

**All tasks are lost** when you exit. This is by design (in-memory only).

---

## Common Workflows

### Daily Task Management (Single Session)

```
1. Start app → Add multiple tasks
2. View tasks → See all pending items
3. Mark tasks complete as you finish them
4. Update tasks if details change
5. Delete irrelevant tasks
6. Exit when done (data lost)
```

**Limitation**: Cannot save tasks between sessions. Use for temporary, session-based task tracking.

### Quick Task Capture

```
1. Start app
2. Add Task → Enter title → Skip description
3. View Tasks → See task with ID
4. Exit
```

**Use Case**: Capture tasks quickly during a meeting, then transfer to persistent system.

---

## Keyboard Shortcuts

| Shortcut | Action | Context |
|----------|--------|---------|
| `Ctrl+C` | Cancel operation | During input prompts |
| `Ctrl+C` | Exit application | At main menu |
| `Enter` | Confirm input | All prompts |
| `Enter` (empty) | Skip optional field | Description prompts |

---

## Error Messages & Solutions

### "Task title cannot be empty"

**Cause**: You pressed Enter without typing a title when adding or updating a task.

**Solution**: Enter a non-empty title. Even a single character is valid.

### "Task not found. Please check the ID."

**Cause**: You entered a task ID that doesn't exist (either never created, or already deleted).

**Solution**:
1. Select option `2` (View Tasks) to see all available task IDs
2. Use a valid ID from the table

### "Invalid input. Please enter a number."

**Cause**: You entered non-numeric input when asked for a task ID or menu option.

**Solution**: Enter a number (e.g., `1`, `2`, `3`) without letters or symbols.

### "Please enter a number between 1 and 6"

**Cause**: You entered a number outside the valid menu range.

**Solution**: Enter a number from 1 to 6 corresponding to the menu options.

### "Operation cancelled"

**Cause**: You pressed `Ctrl+C` during an input prompt.

**Solution**: This is normal behavior. You'll be returned to the main menu. Try the operation again if needed.

---

## Troubleshooting

### Issue: Terminal doesn't show colors

**Symptoms**: Plain text output, no green/red/yellow colors

**Solutions**:
1. **Use a modern terminal**: Upgrade to Windows Terminal (Windows) or iTerm2 (macOS)
2. **Check terminal color support**: Run `tput colors` (should show 8 or more)
3. **Enable color in terminal settings**: Look for "ANSI color" or "256 color" options

**Workaround**: Rich will degrade gracefully, but UX will be less polished.

### Issue: Unicode symbols (✔, ✖) show as question marks

**Symptoms**: Boxes or `?` instead of checkmarks and crosses

**Solutions**:
1. **Use UTF-8 encoding**: Ensure terminal is set to UTF-8
2. **Install Unicode fonts**: Use fonts like "Cascadia Code", "JetBrains Mono", or "Fira Code"
3. **Check terminal locale**: Run `locale` (should include `UTF-8`)

**Workaround**: Rich automatically falls back to ASCII symbols (√, x) on limited terminals.

### Issue: Table doesn't fit terminal width

**Symptoms**: Table wraps awkwardly or overflows

**Solutions**:
1. **Resize terminal**: Make window wider (60+ characters recommended)
2. **Maximize terminal**: Use fullscreen or maximize window
3. **Reduce font size**: Fit more characters horizontally

**Automatic Handling**: Rich auto-adjusts table to terminal width, so this rarely occurs.

### Issue: `uv: command not found`

**Symptoms**: Terminal doesn't recognize `uv` command

**Solutions**:
1. **Install UV**: Follow prerequisites installation steps
2. **Restart terminal**: After installation, close and reopen terminal
3. **Check PATH**: Ensure UV installation directory is in PATH
4. **Use absolute path**: `/path/to/uv run src/main.py`

**Alternative**: Use pip and venv instead:
```bash
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install rich
python src/main.py
```

### Issue: Python version too old

**Symptoms**: `SyntaxError` or version warnings

**Solutions**:
1. **Check version**: Run `python --version` (need 3.10+)
2. **Upgrade Python**: Download from python.org
3. **Use specific version**: Try `python3.10` or `python3.11` if multiple versions installed

**Workaround**: Code uses modern Python features (match/case, type hints), cannot run on <3.10.

---

## Feature Limitations

### In-Memory Only (No Persistence)

**Limitation**: All tasks lost when application exits

**Reason**: Constitutional design constraint for MVP simplicity

**Workarounds**:
- Use for temporary task capture during single sessions
- Manually copy tasks to persistent system before exiting
- Future version may add file export feature

### No Search or Filter

**Limitation**: Cannot search tasks by keyword or filter by status

**Reason**: Out of scope for MVP (5 operations only)

**Workarounds**:
- Use View Tasks to see all tasks at once
- Task table is sortable by ID (numeric order)
- Keep task count manageable (<100 for easy scanning)

### No Undo Functionality

**Limitation**: Deleted tasks cannot be recovered

**Reason**: In-memory design, no history tracking

**Workarounds**:
- View tasks before deleting to confirm ID
- Update instead of delete if unsure
- Restart app if critical task accidentally deleted (but all tasks lost)

### No Multi-User Support

**Limitation**: Single user, single session only

**Reason**: In-memory storage, no authentication

**Workarounds**:
- Each user runs separate instance
- Tasks not shared between users

### No Task Priorities or Due Dates

**Limitation**: All tasks treated equally, no deadlines

**Reason**: Constitutional scope constraint (5 operations, 4 fields only)

**Workarounds**:
- Use title prefixes: `[URGENT] Buy groceries`
- Use description for priority notes
- Future version may add these fields (requires constitutional amendment)

---

## Performance Notes

### Recommended Limits

| Metric | Recommended | Maximum | Performance Impact |
|--------|-------------|---------|-------------------|
| Tasks | <100 | ~1000 | None up to max |
| Title Length | <50 chars | Unlimited | Table may wrap |
| Description Length | <200 chars | Unlimited | Not displayed in table |
| Session Duration | Any | Any | No degradation |

**Memory Usage**:
- ~250 bytes per task
- 100 tasks ≈ 25 KB
- 1000 tasks ≈ 250 KB (well within limits)

**Operation Speed**:
- All CRUD operations: <100ms
- Table rendering: <100ms for 1000 tasks
- Meets spec performance requirements (SC-001, NFR)

---

## Terminal Compatibility Matrix

| Terminal | Windows | macOS | Linux | Colors | Unicode | Tables | Recommended |
|----------|---------|-------|-------|--------|---------|--------|-------------|
| **Windows Terminal** | ✅ | - | - | ✅ | ✅ | ✅ | ✅ |
| **PowerShell** | ✅ | - | - | ✅ | ✅ | ✅ | ✅ |
| **CMD (legacy)** | ⚠️ | - | - | Limited | ⚠️ | ⚠️ | ❌ |
| **iTerm2** | - | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| **Terminal.app** | - | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| **GNOME Terminal** | - | - | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Konsole** | - | - | ✅ | ✅ | ✅ | ✅ | ✅ |
| **xterm** | - | - | ✅ | ✅ | ⚠️ | ✅ | ⚠️ |

**Legend**:
- ✅ Full support, recommended
- ⚠️ Limited support, may have issues
- ❌ Not recommended

---

## Next Steps

### After First Run

1. **Experiment with operations**: Try all 5 features (Add, View, Update, Delete, Mark Complete)
2. **Test edge cases**: Try invalid inputs to see error handling
3. **Check terminal rendering**: Verify colors and symbols display correctly
4. **Note limitations**: Understand in-memory constraint before heavy use

### For Developers

See these documents for implementation details:
- [spec.md](spec.md) - Feature specification with user stories
- [plan.md](plan.md) - Implementation plan and architecture
- [data-model.md](data-model.md) - Task entity and storage design
- [contracts/cli-interface.md](contracts/cli-interface.md) - CLI interaction contracts

### Feedback & Issues

For bugs, feature requests, or questions:
1. Check this quickstart guide for solutions
2. Review troubleshooting section
3. Consult spec.md for intended behavior
4. File issue with reproduction steps

---

## Summary

**Quick Commands**:
```bash
# Install
uv add rich

# Run
uv run src/main.py

# Exit
Select option 6 or press Ctrl+C
```

**Remember**:
- ⚠️ All data is lost on exit (in-memory only)
- ✅ Works best with modern terminals (Windows Terminal, iTerm2, GNOME Terminal)
- ✅ Supports up to ~1000 tasks efficiently
- ✅ All operations complete in <5 seconds

Enjoy your in-memory todo app!

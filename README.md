# Todo App MVP

A simple in-memory console-based todo application built with Python and Rich.

## Features

- ✅ Add tasks with title and description
- ✅ View all tasks in a formatted table
- ✅ Update task details
- ✅ Mark tasks as complete/pending
- ✅ Delete tasks
- ✅ Rich terminal UI with color-coded status

## Requirements

- Python 3.10+
- UV package manager

## Installation

```bash
# Install UV if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone/navigate to project directory
cd phase-I

# Install dependencies (UV will create virtual environment automatically)
uv sync
```

## Usage

Run the application:

```bash
uv run python -m src
```

### Menu Options

1. **Add Task** - Create a new task with title and optional description
2. **View Tasks** - Display all tasks in a formatted table
3. **Update Task** - Modify task title or description
4. **Delete Task** - Permanently remove a task
5. **Mark Task Complete/Pending** - Toggle completion status
6. **Exit** - Quit the application

### Important Notes

- **All data is in-memory only** - Tasks are lost when you exit
- No persistence or database - this is intentional for the MVP
- Press Ctrl+C at any time to cancel an operation

## Project Structure

```
phase-I/
├── src/
│   ├── models/
│   │   └── task.py          # Task data model
│   ├── services/
│   │   └── task_manager.py  # Task CRUD operations
│   ├── ui/
│   │   ├── console.py       # Rich console wrapper
│   │   ├── menu.py          # Menu and input handlers
│   │   └── task_display.py # Task table rendering
│   ├── __main__.py          # Module entry point
│   └── main.py              # Application entry point
├── specs/                   # Feature specifications
├── pyproject.toml           # UV project configuration
└── README.md
```

## Development

Built following Spec-Driven Development (SDD) methodology with:
- Detailed specification in `specs/001-todo-app-mvp/spec.md`
- Implementation plan in `specs/001-todo-app-mvp/plan.md`
- Task breakdown in `specs/001-todo-app-mvp/tasks.md`

## License

This is a learning/practice project.
"# Hackathon-II-phase-I" 

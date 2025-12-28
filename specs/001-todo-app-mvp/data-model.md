# Data Model: In-Memory Console Todo App

**Feature**: 001-todo-app-mvp
**Date**: 2025-12-28
**Prerequisites**: [research.md](research.md), [spec.md](spec.md)

## Overview

This document defines the data model for the in-memory todo application, including the Task entity structure, storage design, validation rules, and state transitions.

## Entity: Task

### Structure

Based on constitutional principle VI (Task Model Integrity) and spec requirements (FR-001, FR-003):

| Field | Type | Required | Default | Immutable | Description |
|-------|------|----------|---------|-----------|-------------|
| `id` | int | ✅ Yes | Auto-generated | ✅ Yes | Unique task identifier |
| `title` | str | ✅ Yes | None | ❌ No | Task description (non-empty) |
| `description` | str \| None | ❌ No | None | ❌ No | Optional detailed notes |
| `is_completed` | bool | ✅ Yes | False | ❌ No | Completion status flag |

### Python Implementation

```python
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
```

### Field Specifications

#### id: int
- **Purpose**: Unique identifier for task lookups, updates, and deletions
- **Generation**: Auto-increment counter starting at 1
- **Immutability**: Set once during creation, never modified
- **Range**: Positive integers (1, 2, 3, ...)
- **Uniqueness**: Guaranteed by auto-increment mechanism
- **Persistence**: IDs not reused after task deletion

**Validation**:
- MUST be positive integer (> 0)
- MUST be unique across all tasks
- MUST NOT change after assignment

#### title: str
- **Purpose**: Brief description of the task
- **Required**: Yes (spec FR-003, FR-004)
- **Validation**: Non-empty, non-whitespace-only string
- **Mutability**: Can be updated via update operation
- **Display**: Shown in task table, primary task identifier for users

**Validation**:
- MUST NOT be empty string (`""`)
- MUST NOT be whitespace-only (`"   "`)
- SHOULD be concise (no enforced length limit but table display optimal at <50 chars)

#### description: Optional[str]
- **Purpose**: Detailed notes or context for the task
- **Required**: No (optional field)
- **Default**: `None` (not empty string)
- **Mutability**: Can be added or updated via update operation
- **Display**: Not shown in task table, available for detailed view if implemented

**Validation**:
- MAY be None (no description provided)
- MAY be empty string (if user explicitly sets it)
- MAY be any length (no enforced limit)

#### is_completed: bool
- **Purpose**: Track task completion status
- **Required**: Yes (always has value)
- **Default**: `False` (new tasks are pending)
- **Mutability**: Toggled via mark complete operation
- **Display**: Shown as ✔ (green) or ✖ (yellow) in task table

**Validation**:
- MUST be boolean (`True` or `False`)
- MUST NOT be `None` or other truthy/falsy values

---

## Storage Design

### In-Memory Structure

Based on research.md decision: **Dictionary with integer keys**

```python
from typing import Dict

# Module-level storage
tasks: Dict[int, Task] = {}
next_id: int = 1
```

### Storage Properties

| Property | Value | Rationale |
|----------|-------|-----------|
| Structure | `Dict[int, Task]` | O(1) lookup by ID for all operations |
| Scope | Module-level global | Accessible across all service functions |
| Lifecycle | Application runtime only | Lost on exit (constitutional requirement) |
| Capacity | Up to ~1000 tasks | Practical limit per spec, ~200KB memory |
| Ordering | Insertion order preserved | Python 3.7+ dicts maintain order |

### ID Generation Mechanism

```python
next_id: int = 1  # Global counter

def generate_next_id() -> int:
    """Generate the next unique task ID."""
    global next_id
    current_id = next_id
    next_id += 1
    return current_id
```

**Properties**:
- **Deterministic**: Sequential, predictable (1, 2, 3, ...)
- **Thread-safe**: Not applicable (single-threaded app)
- **Gap handling**: Deleted IDs not reused (monotonically increasing)
- **Overflow protection**: Python int has arbitrary precision (no practical limit)

### Memory Estimation

**Per-task memory**:
- `id` (int): ~28 bytes (Python int object)
- `title` (str): ~50 bytes (average, variable)
- `description` (str | None): ~100 bytes (average, variable, often None)
- `is_completed` (bool): ~28 bytes (Python bool object)
- Overhead (dict entry, dataclass): ~50 bytes

**Total per task**: ~256 bytes (conservatively)

**At scale**:
- 100 tasks: ~25 KB
- 1,000 tasks: ~250 KB
- 10,000 tasks: ~2.5 MB

**Constraint compliance**: Well under 100MB memory limit (spec NFR)

---

## Validation Rules

### Creation Validation (FR-004)

When creating a new task:
1. **Title validation**:
   - MUST NOT be empty string
   - MUST NOT be whitespace-only
   - Error: "Title cannot be empty" (red panel)

2. **Description validation**:
   - MAY be None (optional)
   - MAY be empty string
   - No additional validation

3. **ID assignment**:
   - Automatically assigned (user cannot set)
   - Incremented from last ID

4. **Completion status**:
   - Automatically set to `False`
   - User cannot override during creation

### Update Validation (FR-007, FR-008)

When updating an existing task:
1. **ID validation**:
   - MUST exist in storage
   - MUST NOT be modified
   - Error if not found: "Task not found" (red panel)

2. **Title validation** (if provided):
   - Same rules as creation
   - If None, leave existing title unchanged

3. **Description validation** (if provided):
   - May be updated to any value or None
   - If None, leave existing description unchanged

4. **Completion status**:
   - MUST NOT be changed via update operation
   - Only toggled via separate mark_complete operation

### Deletion Validation (FR-010, FR-011)

When deleting a task:
1. **ID validation**:
   - MUST exist in storage
   - Error if not found: "Task not found" (red panel)

2. **Confirmation**:
   - Display bold red confirmation message
   - Deletion is immediate (no undo)

### Toggle Completion Validation (FR-009)

When toggling task status:
1. **ID validation**:
   - MUST exist in storage
   - Error if not found: "Task not found" (red panel)

2. **Status flip**:
   - If `False` → set to `True`
   - If `True` → set to `False`
   - No validation on new state

---

## State Transitions

### Task Lifecycle

```
[User Input] → Add Task → [Pending Task]
                             ↓
                    ┌────────┴─────────┐
                    ↓                  ↓
             [Update Task]      [Mark Complete]
                    ↓                  ↓
             [Pending Task]    [Completed Task]
                    ↑                  ↓
                    └─────[Toggle]─────┘
                             ↓
                      [Delete Task]
                             ↓
                        [Removed]
```

### State Definitions

| State | is_completed | Display | Description |
|-------|--------------|---------|-------------|
| **Pending** | `False` | ✖ (yellow) | Task not yet completed |
| **Completed** | `True` | ✔ (green) | Task marked as done |
| **Removed** | N/A | N/A | Task deleted from storage |

### Transition Rules

| From State | Action | To State | Side Effects |
|------------|--------|----------|--------------|
| N/A | Add Task | Pending | Assign ID, set is_completed=False |
| Pending | Update Task | Pending | Modify title/description only |
| Completed | Update Task | Completed | Modify title/description only (status unchanged) |
| Pending | Mark Complete | Completed | Set is_completed=True |
| Completed | Mark Complete | Pending | Set is_completed=False |
| Pending | Delete Task | Removed | Remove from storage, ID not reused |
| Completed | Delete Task | Removed | Remove from storage, ID not reused |

**Key Properties**:
- **Update preserves status**: Editing title/description does not affect is_completed
- **Toggle is symmetric**: Can move freely between Pending ↔ Completed
- **Deletion is final**: No undo, no recovery (in-memory only)
- **IDs are eternal**: Once assigned, never reused even after deletion

---

## Data Access Patterns

### CRUD Operations

Based on spec functional requirements (FR-001 through FR-011):

#### Create (Add Task)

```python
def add_task(title: str, description: Optional[str] = None) -> Task:
    """
    Create a new task and add to storage.

    Args:
        title: Task title (required, non-empty)
        description: Optional task details

    Returns:
        Created Task object with assigned ID

    Raises:
        ValueError: If title is empty or whitespace-only

    Time Complexity: O(1)
    """
    # Validation
    if not title or not title.strip():
        raise ValueError("Title cannot be empty")

    # Generate ID and create task
    task_id = generate_next_id()
    task = Task(id=task_id, title=title.strip(), description=description)

    # Store task
    tasks[task_id] = task

    return task
```

#### Read (Get All Tasks)

```python
def get_all_tasks() -> list[Task]:
    """
    Retrieve all tasks in storage.

    Returns:
        List of all Task objects (may be empty)

    Time Complexity: O(n) where n = number of tasks
    """
    return list(tasks.values())

def get_task_by_id(task_id: int) -> Optional[Task]:
    """
    Retrieve a single task by ID.

    Args:
        task_id: Task identifier

    Returns:
        Task object if found, None otherwise

    Time Complexity: O(1)
    """
    return tasks.get(task_id)
```

#### Update (Modify Task)

```python
def update_task(
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None
) -> bool:
    """
    Update task title and/or description.

    Args:
        task_id: Task identifier
        title: New title (if None, keep existing)
        description: New description (if None, keep existing)

    Returns:
        True if task was updated, False if task not found

    Raises:
        ValueError: If provided title is empty

    Time Complexity: O(1)
    """
    # Check existence
    if task_id not in tasks:
        return False

    # Validate title if provided
    if title is not None:
        if not title.strip():
            raise ValueError("Title cannot be empty")
        tasks[task_id].title = title.strip()

    # Update description if provided
    if description is not None:
        tasks[task_id].description = description

    return True
```

#### Delete (Remove Task)

```python
def delete_task(task_id: int) -> bool:
    """
    Remove task from storage.

    Args:
        task_id: Task identifier

    Returns:
        True if task was deleted, False if task not found

    Time Complexity: O(1)
    """
    if task_id not in tasks:
        return False

    del tasks[task_id]
    return True
```

#### Toggle Completion (Mark Complete/Pending)

```python
def toggle_complete(task_id: int) -> bool:
    """
    Toggle task completion status.

    Args:
        task_id: Task identifier

    Returns:
        True if task was toggled, False if task not found

    Time Complexity: O(1)
    """
    if task_id not in tasks:
        return False

    tasks[task_id].is_completed = not tasks[task_id].is_completed
    return True
```

### Performance Characteristics

| Operation | Time Complexity | Space Complexity | Notes |
|-----------|-----------------|------------------|-------|
| Add Task | O(1) | O(1) | Dict insert |
| Get All Tasks | O(n) | O(n) | Iterate all values |
| Get Task by ID | O(1) | O(1) | Dict lookup |
| Update Task | O(1) | O(1) | Dict access |
| Delete Task | O(1) | O(1) | Dict delete |
| Toggle Complete | O(1) | O(1) | Dict access |

**Worst-case scenario** (1000 tasks):
- Add/Update/Delete/Toggle: <1ms (dict operations)
- Get All: ~10ms (iterate and copy 1000 items)

**Meets spec requirement**: All operations <100ms (SC-001, NFR)

---

## Edge Cases & Constraints

### ID Edge Cases

| Scenario | Behavior | Rationale |
|----------|----------|-----------|
| User provides custom ID | Not allowed | IDs auto-generated only |
| ID collision | Impossible | Auto-increment guarantees uniqueness |
| ID overflow (millions of tasks) | Handled by Python int | Arbitrary precision |
| Deleted ID reuse | Never reused | IDs monotonically increase |
| Negative ID | Rejected in validation | IDs must be positive |
| ID gap after deletion | Allowed | Next ID continues from last assigned |

### Title Edge Cases

| Scenario | Behavior | Rationale |
|----------|----------|-----------|
| Empty string `""` | Rejected | Spec FR-004 |
| Whitespace-only `"   "` | Rejected | Meaningless task |
| Very long title (500+ chars) | Allowed | No enforced limit, may truncate display |
| Special characters | Allowed | Rich renders correctly |
| Emojis | Allowed | Rich supports Unicode |
| Duplicate titles | Allowed | Tasks distinguished by ID, not title |

### Description Edge Cases

| Scenario | Behavior | Rationale |
|----------|----------|-----------|
| `None` (not provided) | Allowed | Optional field |
| Empty string `""` | Allowed | User explicitly cleared description |
| Very long description (1000+ chars) | Allowed | No enforced limit |
| Multiline text | Allowed | Rich can render multiline |

### Completion Status Edge Cases

| Scenario | Behavior | Rationale |
|----------|----------|-----------|
| Toggle non-existent task | Error | Task must exist |
| Multiple toggles | Allowed | No limit on status changes |
| Update while completed | Allowed | Status preserved |
| Delete while completed | Allowed | Status irrelevant for deletion |

### Storage Edge Cases

| Scenario | Behavior | Rationale |
|----------|----------|-----------|
| Empty task list | Return empty list | Valid state |
| View after all deleted | Return empty list | Valid state |
| Memory limit (100MB) | Not enforced | Impractical to reach with ~1000 tasks |
| Application restart | All data lost | Constitutional requirement (in-memory only) |

---

## Constraints & Invariants

### Constitutional Constraints

1. **In-Memory Only** (Principle II):
   - NO file writes
   - NO database connections
   - NO external APIs
   - Data lost on application exit

2. **Task Model Integrity** (Principle VI):
   - Exactly 4 fields (no additions)
   - Field types fixed (int, str, str|None, bool)
   - No additional metadata (created_at, updated_at, etc.)

3. **Deterministic Behavior** (Principle V):
   - Same inputs → same outputs
   - Predictable ID sequence (1, 2, 3, ...)
   - No randomness in operations

### Data Invariants

| Invariant | Description | Enforcement |
|-----------|-------------|-------------|
| **ID Uniqueness** | No two tasks share same ID | Auto-increment + dict keys |
| **ID Immutability** | Task ID never changes | No setter, dataclass immutability |
| **Title Non-Empty** | Every task has non-empty title | Validation in add/update |
| **Boolean Status** | is_completed is always bool | Type hints + dataclass |
| **Dict Consistency** | tasks dict always reflects current state | Immediate updates |

### Validation Invariants

All operations MUST maintain these invariants:

1. After `add_task`:
   - New task in `tasks` dict
   - Task has unique ID
   - Task has non-empty title
   - Task is_completed = False

2. After `update_task`:
   - Task ID unchanged
   - Task is_completed unchanged
   - Title remains non-empty if updated

3. After `delete_task`:
   - Task removed from `tasks` dict
   - ID not in any task

4. After `toggle_complete`:
   - Task ID unchanged
   - Task title/description unchanged
   - is_completed flipped

---

## References

- **Specification**: [spec.md](spec.md)
- **Research**: [research.md](research.md)
- **Constitution**: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)
- **Functional Requirements**: FR-001 through FR-020 in spec.md
- **Success Criteria**: SC-001 through SC-008 in spec.md

---

## Next Steps

This data model provides the foundation for:
1. **contracts/cli-interface.md**: Console interaction patterns using this model
2. **tasks.md**: Implementation tasks referencing Task entity and storage design
3. **src/models/task.py**: Direct implementation of Task dataclass
4. **src/services/task_manager.py**: Implementation of CRUD operations

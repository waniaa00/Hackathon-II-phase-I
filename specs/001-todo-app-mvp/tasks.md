---
description: "Task list for In-Memory Console Todo App with Rich UI"
---

# Tasks: In-Memory Console Todo App with Rich UI

**Input**: Design documents from `/specs/001-todo-app-mvp/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/cli-interface.md

**Tests**: Tests are OPTIONAL per constitution. No test tasks included as tests were not explicitly requested in the specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below follow single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Initialize Python project with UV (`uv init`)
- [X] T002 [P] Add Rich dependency (`uv add rich`) and verify pyproject.toml
- [X] T003 Create src/ directory structure (models/, services/, ui/)
- [X] T004 [P] Create placeholder files: src/models/__init__.py, src/services/__init__.py, src/ui/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create Task dataclass in src/models/task.py with id, title, description, is_completed fields
- [X] T006 Add validation to Task.__post_init__ for non-empty title and positive ID
- [X] T007 Create task_manager.py module in src/services/ with global storage dict and next_id counter
- [X] T008 [P] Create Rich console wrapper in src/ui/console.py with global Console instance
- [X] T009 [P] Define color scheme constants in src/ui/console.py (green=success, red=error, yellow=warning)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 5 - Navigate Application Menu (Priority: P1) 🎯 MVP Foundation

**Goal**: Provide entry point and navigation for all application features

**Independent Test**: Launch app and verify menu displays all 6 options (Add, View, Update, Delete, Toggle, Exit) with Rich formatting, numbered 1-6

### Implementation for User Story 5

- [X] T010 [US5] Implement display_menu() function in src/ui/menu.py that prints Rich-formatted menu with 6 numbered options
- [X] T011 [US5] Add menu input validation in src/ui/menu.py (handle non-numeric, out-of-range, empty input)
- [X] T012 [US5] Create main application loop in src/main.py with while-True pattern and menu integration
- [X] T013 [US5] Add startup warning panel in src/main.py (yellow Panel: "Data will be lost on exit")
- [X] T014 [US5] Implement exit option handler in src/main.py (option 6, display goodbye message)
- [X] T015 [US5] Add Ctrl+C handling in src/main.py (catch KeyboardInterrupt, graceful exit)

**Checkpoint**: At this point, User Story 5 (Menu Navigation) should be fully functional - app starts, shows menu, handles input, exits gracefully

---

## Phase 4: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP Core

**Goal**: Enable users to create tasks and see them displayed in Rich table format

**Independent Test**: Launch app, add task with title "Buy groceries", view tasks, verify task appears in table with ID, title, pending status (yellow ✖)

### Implementation for User Story 1

- [X] T016 [P] [US1] Implement add_task(title, description) in src/services/task_manager.py (generate ID, create Task, store in dict)
- [X] T017 [P] [US1] Implement get_all_tasks() in src/services/task_manager.py (return list of all Task values)
- [X] T018 [US1] Create handle_add_task() in src/ui/menu.py (prompt title with Rich input, prompt description, validate non-empty title)
- [X] T019 [US1] Add success panel rendering in handle_add_task() (green Panel with task ID highlighted)
- [X] T020 [US1] Add error panel for empty title in handle_add_task() (red Panel, re-prompt)
- [X] T021 [US1] Implement render_task_table(tasks) in src/ui/task_display.py (create Rich Table with ID, Title, Status columns)
- [X] T022 [US1] Add status symbol rendering in render_task_table() (✔ green if completed, ✖ yellow if pending)
- [X] T023 [US1] Create handle_view_tasks() in src/ui/menu.py (call get_all_tasks, render table or empty message)
- [X] T024 [US1] Add empty state handling in handle_view_tasks() (blue Panel: "No tasks yet")
- [X] T025 [US1] Integrate handle_add_task() and handle_view_tasks() into main loop in src/main.py (options 1 and 2)

**Checkpoint**: At this point, User Story 1 should be fully functional - users can add tasks and view them in a Rich table

---

## Phase 5: User Story 2 - Update Task Details (Priority: P2)

**Goal**: Allow users to modify task title and/or description after creation

**Independent Test**: Create task with ID 1 titled "Buy groceries", update title to "Buy groceries and supplies", view tasks, verify title changed

### Implementation for User Story 2

- [X] T026 [US2] Implement update_task(task_id, title, description) in src/services/task_manager.py (validate task exists, update fields)
- [X] T027 [US2] Create get_task_id_input() helper in src/ui/menu.py (prompt for ID, validate numeric, handle ValueError)
- [X] T028 [US2] Create handle_update_task() in src/ui/menu.py (get task ID, prompt new title, prompt new description)
- [X] T029 [US2] Add task existence validation in handle_update_task() (check task_id in storage, show red error if not found)
- [X] T030 [US2] Add success panel rendering in handle_update_task() (green Panel: "Task updated successfully")
- [X] T031 [US2] Handle empty input for title/description in handle_update_task() (skip update if Enter pressed)
- [X] T032 [US2] Integrate handle_update_task() into main loop in src/main.py (option 3)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 6: User Story 3 - Mark Task Completion (Priority: P3)

**Goal**: Enable users to toggle task completion status with visual feedback

**Independent Test**: Create task with ID 1, mark complete, view tasks, verify ✔ green symbol, toggle back, verify ✖ yellow symbol

### Implementation for User Story 3

- [X] T033 [US3] Implement toggle_complete(task_id) in src/services/task_manager.py (flip is_completed boolean)
- [X] T034 [US3] Create handle_toggle_complete() in src/ui/menu.py (get task ID, call toggle_complete)
- [X] T035 [US3] Add task existence validation in handle_toggle_complete() (check task_id in storage, show red error if not found)
- [X] T036 [US3] Add success panel with status indicator in handle_toggle_complete() (green Panel, show "✔ Completed" or "✖ Pending")
- [X] T037 [US3] Integrate handle_toggle_complete() into main loop in src/main.py (option 5)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 7: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Allow users to remove tasks from memory

**Independent Test**: Create task with ID 1, delete it, view tasks, verify task no longer appears

### Implementation for User Story 4

- [X] T038 [US4] Implement delete_task(task_id) in src/services/task_manager.py (remove from dict, return bool)
- [X] T039 [US4] Create handle_delete_task() in src/ui/menu.py (get task ID, call delete_task)
- [X] T040 [US4] Add task existence validation in handle_delete_task() (check task_id in storage, show red error if not found)
- [X] T041 [US4] Add deletion confirmation in handle_delete_task() (bold red Panel: "Task deleted successfully")
- [X] T042 [US4] Integrate handle_delete_task() into main loop in src/main.py (option 4)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T043 [P] Add comprehensive error handling to all menu handlers (catch unexpected exceptions, red Panel)
- [X] T044 [P] Add Ctrl+C handling to all input prompts (yellow "Operation cancelled" message)
- [X] T045 Add input validation helpers in src/ui/console.py (get_non_empty_string, get_positive_int)
- [X] T046 [P] Add docstrings to all functions in src/models/task.py
- [X] T047 [P] Add docstrings to all functions in src/services/task_manager.py
- [X] T048 [P] Add docstrings to all functions in src/ui/ modules
- [X] T049 Verify all Rich styling matches spec (green=success, red=error, yellow=warning, blue=info)
- [X] T050 Test cross-platform compatibility (verify on Windows Terminal, iTerm2, or GNOME Terminal if available)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 5 (Phase 3)**: Depends on Foundational (Phase 2) - Menu framework required for all operations
- **User Story 1 (Phase 4)**: Depends on Foundational (Phase 2) AND User Story 5 (Phase 3) - Menu must exist
- **User Story 2 (Phase 5)**: Depends on Foundational (Phase 2) AND User Story 5 (Phase 3) - Can run parallel with US1
- **User Story 3 (Phase 6)**: Depends on Foundational (Phase 2) AND User Story 5 (Phase 3) - Can run parallel with US1/US2
- **User Story 4 (Phase 7)**: Depends on Foundational (Phase 2) AND User Story 5 (Phase 3) - Can run parallel with US1/US2/US3
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 5 (P1 - Menu)**: Can start after Foundational (Phase 2) - No dependencies on other stories - REQUIRED for all other stories
- **User Story 1 (P1 - Add/View)**: Can start after Foundational + US5 - No dependencies on other feature stories
- **User Story 2 (P2 - Update)**: Can start after Foundational + US5 - May integrate with US1 but independently testable
- **User Story 3 (P3 - Toggle)**: Can start after Foundational + US5 - May integrate with US1 but independently testable
- **User Story 4 (P4 - Delete)**: Can start after Foundational + US5 - May integrate with US1 but independently testable

### Within Each User Story

- Models before services (Task dataclass before task_manager functions)
- Services before UI handlers (CRUD operations before menu handlers)
- UI helpers before integration (menu functions before main loop integration)
- Story complete before moving to next priority

### Parallel Opportunities

- **Phase 1 (Setup)**: T001, T002, T003, T004 - All can run in parallel if team capacity allows
- **Phase 2 (Foundational)**: T005, T006, T007 (sequential for task_manager), T008, T009 (parallel) - Console can be built while task_manager is being built
- **After Foundational + US5 complete**: User Stories 1, 2, 3, 4 can ALL be worked on in parallel by different developers
- **Within Phase 8 (Polish)**: T043, T044, T046, T047, T048, T049 - All can run in parallel

---

## Parallel Example: User Story 1

```bash
# After Foundational phase (T005-T009) and US5 (T010-T015) complete:

# Launch models and services together (if on same task, do sequentially):
T016: Implement add_task() in task_manager.py
T017: Implement get_all_tasks() in task_manager.py (can run parallel with T016 if different developers)

# Launch UI tasks together:
T018-T020: handle_add_task() implementation
T021-T022: render_task_table() implementation (can run parallel)
T023-T024: handle_view_tasks() implementation (can run parallel)

# Final integration:
T025: Integrate into main loop (requires all above)
```

---

## Implementation Strategy

### MVP First (User Story 5 + User Story 1 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T009) - CRITICAL
3. Complete Phase 3: User Story 5 - Menu Navigation (T010-T015)
4. Complete Phase 4: User Story 1 - Add and View (T016-T025)
5. **STOP and VALIDATE**: Test User Story 1 independently
6. Deploy/demo if ready - **THIS IS MVP!**

**Minimal Viable Product**: With just US5 (Menu) + US1 (Add/View), users can:
- Launch the application and see a Rich-styled menu
- Add tasks with titles and descriptions
- View all tasks in a formatted table with status indicators
- Exit the application gracefully

This demonstrates core functionality and validates the technical approach.

### Incremental Delivery

1. Complete Setup + Foundational + US5 (Menu) → Navigation ready
2. Add User Story 1 (Add/View) → Test independently → Deploy/Demo **(MVP!)**
3. Add User Story 2 (Update) → Test independently → Deploy/Demo
4. Add User Story 3 (Toggle) → Test independently → Deploy/Demo
5. Add User Story 4 (Delete) → Test independently → Deploy/Demo
6. Add Polish (Phase 8) → Final polish → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. **Team completes Setup + Foundational together** (T001-T009)
2. **One developer builds US5 (Menu)** while others prepare (T010-T015)
3. **Once Foundational + US5 done**, split work:
   - Developer A: User Story 1 (Add/View) - T016-T025
   - Developer B: User Story 2 (Update) - T026-T032
   - Developer C: User Story 3 (Toggle) - T033-T037
   - Developer D: User Story 4 (Delete) - T038-T042
4. **Stories complete and integrate independently**
5. **Team does Polish together** (T043-T050)

---

## Task Summary

**Total Tasks**: 50
- **Phase 1 (Setup)**: 4 tasks
- **Phase 2 (Foundational)**: 5 tasks (BLOCKING)
- **Phase 3 (US5 - Menu)**: 6 tasks
- **Phase 4 (US1 - Add/View)**: 10 tasks
- **Phase 5 (US2 - Update)**: 7 tasks
- **Phase 6 (US3 - Toggle)**: 5 tasks
- **Phase 7 (US4 - Delete)**: 5 tasks
- **Phase 8 (Polish)**: 8 tasks

**Parallel Opportunities**: 18 tasks marked with [P] can run in parallel

**MVP Scope** (Recommended): Phase 1 + Phase 2 + Phase 3 (US5) + Phase 4 (US1) = **25 tasks**

**User Story Breakdown**:
- User Story 5 (Menu - P1): 6 tasks
- User Story 1 (Add/View - P1): 10 tasks
- User Story 2 (Update - P2): 7 tasks
- User Story 3 (Toggle - P3): 5 tasks
- User Story 4 (Delete - P4): 5 tasks

---

## Notes

- **[P] tasks** = different files or modules, no dependencies on incomplete work
- **[Story] label** maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Stop at any checkpoint to validate story independently
- Commit after each task or logical group
- **No test tasks included**: Tests are optional per constitution and were not requested in spec
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## File Structure Reference (from plan.md)

```
src/
├── models/
│   ├── __init__.py              # T004
│   └── task.py                  # T005, T006
├── services/
│   ├── __init__.py              # T004
│   └── task_manager.py          # T007, T016, T017, T026, T033, T038
├── ui/
│   ├── __init__.py              # T004
│   ├── console.py               # T008, T009, T045
│   ├── menu.py                  # T010, T011, T018-T020, T023-T024, T027-T032, T034-T036, T039-T041
│   └── task_display.py          # T021-T022
└── main.py                      # T012-T015, T025, T032, T037, T042

pyproject.toml                   # T001, T002
```

---

## Independent Test Criteria Per Story

### User Story 5 (Menu Navigation)
**Test**: Launch app, verify menu displays 6 numbered options with Rich colors, enter invalid input (abc, 0, 7), verify red error and re-prompt, select Exit (6), verify goodbye message

**Pass Criteria**: Menu renders correctly, all inputs handled gracefully, exit works

### User Story 1 (Add and View)
**Test**: Launch app, select Add (1), enter title "Buy groceries", skip description (Enter), verify green success panel with ID, select View (2), verify task appears in table with yellow ✖, select Add again with empty title, verify red error panel

**Pass Criteria**: Tasks add successfully, appear in table, empty title rejected, table shows correct status symbols

### User Story 2 (Update)
**Test**: Create task ID 1 titled "Test", select Update (3), enter ID 1, enter new title "Updated Test", press Enter to skip description, verify green success panel, view tasks, verify title changed

**Pass Criteria**: Task updates correctly, invalid IDs show error, empty inputs skip update

### User Story 3 (Toggle Complete)
**Test**: Create task ID 1, select Toggle (5), enter ID 1, verify green panel with "✔ Completed", view tasks, verify green checkmark, toggle again, verify "✖ Pending" and yellow cross

**Pass Criteria**: Status toggles correctly, displays update immediately, invalid IDs show error

### User Story 4 (Delete)
**Test**: Create task ID 1, select Delete (4), enter ID 1, verify bold red confirmation, view tasks, verify task gone, try deleting ID 1 again, verify error

**Pass Criteria**: Task deletes successfully, no longer appears, invalid IDs show error

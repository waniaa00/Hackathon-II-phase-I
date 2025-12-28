<!--
  Sync Impact Report:
  Version change: [UNVERSIONED] → 1.0.0
  Modified principles: Initial creation - all principles new
  Added sections: Core Principles (9), Technology Stack, Development Workflow, Governance
  Removed sections: None (initial creation)
  Templates requiring updates:
    ✅ plan-template.md - reviewed, compatible with constitution check section
    ✅ spec-template.md - reviewed, compatible with user story and requirements structure
    ✅ tasks-template.md - reviewed, compatible with test-first and user story organization
  Follow-up TODOs: None
-->

# Todo App MVP Constitution

## Core Principles

### I. Specification-First Development

All features MUST begin with a written specification that defines user scenarios, requirements, and success criteria before any code is written. The specification acts as the source of truth for behavior and acceptance criteria.

**Rationale**: Specification-driven development ensures clear understanding of requirements, prevents scope creep, and provides a testable contract for implementation. This aligns with the SpecifyPlus framework's core philosophy.

### II. In-Memory State

Task data exists only during application runtime. NO persistence layer (files, databases, external services) is allowed.

**Rationale**: This constraint simplifies the MVP, eliminates storage dependencies, and focuses development effort on core task management logic and user experience. For a hackathon MVP, in-memory state is sufficient to demonstrate functionality.

### III. Enhanced Terminal UX

The Rich library MUST be used for all user-facing output including:
- Colored prompts and status messages
- Tabular task displays
- Visual completion indicators (✔ / ✖)
- Error messages and notifications

**Rationale**: A polished terminal experience differentiates the MVP from basic CLI applications. Rich provides professional-grade formatting with minimal overhead, demonstrating attention to user experience even in console applications.

### IV. Minimal MVP Scope

ONLY the following five features are permitted in the initial release:
- Add Task
- View Task List
- Update Task
- Delete Task
- Mark Task as Complete (toggle)

**Rationale**: Disciplined scope management is critical for hackathon success. These five features represent the minimum viable product that demonstrates full CRUD functionality. Additional features dilute focus and risk incomplete delivery.

### V. Deterministic Behavior

Same inputs MUST produce identical outputs. Application behavior must be predictable and reproducible.

**Rationale**: Deterministic behavior is essential for testing, debugging, and user trust. In an in-memory system, this principle ensures consistency across sessions and eliminates race conditions or non-deterministic state mutations.

### VI. Task Model Integrity

Every task MUST include exactly these fields:
- `id` (unique identifier, immutable)
- `title` (required string)
- `description` (optional string)
- `is_completed` (boolean)

NO additional fields are permitted without constitutional amendment.

**Rationale**: A fixed data model prevents feature creep and maintains simplicity. These four fields represent the minimum necessary to demonstrate task management while keeping the implementation lean.

### VII. User-Friendly Error Handling

Invalid operations (e.g., accessing non-existent task IDs) MUST:
- NOT crash the application
- Produce clear, Rich-styled error messages
- Allow the user to continue interacting with the application

**Rationale**: Graceful error handling is non-negotiable for user experience. In a console application, crashes destroy trust and productivity. Styled error messages guide users toward correct operations.

### VIII. No External Dependencies Beyond UV and Rich

The application MUST use ONLY:
- Python standard library
- UV (package manager)
- Rich (terminal styling)

NO additional third-party libraries are permitted.

**Rationale**: Dependency minimization reduces complexity, installation friction, and potential compatibility issues. UV and Rich are sufficient for all MVP requirements. Additional dependencies indicate over-engineering.

### IX. Clear, Actionable User Prompts

All user interaction prompts MUST be:
- Written in clear, non-technical language
- Explicitly state available options
- Use Rich styling for visual hierarchy

**Rationale**: Console applications require explicit guidance since users cannot click or explore visually. Clear prompts reduce cognitive load and errors, creating a professional user experience.

## Technology Stack

**Language**: Python (version 3.10 or higher recommended)

**Package Manager**: UV (MANDATORY - all dependencies managed through UV)

**Terminal Styling**: Rich library (MANDATORY - all output styled through Rich)

**Specification Framework**: SpecifyPlus / Spec-Kit

**Execution Environment**: Local terminal (cross-platform compatibility preferred)

**Testing** (if implemented): Python standard library `unittest` or `pytest` (to be determined during planning)

## Development Workflow

### Project Initialization

1. Project MUST be created using UV package manager
2. Dependencies MUST be declared in `pyproject.toml`
3. NO global Python dependencies are allowed
4. Rich library MUST be included in project dependencies

### Feature Development Lifecycle

1. **Specification** (`/sp.specify`): Create feature spec with user scenarios and acceptance criteria
2. **Planning** (`/sp.plan`): Design implementation approach and architecture
3. **Task Breakdown** (`/sp.tasks`): Generate dependency-ordered, testable tasks
4. **Implementation** (`/sp.implement`): Execute tasks following test-first approach (if tests are included)
5. **Validation**: Verify behavior against specification acceptance criteria

### Quality Gates

Before considering any feature complete, it MUST:
- Match all acceptance scenarios in the specification
- Handle error cases gracefully with styled messages
- Use Rich for all user-facing output
- NOT crash under any user input
- Follow the task model integrity principle

### Code Review Standards

Code changes MUST be reviewed for:
- Alignment with specification requirements
- Adherence to in-memory constraint (no persistence code)
- Proper Rich styling on all outputs
- Error handling coverage
- No scope creep beyond the five permitted features

### Testing Philosophy

Testing is OPTIONAL for this MVP. If tests are implemented:
- Follow test-first (red-green-refactor) approach
- Tests must verify specification acceptance scenarios
- Integration tests preferred over unit tests for user journeys
- Test coverage should focus on happy path and error cases

## Governance

### Constitutional Authority

This constitution is the highest-level governance document for the Todo App MVP project. It supersedes all other development practices, coding standards, or team preferences.

### Amendment Process

Constitutional changes require:
1. **Documentation**: Proposed change with rationale and impact analysis
2. **Approval**: Explicit consent from project stakeholders
3. **Version Increment**: Semantic versioning (MAJOR.MINOR.PATCH)
   - MAJOR: Breaking changes to principles or scope
   - MINOR: New principles or significant expansions
   - PATCH: Clarifications or non-semantic refinements
4. **Migration Plan**: Update all dependent templates and documentation

### Compliance Verification

All pull requests and code reviews MUST verify:
- No violations of scope constraints (only five permitted features)
- No external dependencies beyond UV and Rich
- No persistence mechanisms (files, databases, APIs)
- All output uses Rich styling
- Task model integrity maintained

### Complexity Justification

Any violation of constitutional principles MUST be:
1. Explicitly identified and documented
2. Justified with specific technical rationale
3. Approved before implementation
4. Recorded in the plan.md complexity tracking section

### Runtime Guidance

For agent-specific development instructions and execution workflows, refer to:
- `CLAUDE.md` (root and `.specify/` contexts)
- `.specify/templates/commands/*.md` for command-specific workflows

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28

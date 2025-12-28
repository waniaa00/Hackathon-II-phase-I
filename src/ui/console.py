"""Rich console wrapper and utilities."""
from rich.console import Console


# Global console instance for consistent styling
# force_terminal=True ensures Rich formatting works in pipes
# legacy_windows=False avoids Windows-specific rendering issues with Unicode
console = Console(force_terminal=True, legacy_windows=False)


# Color scheme constants
COLOR_SUCCESS = "green"
COLOR_ERROR = "bold red"
COLOR_WARNING = "yellow"
COLOR_INFO = "blue"
COLOR_PENDING = "yellow"
COLOR_COMPLETED = "green"

"""Main application entry point."""
from rich.panel import Panel
from src.ui.menu import display_menu, handle_add_task, handle_view_tasks, handle_update_task, handle_toggle_complete, handle_delete_task
from src.ui.console import console, COLOR_WARNING


def main():
    """Run the todo application."""
    # Display startup warning
    console.print(Panel(
        "Todo App - All data will be lost when you exit\nThis is an in-memory application with no persistence",
        title="Warning",
        style=COLOR_WARNING
    ))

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
                console.print("[green]Goodbye! All data has been lost (in-memory only).[/green]")
                break

        except KeyboardInterrupt:
            console.print("\n[yellow]Exiting...[/yellow]")
            break
        except Exception as e:
            console.print(Panel(
                f"Unexpected error: {e}",
                title="Error",
                style="bold red"
            ))


if __name__ == "__main__":
    main()

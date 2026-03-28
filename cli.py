import os
import sys
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table
from rich import box
from generator import generate_tests, generate_pytest_file
from examples import ALL_EXAMPLES

console = Console()


def display_results(result: dict, pytest_code: str):
    """Display the generated test cases in a beautiful table."""

    console.print()
    console.print(Panel.fit(
        f"[bold blue]{result['function_name']}[/bold blue]\n[dim]{result['summary']}[/dim]",
        title="[bold]Function Analyzed[/bold]",
        border_style="blue"
    ))
    console.print()

    table = Table(box=box.ROUNDED, show_header=True, header_style="bold cyan")
    table.add_column("Test Name", style="dim", width=30)
    table.add_column("Category", justify="center", width=14)
    table.add_column("Description", width=40)
    table.add_column("Expected", width=30)

    category_colors = {
        "happy_path": "green",
        "edge_case": "yellow",
        "error_case": "red",
        "security": "magenta"
    }

    for tc in result["test_cases"]:
        category = tc.get("category", "unknown")
        color = category_colors.get(category, "white")
        table.add_row(
            tc.get("name", ""),
            f"[{color}]{category}[/{color}]",
            tc.get("description", ""),
            str(tc.get("expected_output", ""))[:40]
        )

    console.print(table)
    console.print()

    console.print(Panel(
        Syntax(pytest_code, "python", theme="monokai", line_numbers=True),
        title="[bold]Generated pytest File[/bold]",
        border_style="green"
    ))


def run_on_example(name: str):
    """Run the generator on a built-in example."""
    code = ALL_EXAMPLES.get(name)
    if not code:
        console.print(f"[red]Example '{name}' not found.[/red]")
        console.print(f"Available: {', '.join(ALL_EXAMPLES.keys())}")
        return

    console.print(Panel.fit(
        f"[bold green]AI Test Generator[/bold green]\n[dim]Generating tests for: {name}[/dim]",
        border_style="green"
    ))
    console.print()

    with console.status("[bold green]Analyzing code and generating tests...[/bold green]"):
        result = generate_tests(code)
        pytest_code = generate_pytest_file(code, result)

    display_results(result, pytest_code)

    output_file = f"test_{name}.py"
    with open(output_file, "w") as f:
        f.write(pytest_code)

    console.print(f"[bold green]✓ Saved to {output_file}[/bold green]")
    console.print()


def run_on_file(filepath: str):
    """Run the generator on a user-provided Python file."""
    if not os.path.exists(filepath):
        console.print(f"[red]File not found: {filepath}[/red]")
        return

    with open(filepath, "r") as f:
        code = f.read()

    name = os.path.basename(filepath).replace(".py", "")

    console.print(Panel.fit(
        f"[bold green]AI Test Generator[/bold green]\n[dim]Analyzing: {filepath}[/dim]",
        border_style="green"
    ))
    console.print()

    with console.status("[bold green]Analyzing code and generating tests...[/bold green]"):
        result = generate_tests(code)
        pytest_code = generate_pytest_file(code, result)

    display_results(result, pytest_code)

    output_file = f"test_{name}.py"
    with open(output_file, "w") as f:
        f.write(pytest_code)

    console.print(f"[bold green]✓ Saved to {output_file}[/bold green]")
    console.print()


def show_help():
    console.print(Panel.fit(
        "[bold green]AI Test Generator[/bold green]\n[dim]Generate pytest test cases from any Python function using Claude[/dim]",
        border_style="green"
    ))
    console.print()
    console.print("[bold]Usage:[/bold]")
    console.print("  python cli.py example [name]     Run on a built-in example")
    console.print("  python cli.py file [path]        Run on your own Python file")
    console.print()
    console.print("[bold]Built-in examples:[/bold]")
    for name in ALL_EXAMPLES.keys():
        console.print(f"  • {name}")
    console.print()
    console.print("[bold]Example:[/bold]")
    console.print("  python cli.py example divide")
    console.print("  python cli.py file my_function.py")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        show_help()
    elif sys.argv[1] == "example" and len(sys.argv) >= 3:
        run_on_example(sys.argv[2])
    elif sys.argv[1] == "file" and len(sys.argv) >= 3:
        run_on_file(sys.argv[2])
    else:
        show_help()

import os
import shutil
from pathlib import Path
from rich.console import Console
from rich.table import Table

# Initialize Console for beautiful terminal output
console = Console()

# File extension mapping categories
EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Audio_Video": [".mp3", ".wav", ".mp4", ".mkv", ".avi", ".mov"],
    "Programs": [".exe", ".msi", ".dmg"],
}


def sort_directory(target_path: str):
    """
    Scans the target directory and sorts files into folders based on their extensions.
    """
    path = Path(target_path)

    if not path.exists():
        console.print(
            f"[bold red]Error:[/] The path '{target_path}' does not exist. Please check and try again."
        )
        return

    # Dictionary to keep track of the moved files count
    report = {category: 0 for category in EXTENSION_MAP.keys()}
    report["Others"] = 0

    # Iterate through all items in the directory
    for item in path.iterdir():
        # Skip directories, process files only
        if item.is_dir():
            continue

        file_extension = item.suffix.lower()
        moved = False

        for category, extensions in EXTENSION_MAP.items():
            if file_extension in extensions:
                # Create category directory if it doesn't exist
                category_dir = path / category
                category_dir.mkdir(exist_ok=True)

                # Move file
                shutil.move(str(item), str(category_dir / item.name))
                report[category] += 1
                moved = True
                break

        # If the extension doesn't match any category
        if not moved:
            others_dir = path / "Others"
            others_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(others_dir / item.name))
            report["Others"] += 1

    # Display the final execution report
    display_report(report, target_path)


def display_report(report: dict, target_path: str):
    """
    Displays a structured, colorful summary table of the sorting operation using Rich.
    """
    console.print(
        f"\n[bold green]✔ Operation completed successfully![/] Target folder: [yellow]{target_path}[/]\n"
    )

    table = Table(title="File Sorting Summary Report", title_style="bold magenta")
    table.add_column("Category", justify="left", style="cyan", no_wrap=True)
    table.add_column("Moved Files Count", justify="center", style="green")

    total_files = 0
    for category, count in report.items():
        if count > 0:
            table.add_row(category, str(count))
            total_files += count

    if total_files == 0:
        console.print("[yellow]No files were found to organize.[/]")
    else:
        table.add_section()
        table.add_row("[bold]Total Organized Files[/]", f"[bold gold1]{total_files}[/]")
        console.print(table)


if __name__ == "__main__":
    console.print("[bold blue]=== Welcome to Smart File Organizer ===[/]")
    user_input = input("Please enter the folder path to organize: ").strip()
    sort_directory(user_input)
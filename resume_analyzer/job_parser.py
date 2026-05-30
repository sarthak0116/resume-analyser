"""
Loads and validates the job description from either a raw string or a .txt file path.
"""

import sys
from pathlib import Path

from rich.console import Console

console = Console()


def load_job_description(job_desc_input: str) -> str:
    """
    Accept either:
    - A path to a .txt file  → read and return its contents
    - A raw string           → return as-is

    Raises SystemExit on empty or unreadable input.
    """
    if not job_desc_input or not job_desc_input.strip():
        console.print("[bold red]Error:[/bold red] Job description is empty.")
        sys.exit(1)

    path = Path(job_desc_input.strip())

    # Treat as a file path only when it ends with .txt and the file exists
    if path.suffix.lower() == ".txt":
        if not path.exists():
            console.print(f"[bold red]Error:[/bold red] Job description file not found: {path}")
            sys.exit(1)
        try:
            text = path.read_text(encoding="utf-8").strip()
        except Exception as exc:
            console.print(f"[bold red]Error:[/bold red] Could not read job description file: {exc}")
            sys.exit(1)

        if not text:
            console.print("[bold red]Error:[/bold red] Job description file is empty.")
            sys.exit(1)

        return text

    # Otherwise treat the whole input as the raw job description string
    return job_desc_input.strip()

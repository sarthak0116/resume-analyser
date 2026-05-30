"""
Extracts plain text from a PDF resume using pdfplumber.
"""

import sys
from pathlib import Path

import pdfplumber
from rich.console import Console

console = Console()


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract and return all text from a PDF file.

    Raises SystemExit on unreadable or missing files.
    """
    path = Path(pdf_path)

    if not path.exists():
        console.print(f"[bold red]Error:[/bold red] File not found: {pdf_path}")
        sys.exit(1)

    if path.suffix.lower() != ".pdf":
        console.print(f"[bold red]Error:[/bold red] Expected a .pdf file, got: {path.suffix}")
        sys.exit(1)

    try:
        pages_text: list[str] = []
        with pdfplumber.open(str(path)) as pdf:
            if not pdf.pages:
                console.print("[bold red]Error:[/bold red] The PDF has no pages.")
                sys.exit(1)

            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    pages_text.append(text)

        full_text = "\n".join(pages_text).strip()

        if not full_text:
            console.print("[bold red]Error:[/bold red] Could not extract any text from the PDF. "
                          "It may be scanned or image-based.")
            sys.exit(1)

        return full_text

    except Exception as exc:
        console.print(f"[bold red]Error:[/bold red] Failed to read PDF: {exc}")
        sys.exit(1)

"""
resume_analyzer — entry point

Usage:
    python main.py --resume path/to/resume.pdf --job-desc "Minimum qualifications: ..."
    python main.py --resume path/to/resume.pdf --job-desc path/to/job.txt
"""

import argparse
import sys

from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from pdf_extractor import extract_text_from_pdf
from job_parser import load_job_description
from matcher import (
    extract_skills,
    extract_required_experience,
    extract_claimed_experience,
    extract_required_education,
    extract_claimed_education,
    education_meets_requirement,
)
from scorer import compute_score
from reporter import print_report

console = Console()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="resume_analyzer",
        description="Analyze a PDF resume against a job description and get actionable feedback.",
    )
    parser.add_argument(
        "--resume",
        required=True,
        metavar="PATH",
        help="Path to the PDF resume file.",
    )
    parser.add_argument(
        "--job-desc",
        required=True,
        metavar="TEXT_OR_PATH",
        help="Job description as a raw string or path to a .txt file.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
        console=console,
    ) as progress:

        # Step 1 — Load inputs
        task = progress.add_task("Loading resume PDF...", total=None)
        resume_text = extract_text_from_pdf(args.resume)
        progress.update(task, description="Loading job description...")
        job_text = load_job_description(args.job_desc)

        # Step 2 — Extract skills
        progress.update(task, description="Extracting skills from resume...")
        resume_skills = extract_skills(resume_text)

        progress.update(task, description="Extracting skills from job description...")
        job_skills = extract_skills(job_text)

        # Step 3 — Extract experience & education
        progress.update(task, description="Analyzing experience and education requirements...")
        required_years = extract_required_experience(job_text)
        claimed_years = extract_claimed_experience(resume_text)
        experience_met = (
            claimed_years is not None and required_years is not None and claimed_years >= required_years
        ) if required_years is not None else True

        required_education = extract_required_education(job_text)
        claimed_education = extract_claimed_education(resume_text)
        education_met = education_meets_requirement(claimed_education, required_education)

        # Step 4 — Score
        progress.update(task, description="Computing score...")
        breakdown = compute_score(
            resume_skills=resume_skills,
            job_skills=job_skills,
            required_years=required_years,
            claimed_years=claimed_years,
            experience_met=experience_met,
            required_education=required_education,
            claimed_education=claimed_education,
            education_met=education_met,
        )

    # Step 5 — Report
    print_report(breakdown)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted.[/yellow]")
        sys.exit(0)

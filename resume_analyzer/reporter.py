"""
Terminal output using Rich.

Prints:
  1. Big score display with color coding
  2. Score breakdown panel
  3. Matched skills table (green checkmarks)
  4. Missing skills table (red ✗) with actionable suggestions
  5. One-line verdict
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

from scorer import ScoreBreakdown

console = Console()

# ---------------------------------------------------------------------------
# Skill-specific suggestions for missing skills
# ---------------------------------------------------------------------------
SKILL_SUGGESTIONS: dict[str, str] = {
    "python":           "Add Python projects to GitHub; highlight scripting or automation work.",
    "javascript":       "Build a small JS project (e.g., a to-do app) and link it on your resume.",
    "typescript":       "Convert an existing JS project to TypeScript and mention it.",
    "java":             "Highlight any Java coursework, Android projects, or Spring Boot APIs.",
    "c++":              "Mention competitive programming, game dev, or systems projects in C++.",
    "go":               "Build a small CLI tool or REST API in Go and add it to your portfolio.",
    "rust":             "Contribute to an open-source Rust project or write a blog post about it.",
    "ruby":             "Build a Rails CRUD app and deploy it to Heroku or Render.",
    "php":              "Add a Laravel or WordPress project to demonstrate PHP experience.",
    "swift":            "Publish a simple iOS app to the App Store or TestFlight.",
    "kotlin":           "Build an Android app with Kotlin and list it under projects.",
    "scala":            "Highlight any Spark or functional programming work done in Scala.",
    "shell":            "Write and share automation scripts (cron jobs, deploy scripts, etc.).",
    "react":            "Build a React SPA and deploy it on Vercel; link it on your resume.",
    "angular":          "Create an Angular dashboard project and push it to GitHub.",
    "vue":              "Build a Vue.js app and deploy it; mention component-based architecture.",
    "node.js":          "Build a REST API with Express/Node and document it with Swagger.",
    "express":          "Add an Express.js REST API project to your portfolio.",
    "django":           "Build a Django web app with authentication and deploy it.",
    "flask":            "Create a Flask microservice or REST API and add it to GitHub.",
    "fastapi":          "Build a FastAPI service with async endpoints and OpenAPI docs.",
    "spring":           "Develop a Spring Boot REST API and highlight it in your experience.",
    "next.js":          "Build a Next.js app with SSR/SSG and deploy it on Vercel.",
    "sql":              "Practice SQL on LeetCode or Mode Analytics; add a data project.",
    "mongodb":          "Build a CRUD app with MongoDB Atlas and Mongoose.",
    "redis":            "Add Redis caching to an existing project and document the improvement.",
    "elasticsearch":    "Set up an ELK stack locally and index sample data.",
    "cassandra":        "Complete DataStax Academy's free Cassandra course.",
    "dynamodb":         "Build a serverless app on AWS using DynamoDB and Lambda.",
    "aws":              "Get AWS Cloud Practitioner certified; add an AWS project to your resume.",
    "azure":            "Complete AZ-900 (Azure Fundamentals) and deploy a small app.",
    "gcp":              "Complete Google Cloud's Associate Cloud Engineer path.",
    "docker":           "Containerize an existing project with Docker and push to Docker Hub.",
    "kubernetes":       "Deploy a multi-container app on a local Minikube cluster.",
    "terraform":        "Write Terraform configs to provision cloud infra and add to GitHub.",
    "ansible":          "Automate a server setup with an Ansible playbook.",
    "jenkins":          "Set up a Jenkins pipeline for a GitHub project.",
    "github actions":   "Add a CI/CD workflow (.github/workflows) to one of your repos.",
    "ci/cd":            "Set up automated testing and deployment for a project.",
    "linux":            "Use Linux daily; highlight sysadmin tasks or shell scripting.",
    "machine learning": "Complete a Kaggle competition and add the notebook to your profile.",
    "deep learning":    "Build a neural network with PyTorch or TensorFlow on a public dataset.",
    "tensorflow":       "Complete TensorFlow's official tutorials and add a project.",
    "pytorch":          "Build an image classifier with PyTorch and publish the notebook.",
    "pandas":           "Add a data analysis project using pandas to your GitHub.",
    "numpy":            "Highlight numerical computing work in projects or coursework.",
    "scikit-learn":     "Build and evaluate an ML model with scikit-learn on a public dataset.",
    "spark":            "Complete Databricks' free Spark training and add a big-data project.",
    "hadoop":           "Set up a local Hadoop cluster and run a MapReduce job.",
    "tableau":          "Create a public Tableau dashboard on Tableau Public.",
    "power bi":         "Build a Power BI report and share it; mention it in your resume.",
    "git":              "Ensure your GitHub profile is active with regular commits.",
    "agile":            "Highlight sprint participation, standups, or Jira usage in past roles.",
    "rest api":         "Build and document a RESTful API; add Swagger/OpenAPI docs.",
    "graphql":          "Add a GraphQL API to an existing project or build a new one.",
    "microservices":    "Refactor a monolith into services and describe the architecture.",
    "system design":    "Study 'Designing Data-Intensive Applications'; practice on Excalidraw.",
    "testing":          "Add unit and integration tests to a project; aim for >80% coverage.",
    "security":         "Complete OWASP Top 10 training; add security hardening to a project.",
    "communication":    "Highlight presentations, documentation, or cross-team collaboration.",
    "leadership":       "Mention any team lead, mentoring, or project ownership experience.",
    "project management": "Get a PMP or Scrum certification; highlight delivery milestones.",
    "problem solving":  "Add competitive programming profiles (LeetCode, HackerRank) to resume.",
    "collaboration":    "Highlight cross-functional projects or open-source contributions.",
    "mentoring":        "Mention any junior developer mentoring or knowledge-sharing sessions.",
    "data analysis":    "Add a data analysis project with clear insights and visualizations.",
    "excel":            "Highlight advanced Excel usage (pivot tables, VLOOKUP, macros).",
}

DEFAULT_SUGGESTION = "Research this skill, complete an online course, and add a project to your portfolio."


def _score_color(score: int) -> str:
    if score >= 75:
        return "bold green"
    if score >= 50:
        return "bold yellow"
    return "bold red"


def _verdict(breakdown: ScoreBreakdown) -> str:
    score = breakdown.total
    top_missing = sorted(breakdown.missing_skills)[:3]
    missing_str = ", ".join(top_missing) if top_missing else ""

    if score >= 75:
        return "Strong match — your profile aligns well with this role."
    if score >= 50:
        focus = f" — focus on {missing_str}" if missing_str else ""
        return f"Partial match{focus}."
    focus = f" — prioritize {missing_str}" if missing_str else ""
    return f"Weak match{focus}. Significant gaps to address."


def print_report(breakdown: ScoreBreakdown) -> None:
    """Render the full analysis report to the terminal."""

    console.print()

    # ------------------------------------------------------------------
    # 1. Score display
    # ------------------------------------------------------------------
    color = _score_color(breakdown.total)
    score_text = Text(f"  {breakdown.total} / 100  ", style=color, justify="center")
    console.print(Panel(score_text, title="[bold]Resume Match Score[/bold]", expand=False, padding=(1, 4)))

    # ------------------------------------------------------------------
    # 2. Score breakdown
    # ------------------------------------------------------------------
    breakdown_table = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    breakdown_table.add_column("Category", style="bold")
    breakdown_table.add_column("Score", justify="right")
    breakdown_table.add_column("Detail")

    # Skills row
    skill_pct = f"{breakdown.skill_score:.1f} / 60"
    skill_detail = (
        f"{len(breakdown.matched_skills)} of {len(breakdown.job_skills)} required skills matched"
        if breakdown.job_skills
        else "No specific skills required"
    )
    breakdown_table.add_row("Skills (60%)", skill_pct, skill_detail)

    # Experience row
    exp_pct = f"{breakdown.experience_score:.1f} / 25"
    if breakdown.required_years is None:
        exp_detail = "No experience requirement stated"
    else:
        claimed_str = f"{breakdown.claimed_years}+" if breakdown.claimed_years else "not stated"
        req_str = f"{breakdown.required_years}+"
        status = "[green]✓ Met[/green]" if breakdown.experience_met else "[red]✗ Not met[/red]"
        exp_detail = f"Required: {req_str} yrs | Claimed: {claimed_str} yrs  {status}"
    breakdown_table.add_row("Experience (25%)", exp_pct, exp_detail)

    # Education row
    edu_pct = f"{breakdown.education_score:.1f} / 15"
    if breakdown.required_education is None:
        edu_detail = "No education requirement stated"
    else:
        claimed_edu = breakdown.claimed_education or "not stated"
        status = "[green]✓ Met[/green]" if breakdown.education_met else "[red]✗ Not met[/red]"
        edu_detail = f"Required: {breakdown.required_education} | Claimed: {claimed_edu}  {status}"
    breakdown_table.add_row("Education (15%)", edu_pct, edu_detail)

    console.print(Panel(breakdown_table, title="[bold]Score Breakdown[/bold]", padding=(0, 1)))

    # ------------------------------------------------------------------
    # 3. Matched skills table
    # ------------------------------------------------------------------
    if breakdown.matched_skills:
        matched_table = Table(
            title="Matched Skills",
            box=box.ROUNDED,
            show_lines=False,
            header_style="bold green",
        )
        matched_table.add_column("", width=3)
        matched_table.add_column("Skill", style="green")

        for skill in sorted(breakdown.matched_skills):
            matched_table.add_row("[green]✓[/green]", skill)

        console.print(matched_table)
    else:
        console.print("[yellow]No required skills matched.[/yellow]")

    console.print()

    # ------------------------------------------------------------------
    # 4. Missing skills table
    # ------------------------------------------------------------------
    if breakdown.missing_skills:
        missing_table = Table(
            title="Missing Skills",
            box=box.ROUNDED,
            show_lines=True,
            header_style="bold red",
        )
        missing_table.add_column("", width=3)
        missing_table.add_column("Skill", style="red", no_wrap=True)
        missing_table.add_column("What to do", style="dim")

        for skill in sorted(breakdown.missing_skills):
            suggestion = SKILL_SUGGESTIONS.get(skill, DEFAULT_SUGGESTION)
            missing_table.add_row("[red]✗[/red]", skill, suggestion)

        console.print(missing_table)
    else:
        console.print("[green]No missing skills — you match all required skills.[/green]")

    console.print()

    # ------------------------------------------------------------------
    # 5. Verdict
    # ------------------------------------------------------------------
    verdict = _verdict(breakdown)
    color = _score_color(breakdown.total)
    console.print(Panel(f"[{color}]{verdict}[/{color}]", title="[bold]Verdict[/bold]", expand=False))
    console.print()

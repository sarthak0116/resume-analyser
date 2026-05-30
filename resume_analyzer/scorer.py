"""
Scoring logic.

Weights:
  60% — skill overlap  (matched skills / required skills)
  25% — experience     (claimed years >= required years)
  15% — education      (claimed level >= required level)

Final score is 0–100 (integer).
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class ScoreBreakdown:
    total: int                          # 0–100
    skill_score: float                  # 0–60
    experience_score: float             # 0–25
    education_score: float              # 0–15

    matched_skills: set[str]
    missing_skills: set[str]
    resume_skills: set[str]
    job_skills: set[str]

    required_years: Optional[float]
    claimed_years: Optional[float]
    experience_met: bool

    required_education: Optional[str]
    claimed_education: Optional[str]
    education_met: bool


def compute_score(
    resume_skills: set[str],
    job_skills: set[str],
    required_years: Optional[float],
    claimed_years: Optional[float],
    experience_met: bool,
    required_education: Optional[str],
    claimed_education: Optional[str],
    education_met: bool,
) -> ScoreBreakdown:
    """
    Compute the overall match score and return a full breakdown.
    """
    matched_skills = resume_skills & job_skills
    missing_skills = job_skills - resume_skills

    # --- Skill score (0–60) ---
    if job_skills:
        skill_ratio = len(matched_skills) / len(job_skills)
    else:
        skill_ratio = 1.0  # no skills required → full marks
    skill_score = round(skill_ratio * 60, 2)

    # --- Experience score (0–25) ---
    if required_years is None:
        # No requirement stated → full marks
        experience_score = 25.0
    else:
        experience_score = 25.0 if experience_met else 0.0

    # --- Education score (0–15) ---
    if required_education is None:
        education_score = 15.0
    else:
        education_score = 15.0 if education_met else 0.0

    total = min(100, int(round(skill_score + experience_score + education_score)))

    return ScoreBreakdown(
        total=total,
        skill_score=skill_score,
        experience_score=experience_score,
        education_score=education_score,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        resume_skills=resume_skills,
        job_skills=job_skills,
        required_years=required_years,
        claimed_years=claimed_years,
        experience_met=experience_met,
        required_education=required_education,
        claimed_education=claimed_education,
        education_met=education_met,
    )

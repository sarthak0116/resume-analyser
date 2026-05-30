"""
Core matching pipeline:
- Extract skills from text via spaCy noun chunks + rapidfuzz
- Extract required/claimed years of experience via regex
- Extract education requirements and claimed education level
"""

import re
from typing import Optional

import spacy
from rapidfuzz import fuzz

from skills import SKILL_TAXONOMY

# ---------------------------------------------------------------------------
# spaCy model — loaded once at import time
# ---------------------------------------------------------------------------
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    raise SystemExit(
        "[Error] spaCy model 'en_core_web_sm' not found.\n"
        "Run:  python -m spacy download en_core_web_sm"
    )

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
FUZZY_THRESHOLD = 82          # minimum rapidfuzz score to count as a match

EDUCATION_LEVELS = {
    "phd":        ["phd", "ph.d", "doctorate", "doctoral"],
    "master":     ["master", "masters", "msc", "m.s.", "m.s", "mba", "m.eng", "m.tech"],
    "bachelor":   ["bachelor", "bachelors", "bsc", "b.s.", "b.s", "b.e.", "b.tech", "undergraduate", "b.a."],
    "associate":  ["associate", "associates", "a.s.", "a.a."],
    "high school": ["high school", "ged", "secondary school", "diploma"],
}

# Ordered from highest to lowest for comparison
EDUCATION_ORDER = ["phd", "master", "bachelor", "associate", "high school"]

# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _candidate_tokens(text: str) -> list[str]:
    """
    Return a deduplicated list of candidate strings from the text:
    individual tokens + noun chunks (lowercased, stripped).
    """
    doc = nlp(text)
    candidates: list[str] = []

    for token in doc:
        if not token.is_stop and not token.is_punct and len(token.text.strip()) > 1:
            candidates.append(token.text.lower().strip())

    for chunk in doc.noun_chunks:
        chunk_text = chunk.text.lower().strip()
        if len(chunk_text) > 1:
            candidates.append(chunk_text)

    # Also add the full lowercased text for substring matching
    candidates.append(text.lower())

    return list(dict.fromkeys(candidates))  # preserve order, deduplicate


def _fuzzy_match_skill(candidate: str, variants: list[str]) -> bool:
    """Return True if candidate fuzzy-matches any variant above the threshold."""
    for variant in variants:
        # Exact substring check first (fast path)
        if variant in candidate or candidate in variant:
            return True
        score = fuzz.token_set_ratio(candidate, variant)
        if score >= FUZZY_THRESHOLD:
            return True
    return False


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def extract_skills(text: str) -> set[str]:
    """
    Return the set of canonical skill names found in *text*.
    Uses spaCy noun chunks + rapidfuzz against SKILL_TAXONOMY.
    """
    candidates = _candidate_tokens(text)
    found: set[str] = set()

    for canonical, variants in SKILL_TAXONOMY.items():
        for candidate in candidates:
            if _fuzzy_match_skill(candidate, variants):
                found.add(canonical)
                break  # no need to check more candidates for this skill

    return found


def extract_required_experience(text: str) -> Optional[float]:
    """
    Parse the minimum years of experience required from job description text.
    Handles patterns like:
      "2+ years", "3 years of experience", "at least 5 years", "2-4 years"
    Returns the lower bound as a float, or None if not found.
    """
    patterns = [
        r"(\d+(?:\.\d+)?)\s*\+\s*years?",                          # 2+ years
        r"at\s+least\s+(\d+(?:\.\d+)?)\s+years?",                  # at least 3 years
        r"minimum\s+(?:of\s+)?(\d+(?:\.\d+)?)\s+years?",           # minimum of 2 years
        r"(\d+(?:\.\d+)?)\s*[-–]\s*\d+\s+years?",                  # 2-4 years (take lower)
        r"(\d+(?:\.\d+)?)\s+years?\s+of\s+(?:relevant\s+)?experience",  # 3 years of experience
        r"experience\s+of\s+(\d+(?:\.\d+)?)\s+years?",             # experience of 2 years
        r"(\d+(?:\.\d+)?)\s+years?\s+(?:professional\s+)?experience",   # 5 years experience
    ]
    text_lower = text.lower()
    for pattern in patterns:
        match = re.search(pattern, text_lower)
        if match:
            return float(match.group(1))
    return None


def extract_claimed_experience(text: str) -> Optional[float]:
    """
    Parse the years of experience claimed in a resume.
    Looks for patterns like "5 years of experience", "3+ years", etc.
    Returns the highest value found, or None.
    """
    patterns = [
        r"(\d+(?:\.\d+)?)\s*\+?\s*years?\s+of\s+(?:relevant\s+|professional\s+)?experience",
        r"(\d+(?:\.\d+)?)\s*\+\s*years?",
        r"over\s+(\d+(?:\.\d+)?)\s+years?",
        r"more\s+than\s+(\d+(?:\.\d+)?)\s+years?",
        r"(\d+(?:\.\d+)?)\s+years?\s+(?:professional\s+)?experience",
    ]
    text_lower = text.lower()
    values: list[float] = []
    for pattern in patterns:
        for match in re.finditer(pattern, text_lower):
            val = float(match.group(1))
            if val <= 50:  # sanity cap
                values.append(val)
    return max(values) if values else None


def extract_required_education(text: str) -> Optional[str]:
    """
    Detect the minimum education level required in the job description.
    Returns a canonical level key or None.
    """
    text_lower = text.lower()
    for level in EDUCATION_ORDER:
        for keyword in EDUCATION_LEVELS[level]:
            if keyword in text_lower:
                return level
    return None


def extract_claimed_education(text: str) -> Optional[str]:
    """
    Detect the highest education level mentioned in the resume.
    Returns a canonical level key or None.
    """
    text_lower = text.lower()
    for level in EDUCATION_ORDER:
        for keyword in EDUCATION_LEVELS[level]:
            if keyword in text_lower:
                return level
    return None


def education_meets_requirement(claimed: Optional[str], required: Optional[str]) -> bool:
    """
    Return True if the claimed education level is >= the required level.
    If either is None, return True (benefit of the doubt).
    """
    if required is None or claimed is None:
        return True
    claimed_idx = EDUCATION_ORDER.index(claimed) if claimed in EDUCATION_ORDER else len(EDUCATION_ORDER)
    required_idx = EDUCATION_ORDER.index(required) if required in EDUCATION_ORDER else len(EDUCATION_ORDER)
    return claimed_idx <= required_idx  # lower index = higher degree

import re
from collections.abc import Iterable


def normalize_skill(skill: str) -> str:
    """Normalize a skill name for consistent comparison."""
    if not isinstance(skill, str):
        return ""

    return re.sub(r"\s+", " ", skill.strip().lower())


def normalize_skills(skills: Iterable[str]) -> list[str]:
    """Normalize skills and remove empty values and duplicates."""
    if skills is None:
        return []

    normalized = {
        normalize_skill(skill)
        for skill in skills
        if isinstance(skill, str)
    }

    return sorted(skill for skill in normalized if skill)

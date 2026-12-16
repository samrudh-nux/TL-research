from talentlens.preprocessing.skills import normalize_skill, normalize_skills


def test_normalize_skill():
    assert normalize_skill("  Python  ") == "python"
    assert normalize_skill("Machine   Learning") == "machine learning"


def test_normalize_skills():
    assert normalize_skills(["Python", " python ", "SQL", ""]) == ["python", "sql"]


def test_empty_skills():
    assert normalize_skills([]) == []

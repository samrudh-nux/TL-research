from talentlens.models.role_classifier import build_role_classifier


def test_classifier_trains_and_predicts():
    texts = [
        "python sql excel data analysis",
        "sql excel reporting dashboards",
        "python fastapi backend api",
        "python django databases backend",
        "javascript react html css",
        "javascript typescript frontend react",
    ]

    labels = [
        "Data Analyst",
        "Data Analyst",
        "Backend Developer",
        "Backend Developer",
        "Frontend Developer",
        "Frontend Developer",
    ]

    model = build_role_classifier()
    model.fit(texts, labels)

    predictions = model.predict([
        "python sql data reporting",
        "javascript react frontend",
    ])

    assert len(predictions) == 2
    assert set(predictions).issubset(set(labels))

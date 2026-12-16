import sys
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "public_src"))

from talentlens.preprocessing.skills import normalize_skills
from talentlens.models.role_classifier import build_role_classifier
from talentlens.evaluation.metrics import classification_metrics


def main():
    data_path = Path(__file__).resolve().parent / "sample_jobs.csv"
    jobs = pd.read_csv(data_path)

    jobs["skills_text"] = jobs["skills"].apply(
        lambda value: " ".join(normalize_skills(str(value).split(",")))
    )

    X = jobs["skills_text"]
    y = jobs["job_title"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.5,
        random_state=42,
        stratify=y,
    )

    model = build_role_classifier()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("TALENTLENS - SYNTHETIC DEMONSTRATION")
    print("=" * 45)
    print(f"Training examples: {len(X_train)}")
    print(f"Test examples: {len(X_test)}")
    print("\nEvaluation metrics:")

    for metric, score in classification_metrics(y_test, predictions).items():
        print(f"{metric}: {score:.4f}")

    print("\nSample predictions:")
    for text, actual, predicted in zip(X_test, y_test, predictions):
        print(f"Actual: {actual} | Predicted: {predicted}")


if __name__ == "__main__":
    main()

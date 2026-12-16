# TalentLens

A research-oriented Python project exploring skill-based job data processing and job-role classification.

## Public Implementation

This repository provides a limited, reproducible implementation containing:

- Skill preprocessing: normalization and deduplication of skill names.
- Role classification: a TF-IDF and Logistic Regression pipeline.
- Evaluation: accuracy, balanced accuracy, macro F1, and weighted F1.
- Tests: basic tests for preprocessing and model functionality.
- Synthetic demonstration: an example workflow using illustrative data.

## Technology

- Python 3.12+
- Pandas
- Scikit-learn
- Joblib
- Pytest
- uv

## Getting Started

Install dependencies:

    uv sync

Run the demonstration:

    uv run python examples/run_demo.py

Run tests:

    uv run pytest -v

## Evaluation Disclaimer

The demonstration uses synthetic data and a very small test set. Its metrics illustrate software functionality only, not real-world performance or research results.

## Research Boundary

This repository is a selected public implementation, not the complete research workspace.

Private datasets, candidate information, human annotations, benchmark materials, unpublished experimental procedures, research findings, and private model artifacts are intentionally excluded.

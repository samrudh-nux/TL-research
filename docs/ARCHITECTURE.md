# TalentLens — Public Implementation Architecture

## Overview

TalentLens is a research-oriented project exploring skill-based job data processing and job-role classification.

This repository contains a limited, reproducible public implementation. It is not the complete research workspace.

## Architecture

### 1. Preprocessing
Location: `public_src/talentlens/preprocessing/`

- Normalizes skill names.
- Removes duplicate and empty skill entries.
- Provides consistent text inputs.

### 2. Role classification
Location: `public_src/talentlens/models/`

- Uses TF-IDF text features.
- Uses Logistic Regression for classification.
- Provides a reusable Scikit-learn pipeline.

### 3. Evaluation
Location: `public_src/talentlens/evaluation/`

- Accuracy
- Balanced accuracy
- Macro F1
- Weighted F1

### 4. Demonstration
Location: `examples/`

Uses a small synthetic dataset to demonstrate preprocessing, training, prediction, and evaluation.

### 5. Tests
Location: `tests/`

Tests skill normalization and model training and prediction.

## Reproducibility

Requirements: Python 3.12 or newer.

Install dependencies:

    uv sync

Run demonstration:

    uv run python examples/run_demo.py

Run tests:

    uv run pytest -v

## Research boundary

This public repository intentionally excludes private datasets, human annotations, unpublished experimental procedures, model artifacts, and detailed research findings.

The synthetic example demonstrates software functionality only. Its metrics should not be interpreted as evidence of real-world model performance.

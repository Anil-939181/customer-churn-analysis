# Telecom Customer Churn Analytics

A small project for predicting customer churn and building retention analytics for a telecom business.

## Summary
This repository contains data processing, modelling experiments, and a dashboard to visualize churn risk. The goal is to produce a reproducible pipeline that trains models, evaluates performance, and surfaces actionable insights for retention.

## Features
- Data cleaning & feature engineering
- Supervised models (logistic regression, tree-based models)
- Model evaluation & explainability
- Streamlit dashboard for churn visualization

## Repository structure
- `app.py` - small app entry (if present)
- `data/` - raw and processed datasets (not tracked)
- `model/` - trained model artifacts (not tracked)
- `notebook/` - exploratory notebooks (customer_churn.ipynb)

## Quickstart
Prerequisites: Python 3.8+ and Git.

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit dashboard (if implemented):

```bash
streamlit run app.py
```

Notes:
- `data/` and `model/` directories are excluded from source control by default to avoid committing large or sensitive files.
- If you have large model files, consider using Git LFS.



## Credit
Created for internal telecom churn experiments. Replace this README with project-specific details as you refine the repo.


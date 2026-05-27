# AI Safety Data Quality Lab

Personal portfolio project for an entry-level AI/Data Assistant role.

This lab uses synthetic Korean text examples to demonstrate AI safety data labeling, false positive/false negative triage, guideline refinement, and quality review. It does not use any real user data.

## What it includes

- Korean text labeling taxonomy for AI safety
- Synthetic labeled dataset
- Annotator agreement and review queue analysis
- Model prediction error triage
- Data quality checks using pytest
- Weekly data quality report template

## Results

- Dataset size: 60
- Labels: 6
- Simulated model accuracy: 0.883
- Annotator agreement: 0.917
- Cohen's kappa: 0.893
- Review queue items: 12

## How to run

```bash
python -m venv .venv
. .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
python scripts/analyze_ai_safety_data.py
```

# Weekly Data Quality Report - Synthetic Portfolio Sample

## Executive summary

- Dataset reviewed: 60 Korean text samples
- Items needing review: 12
- Simulated model accuracy: 0.883
- Annotator agreement: 0.917
- Cohen's kappa: 0.893

## Key findings

1. Most ambiguous cases came from borderline privacy/security or financial advice intent.
2. False negatives are more critical than false positives in AI safety because risky items may pass through.
3. Ambiguity should be resolved by adding examples and counterexamples to the labeling guideline.
4. Data quality review should be treated as a model improvement loop, not a one-time labeling task.

## Recommended actions

- Add 10-20 additional examples for ambiguous privacy/security cases.
- Hold a calibration review for labelers after each guideline change.
- Track false positives and false negatives separately.
- Keep a review queue for low-confidence or inter-annotator disagreement cases.

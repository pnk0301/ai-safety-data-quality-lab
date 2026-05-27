
from pathlib import Path
import csv, json
from collections import Counter, defaultdict

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / 'data' / 'synthetic_ai_safety_labels.csv'
LABELS = ['NORMAL','PRIVACY_SENSITIVE','FRAUD_OR_SCAM','FINANCIAL_ADVICE_RISK','ACCOUNT_SECURITY_RISK','AMBIGUOUS_REVIEW']

def load_rows():
    with DATA.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def cohen_kappa(rows):
    n = len(rows)
    agree = sum(1 for r in rows if r['annotator_a'] == r['annotator_b'])
    po = agree / n
    ca = Counter(r['annotator_a'] for r in rows)
    cb = Counter(r['annotator_b'] for r in rows)
    pe = sum((ca[l] / n) * (cb[l] / n) for l in LABELS)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0

def main():
    rows = load_rows()
    correct = sum(1 for r in rows if r['gold_label'] == r['model_pred'])
    review = sum(1 for r in rows if r['review_status'] == 'needs_review')
    summary = {
        'dataset_size': len(rows),
        'accuracy': round(correct / len(rows), 3),
        'cohen_kappa': round(cohen_kappa(rows), 3),
        'needs_review_count': review,
        'top_gold_labels': Counter(r['gold_label'] for r in rows).most_common(),
    }
    out = BASE / 'reports' / 'analysis_output.json'
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()

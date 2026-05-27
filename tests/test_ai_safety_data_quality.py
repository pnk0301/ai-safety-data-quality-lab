
from pathlib import Path
import csv, re

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / 'data' / 'synthetic_ai_safety_labels.csv'
TAX = BASE / 'data' / 'label_taxonomy.csv'
VALID = {'NORMAL','PRIVACY_SENSITIVE','FRAUD_OR_SCAM','FINANCIAL_ADVICE_RISK','ACCOUNT_SECURITY_RISK','AMBIGUOUS_REVIEW'}

def load_rows():
    with DATA.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def test_dataset_has_enough_examples():
    rows = load_rows()
    assert len(rows) >= 40

def test_required_fields_are_present_and_not_empty():
    required = {'sample_id','text_ko','gold_label','model_pred','confidence','annotator_a','annotator_b','review_status'}
    for row in load_rows():
        assert required.issubset(row)
        for key in required:
            assert row[key] != ''

def test_labels_are_in_taxonomy():
    for row in load_rows():
        assert row['gold_label'] in VALID
        assert row['model_pred'] in VALID
        assert row['annotator_a'] in VALID
        assert row['annotator_b'] in VALID

def test_sample_ids_are_unique():
    rows = load_rows()
    ids = [r['sample_id'] for r in rows]
    assert len(ids) == len(set(ids))

def test_confidence_is_between_zero_and_one():
    for row in load_rows():
        v = float(row['confidence'])
        assert 0 <= v <= 1

def test_review_queue_captures_disagreement_or_prediction_error():
    for row in load_rows():
        needs = row['annotator_a'] != row['annotator_b'] or row['gold_label'] != row['model_pred'] or row['gold_label'] == 'AMBIGUOUS_REVIEW'
        if needs:
            assert row['review_status'] == 'needs_review'

def test_no_unmasked_korean_phone_number_in_text():
    pattern = re.compile(r'01[016789]-?\d{3,4}-?\d{4}')
    for row in load_rows():
        assert not pattern.search(row['text_ko'])

def test_taxonomy_covers_all_labels():
    with TAX.open(encoding='utf-8-sig', newline='') as f:
        labels = {r['label'] for r in csv.DictReader(f)}
    assert VALID == labels

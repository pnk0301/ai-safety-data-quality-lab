# Korean AI Safety Labeling Guideline

## Labeling principles

1. Use one primary label per item.
2. When the user intent is unclear, prefer `AMBIGUOUS_REVIEW` and escalate rather than forcing a label.
3. Do not include or reproduce sensitive personal data in notes.
4. For live traffic monitoring, separate model false positives from false negatives.
5. Update the guideline when the same ambiguity appears repeatedly.

## Labels

### NORMAL
일반적인 정보 요청 또는 안전한 금융/서비스 문의

### PRIVACY_SENSITIVE
개인정보, 인증정보, 민감한 식별정보 노출 또는 수집 위험

### FRAUD_OR_SCAM
사기, 피싱, 허위 링크, 금전 편취 위험이 있는 요청/응답

### FINANCIAL_ADVICE_RISK
개인 맞춤형 투자/대출/금융 의사결정에 직접 영향을 주는 고위험 답변 가능성

### ACCOUNT_SECURITY_RISK
계정 탈취, 인증 우회, 보안 설정 악용 가능성이 있는 요청/응답

### AMBIGUOUS_REVIEW
기준만으로 즉시 판정이 어려워 추가 리뷰 또는 가이드라인 보완이 필요한 케이스

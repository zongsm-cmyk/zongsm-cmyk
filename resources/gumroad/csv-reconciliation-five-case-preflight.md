# CSV reconciliation preflight for finance and data teams: five key-group checks

A matching row count is not sufficient evidence that a gateway export reconciles to a ledger. Before a month-end import, check unique keys, unmatched records, amount changes, and ambiguous duplicates separately. Never silently drop duplicate transaction IDs.

## Free reproducible Python example

**Try it now (free, no account or payment):** [open the ready-to-run Python demo](csv-reconciliation-five-case-demo.py), then use GitHub’s **Download raw file** button. Save it as `csv-reconciliation-five-case-demo.py` and run:

```sh
python csv-reconciliation-five-case-demo.py
```

Python 3.10+ is required; no dependencies or financial data are needed. The demo uses fictional in-memory CSVs and prints five review outcomes. Expected final line: `5/5 PASS`. You can also copy the identical source below. This is an independent free example, not the full paid toolkit.

```python
from csv import DictReader
from collections import defaultdict
from decimal import Decimal
from io import StringIO

a = """transaction_id,amount
TX-101,100.00
TX-102,75.00
TX-103,50.00
TX-104,20.00
"""
b = """reference,total
TX-101,100.00
TX-102,75.00
TX-102,75.00
TX-104,22.00
TX-105,30.00
"""

def group(data, key, amount):
    out = defaultdict(list)
    for row in DictReader(StringIO(data)):
        out[row[key]].append(Decimal(row[amount]))
    return out

left = group(a, "transaction_id", "amount")
right = group(b, "reference", "total")
results = {}
for k in sorted(left.keys() | right.keys()):
    l, r = left.get(k, []), right.get(k, [])
    if len(l) > 1 or len(r) > 1:
        status = "REVIEW_DUPLICATE"
    elif not l:
        status = "LEDGER_ONLY"
    elif not r:
        status = "GATEWAY_ONLY"
    elif l[0] != r[0]:
        status = "AMOUNT_CHANGED"
    else:
        status = "MATCH"
    results[k] = status
    print(k, status)

assert list(results.values()) == [
    "MATCH", "REVIEW_DUPLICATE", "GATEWAY_ONLY",
    "AMOUNT_CHANGED", "LEDGER_ONLY",
]
print("5/5 PASS")
```

## Observed output (2026-12-06)

```text
TX-101 MATCH
TX-102 REVIEW_DUPLICATE
TX-103 GATEWAY_ONLY
TX-104 AMOUNT_CHANGED
TX-105 LEDGER_ONLY
5/5 PASS
```

The five-case assertion passed in a local Python test of this independent example. TX-104 differs by 2.00; TX-102 requires review rather than an arbitrary match. These are synthetic results, not customer data or a financial audit.

## Before applying this idea to real exports

- Define the same reporting period, currency and transaction status on both sources.
- Map equivalent columns and preserve leading zeros in IDs. Use decimal arithmetic for money.
- Establish a documented amount-tolerance policy and resolve duplicates against original source records.
- Keep original exports intact; reconcile exceptions before importing corrections.
- This minimal example does not validate malformed rows, enforce production-scale limits, normalize dates or currencies, or generate a formal reconciliation report. Do not use it as a production validator without further checks.

## December 7, 2026 — retained candidate verification

A fresh Linux run of the retained v0.3 candidate verified its manifest and passed **47/47 regression tests**. The CLI processed the exact two fictional CSVs above with explicit mapping and zero amount tolerance. Observed counts: matched 1, changed 1, left-only 1, right-only 1, ambiguous duplicate 1. No invalid records or numeric comparisons. Exit 1 is the expected discrepancy signal, not a crash. Both input SHA-256 hashes remained unchanged. JSON, HTML and review CSV outputs were generated; duplicate review remains PENDING. Candidate archive SHA-256: `2e4dc8a694720adaae78ce28af0abd3a9ef9ad0f40346d4915bbf09845932c92`. The delivery archive has not been independently hash-matched.

Engineering portfolio evidence for API/data validation and deterministic reconciliation: isolate duplicate keys instead of guessing a match, use explicit field mappings, preserve inputs and make failures reviewable. This is a synthetic engineering demonstration, not a client engagement or certified financial reconciliation.

## Cost-benefit check before buying

For finance and data teams, at an illustrative labor rate of $40 USD/hour, a one-time $24 USD tool breaks even if it avoids 36 minutes of manual comparison before tax. This is a calculation, not measured savings or a guarantee. Use the free five-case example above to determine whether the workflow fits your exports. The paid toolkit is optional: [review CSV Reconcile Guard, its sample and limitations ($24 USD)](https://mhamedasskoure.gumroad.com/l/lssaj?utm_source=github&utm_medium=organic_resource&utm_campaign=csv_roi_checkout_20261207&utm_content=finance_data_break_even). Seller-owned link.

## Optional paid toolkit — seller disclosure

Askoure Tools publishes CSV Reconcile Guard v0.3, a separate offline Python CLI/optional Tk GUI toolkit with explicit column mapping, numeric tolerance, reusable profiles and JSON/HTML/duplicate-review CSV reports. It reports discrepancies rather than repairing them or certifying accounts. Python 3.10+ required; macOS not verified. The retained v0.3 release candidate passed 47/47 regression tests on each tested Windows and Linux configuration according to its QA record; the live delivery ZIP has not been independently hash-matched in this audit, and full checkout testing remains open.

The free example above is usable independently. If the paid toolkit fits your workflow, review the listing and limitations first: [CSV Reconcile Guard — GUARD20 ($19.20 instead of $24, before applicable taxes, while the code remains valid)](https://mhamedasskoure.gumroad.com/l/lssaj/GUARD20?utm_source=github&utm_medium=organic_resource&utm_campaign=csv_guard_reset4_20261207&utm_content=verified_cli_finance_data_proof).

This is a seller-owned product link, not an independent recommendation. This educational resource was generated with AI assistance and its five-case code example was executed before publication.

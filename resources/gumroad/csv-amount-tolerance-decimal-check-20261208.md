# CSV reconciliation: why amount tolerance must not hide duplicate transaction IDs

For finance analysts and Python data engineers reconciling gateway exports against a ledger, a tolerance policy and a duplicate-key policy solve different problems. A duplicate must be reviewed before any amount comparison; accepting a close amount is not evidence of a valid match.

## A free, runnable example

Python 3.10+; standard library only. All amounts are fictional USD values.

```python
from decimal import Decimal

def classify(left, right, tolerance=Decimal("0.01")):
    if len(left) > 1 or len(right) > 1:
        return "REVIEW_DUPLICATE"
    if not left or not right:
        return "MISSING_SIDE"
    difference = abs(Decimal(left[0]) - Decimal(right[0]))
    return "WITHIN_TOLERANCE" if difference <= tolerance else "AMOUNT_CHANGED"

assert classify(["20.00"], ["20.01"]) == "WITHIN_TOLERANCE"
assert classify(["20.00"], ["20.02"]) == "AMOUNT_CHANGED"
assert classify(["20.00"], ["20.00", "20.00"]) == "REVIEW_DUPLICATE"
assert classify(["20.00"], []) == "MISSING_SIDE"
print("4 assertions passed")
```

Choose the tolerance with your finance team; match currency and reporting period first. Do not use this illustrative function as a complete production reconciliation or accounting certification. It omits input validation and reporting.

## Optional paid toolkit (seller disclosure)

Askoure Tools offers [CSV Reconcile Guard — $24 USD](https://mhamedasskoure.gumroad.com/l/lssaj?utm_source=github&utm_medium=organic_tutorial&utm_campaign=csv_decimal_tolerance_20261208&utm_content=finance_data_validation), an offline Python CSV comparison toolkit. The listing describes its free preview, explicit field mapping and discrepancy reports. The paid toolkit is separate from the example above; review the requirements and limitations before purchase. This is a seller-owned promotional link, not an independent recommendation. No purchase is required to use the example.

This article is an AI-assisted educational engineering demonstration, not a client case study or a claim of measured savings. For a broader free five-case fixture, see [CSV reconciliation preflight](csv-reconciliation-five-case-preflight.md).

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

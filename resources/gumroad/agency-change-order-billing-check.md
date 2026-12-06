# Agency month-end control: approved work that never reached an invoice

For small digital marketing and web agencies. This free worked example is deliberately separate from any paid workbook.

## Copyable reconciliation exercise (fictional, USD)

| Change ID | Approved fee | Approval state | Invoice ID | Billed against change | Cleared against invoice |
|---|---:|---|---|---:|---:|
| C-01 | 90 | Approved | I-01 | 90 | 60 |
| C-02 | 150 | Approved | — | 0 | 0 |
| C-03 | 40 | Pending | — | 0 | 0 |

Review each row separately:

- C-01: approved unbilled = 0; outstanding = 30.
- C-02: approved unbilled = 150; outstanding = 0 (not invoiced yet).
- C-03: pending proposed work = 40; do not count it as approved unbilled or receivable.
- Totals: approved extras 240; billed 90; cleared cash 60; approved unbilled 150; outstanding invoiced 30.

## Reproduce in Excel

Paste the header and rows above into A1:F4 as values (leave the blank invoice IDs blank). In G1 put Approved unbilled, in H1 Outstanding invoiced. In G2 enter `=IF(C2="Approved",B2-E2,0)`; in H2 enter `=E2-F2`. Fill both down through row 4. Sum G2:G4 and H2:H4 independently. Expected: 150 and 30.

This minimal exercise assumes one currency, one change per invoice, no refunds or credits. In actual records use separate invoice and payment tables, unique IDs, cleared-receipt evidence, and flag duplicate IDs, overbilling, overpayment and unallocated payments rather than silently correcting them. Do not treat pending work as an obligation. The arithmetic is a worked example, not a certified accounting system or a test of the full paid workbook.

## Optional paid tool — seller disclosure

I publish Scope to Cash V3.1, a separate macro-free, manual-entry Excel workbook for clients, projects, changes, invoices and payments. If this workflow fits your agency, [buy Scope to Cash V3.1 for $13.30 with SCOPEDEC30](https://mhamedasskoure.gumroad.com/l/scope-to-cash-control-desk/SCOPEDEC30?utm_source=github&utm_medium=organic_resource&utm_campaign=scope_v31_agency_billing_check_20261206&utm_content=approved_unbilled_vs_receivable) instead of $19, before applicable taxes, for the first five uses while available. Check the product requirements and final cart price. No subscription to the product, bank connection, automatic invoicing or guarantee of payment. The free example requires no purchase.

AI-assisted seller-owned educational resource.
# Freelance invoice control: approved work is not cleared cash

For freelance developers, consultants and small agencies: use four linked records rather than a single "paid" checkbox. This independent example is free to copy into Excel, without registration or purchase.

## Worked example (fictional)

| Record | ID | Linked ID | Amount (USD) | State |
|---|---|---|---:|---|
| Change | CH-01 | P-01 | 150 | Approved |
| Invoice | INV-01 | CH-01 | 150 | Issued |
| Receipt | PAY-01 | INV-01 | 100 | Cleared |
| Receipt | PAY-02 | INV-01 | 50 | Pending |

The approved change is three extra hours at $50. The issued invoice is $150, the cleared receipt is $100, and the outstanding balance is $50. The pending receipt is not cash.

## Build your own Excel check

Create Excel tables named Invoices (InvoiceID, Amount) and Payments (PaymentID, InvoiceID, Amount, Status). Use a unique ID for every payment and invoice. In Invoices, add:

- Cleared: `=SUMIFS(Payments[Amount],Payments[InvoiceID],[@InvoiceID],Payments[Status],"Cleared")`
- Outstanding: `=[@Amount]-[@Cleared]`

Use a separate exception column to flag negative outstanding balances, duplicate payment IDs, unknown invoice IDs and any payments missing supporting bank evidence. Do not silently cap overpayments or treat an unallocated receipt as revenue for a particular invoice. Use one currency per reconciliation or reconcile each currency separately. Review credit notes, refunds and taxes according to your actual records; this minimal example does not handle them.

This is a manual example, not a tested Excel workbook or accounting certification. The arithmetic is independently checkable: 150 - 100 = 50.

## Optional paid workbook (seller disclosure)

I publish Scope to Cash V3.1, a separate macro-free Excel workbook with 10 worksheets for clients, projects, change orders, time, invoices, payments and review. It requires manual entry, Microsoft Excel and unique IDs. It does not issue invoices, connect to banks or guarantee client payment. The listing documents the 299-entry limit per input table and existing Excel for the web verification.

[Scope to Cash V3.1 — SCOPEDEC30: $13.30 instead of $19](https://mhamedasskoure.gumroad.com/l/scope-to-cash-control-desk/SCOPEDEC30?utm_source=github&utm_medium=organic_resource&utm_campaign=scope_v31_second_channel_20261206&utm_content=partial_payment_control)

30% discount for the first five uses of this code while available, before applicable taxes. Confirm your cart and final price before paying. The free control above does not require the paid workbook.

This is a seller-owned product link, not an independent endorsement. This resource was prepared with AI assistance.
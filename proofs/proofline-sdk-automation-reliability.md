# Python SDK & Automation Reliability — Engineering Case Study

**Status:** Local SDK contribution candidate; independently verifiable public CRM regression evidence. Not a paid-client case study.

## Challenge

Make API exports predictable and bounded, including multi-page results, empty pages, repeated cursors and early termination. A separate CRM automation example addresses duplicate records, input validation and safe CSV output.

## Proofline Python SDK — implementation

A local candidate adds bounded synchronous and asynchronous export-row iterators to the hand-written client. The change includes regression tests for pagination with filters, empty intermediate pages, exact row limits, typed overflow errors, repeated cursors, page bounds, early closure without extra requests, invalid bounds before HTTP, and sync/async signature parity.

| Evidence | Recorded result |
| --- | --- |
| Local pytest suite | 248 passed; 8 subtests passed |
| Recorded duration | 32.74 seconds |
| Change scope | 4 files; 361 insertions, 2 deletions |
| Generation consistency check | **FAIL** — generated Python API differs |
| Upstream publication / merge | Not established |

Local test-log excerpt (reviewed November 28, 2026):

```text
248 passed, 8 subtests passed in 32.74s
```

The full repository check stopped at `scripts/generate.py --check` with exit status 1. The SDK candidate is not represented as release-ready, deployed, accepted by maintainers or delivered to a paying client.

- Upstream: [prooflinedev/sdk-python](https://github.com/prooflinedev/sdk-python)
- [Public baseline commit](https://github.com/prooflinedev/sdk-python/tree/f31e9bcd7940f97a5f7243b4e6b5e5f9da24a38d)
- Local candidate commit: `77addf58213b99cc64d05273565b054cab49f2aa` (not a public evidence link).
- Local test file: `tests/test_export_rows_http.py`. The candidate patch and its full test logs are not published here; the SDK figures are a documented local result, not independent public CI evidence.

## Public automation proof — CRM webhook to CSV

The separate [CRM reliability proof](../resources/fde/crm-webhook-proof/README.md) covers synthetic event validation, in-memory duplicate detection within one batch, conflicting event IDs, CSV formula-prefix escaping and audit-safe error reporting.

**18/18 offline unit tests passed on Python 3.11 and 3.12** in [GitHub Actions run 40161683500](https://github.com/zongsm-cmyk/zongsm-cmyk/actions/runs/40161683500). Both jobs were independently checked on GitHub. This is not a live CRM deployment or a durable cross-worker idempotency test.

## Apply this approach to your API or automation failure

For one scoped Python, FastAPI, API, JSON, webhook or n8n reliability issue: agree a reproducible failure, acceptance tests and a bounded patch; deliver verification and a concise handover.

[Fixed-scope engineering service — $150 on Contra](https://contra.com/s/YeUP6oqq-fast-api-webhook-and-n8n-reliability-fix-48h) · [Engineering portfolio](../README.md)

Custom implementation begins only after scope, acceptance criteria and a funded milestone are confirmed. No customer ROI or paid delivery is claimed by this case study. AI assistance was used.

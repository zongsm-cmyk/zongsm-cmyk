# Mhamed Askoure

**Python, FastAPI, Webhook & n8n Reliability Engineer | Scoped 24–48h Fixes & Verifiable Proofs**

I help engineering and operations teams isolate and fix failing backend endpoints, webhook pipelines, PostgreSQL bottlenecks, and broken n8n workflows—shipping a clean code patch, reproducible verification tests (`pytest` / `curl` / synthetic webhook payloads), and a clear runbook.

## Direct Scoped Engineering Fix ($100–$150 USD · 24–48h Milestone)

- **Scope:** One failing FastAPI/Python endpoint, webhook handler (HMAC verification, idempotency, retries), slow PostgreSQL query, Pydantic schema/LLM JSON validation error, or broken n8n workflow.
- **Verification:** Reproducible test harness + staging/local pass proof delivered before milestone handoff.
- **How to start:** Email [`zongsm@gmail.com`](mailto:zongsm@gmail.com?subject=Scoped%20Backend%2FWebhook%20Fix) with one sanitized failure or request the [Contra Fixed-Scope Service (starting at $150)](https://contra.com/s/YeUP6oqq-fast-api-webhook-and-n8n-reliability-fix-48h?utm_source=github&utm_medium=profile&utm_campaign=funded_repair_20261202). No upfront fee for a scope discussion. Agree the failure, acceptance test, delivery window and exclusions in writing. For this offer, custom implementation starts only after the agreed fixed-price milestone is fully funded in Contra escrow; an inquiry or unsigned proposal is not funding.
- **Inspect the repair proof first:** [LLM Reliability Rescue — funded repair scope and acceptance criteria](https://github.com/zongsm-cmyk/llm-reliability-rescue-demo#funded-pythonapi-reliability-repair--150-contra) · [Merged JSON fix](https://github.com/zongsm-cmyk/llm-reliability-rescue-demo/pull/5) · [Successful CI](https://github.com/zongsm-cmyk/llm-reliability-rescue-demo/actions/runs/43513079371). Public demo evidence, not a paid-client result.
- **Profiles:** [LinkedIn](https://www.linkedin.com/in/mhamed-askoure-1b02b7438/) · [Contra](https://contra.com/mhamed_askoure_rdcfquvb/work) · [Upwork](https://www.upwork.com/freelancers/~01f95546c501a4254e)

## CSV duplicate keys: why a join can inflate reconciliation totals

**Practical check for finance and data teams — December 12, 2026.** Suppose a fictional gateway export contains transaction TX-301 for $75 once, while the ledger contains the same ID and amount twice. A join on transaction ID returns two matching rows; summing the joined gateway amount then gives $150 instead of the original $75. Neither joined row is evidence of a valid second payment.

Before matching exports:

1. Count occurrences of each transaction ID in each file.
2. Set aside non-unique keys for manual review; do not automatically delete duplicates.
3. Compare unique IDs and amounts separately, preserving both original files.

Try the [free runnable five-case CSV example](resources/gumroad/csv-reconciliation-five-case-preflight.md), which includes an ambiguous duplicate, missing IDs and an amount difference. It requires Python 3.10+ and no real financial data.

**Optional paid toolkit from my store:** [CSV Reconcile Guard — local exception reports ($24 one-time, before applicable taxes)](https://mhamedasskoure.gumroad.com/l/lssaj?utm_source=github&utm_medium=organic_profile_post&utm_campaign=csv_duplicate_keys_20261212&utm_content=duplicate_join_example). Compare mapped CSV columns and review exceptions without modifying source files. Python 3.10+ required; this is a comparison tool, not an accounting certification or automatic repair. The example above is illustrative and independent of purchase.

## CSV reconciliation: when totals match but transactions do not

**Month-end preflight for bookkeepers and data engineers (December 12, 2026).** Two exports can have the same row count and total while individual transactions disagree. Try this fictional example:

| Transaction ID | Gateway USD | Ledger USD | Gateway minus ledger |
| --- | ---: | ---: | ---: |
| TX-201 | 100.00 | 100.00 | 0.00 |
| TX-202 | 75.00 | 70.00 | +5.00 |
| TX-203 | 25.00 | 30.00 | -5.00 |
| Total | 200.00 | 200.00 | 0.00 |

A total-only check passes, but two transactions still need review. Before importing: align reporting periods and currencies, preserve IDs as text, check duplicate keys before matching, then compare amounts per ID using decimal arithmetic. Keep the original exports unchanged.

For a separate runnable example covering missing IDs, amount changes and ambiguous duplicates, use the [free five-case Python preflight](resources/gumroad/csv-reconciliation-five-case-preflight.md). No payment or client data required.

**Optional paid tool (seller disclosure):** [CSV Reconcile Guard](https://mhamedasskoure.gumroad.com/l/lssaj?utm_source=github&utm_medium=organic_profile_post&utm_campaign=csv_equal_totals_20261212) compares mapped CSV columns locally and produces exception reports for review. $24 one-time before applicable taxes; Python 3.10+ required. It does not repair records or certify accounts. I publish this toolkit; the free example is independent.

## PostgreSQL and data engineering

### CSV preflight: preserve leading zeros in transaction IDs

A fictional gateway ID `00042` and ledger ID `42` are different strings. Converting both to integers hides that discrepancy. Preserve IDs as text and review any normalization rule before joining exports.

[Free worked guide](https://askoure-systems.floot.app/guides/csv-reconciliation-preflight?utm_source=github&utm_medium=organic_profile&utm_campaign=csv_id_text_20261212) · [Optional toolkit from my store ($24 before taxes)](https://mhamedasskoure.gumroad.com/l/lssaj?utm_source=github&utm_medium=organic_profile&utm_campaign=csv_id_text_20261212).


- **[CSV reconciliation — reproducible Python data-quality proof](resources/gumroad/csv-reconciliation-five-case-preflight.md)**: run a free five-case example for missing transactions, amount changes and ambiguous duplicates. The retained offline CLI candidate passed 47/47 Linux regression tests on December 7, 2026; the live delivery ZIP hash and full checkout remain unverified. Optional [seller-owned CSV Reconcile Guard toolkit ($24 USD)](https://mhamedasskoure.gumroad.com/l/lssaj?utm_source=github&utm_medium=profile&utm_campaign=agm_execution_20261207&utm_content=data_engineering_proof). Synthetic engineering evidence, not a client audit.

- **[PostgreSQL slow-query audit — $300 fixed scope](https://github.com/zongsm-cmyk/postgresql-query-optimization-benchmark)**: review up to three queries and sanitized execution plans; written report within 48 hours after agreed scope and suitable diagnostics. The public SQL example is illustrative, not measured client performance. Contact [by email](mailto:zongsm@gmail.com?subject=PostgreSQL%20Slow%20Query%20Audit%20-%20%24300) to agree scope and payment before work begins.
- **[Evidence-gated repository repair study](https://github.com/zongsm-cmyk/gemma4-evidence-gated-repair-study)**: published research code and deterministic retrieval-failure simulations supporting a Kaggle paper submission. Not a Gemma inference benchmark, official competition score or evidence of accepted patches.

## Verifiable Live & Open-Source Proofs

- **Live AWS Lambda FastAPI Swagger UI:** https://7hjfrxuwyxgke2h7fqhaubykda0benzq.lambda-url.us-east-1.on.aws/docs
- **[LLM Reliability Rescue Demo](https://github.com/zongsm-cmyk/llm-reliability-rescue-demo)** (`CI` passing · FastAPI + strict Pydantic v2 + explicit error states + 11/11 regression tests)
- **[Agent Runaway Guard Demo](https://github.com/zongsm-cmyk/agent-runaway-guard-demo)** (pre-dispatch tool-loop detection, retry/spend ceilings, deterministic stop conditions)
- **[CRM Webhook Reliability Proof](https://github.com/zongsm-cmyk/zongsm-cmyk/blob/main/resources/fde/crm-webhook-proof/README.md)** (idempotent batch ingestion, CSV formula sanitization, 18/18 Python regression tests)
- **[Python SDK & Automation Reliability — Case Study](proofs/proofline-sdk-automation-reliability.md)** (248 local SDK tests + 8 subtests passed; separate 18/18 public CRM regression tests; SDK generation check unresolved). [Request a funded fixed-scope repair](https://contra.com/s/YeUP6oqq-fast-api-webhook-and-n8n-reliability-fix-48h)
- **[Go-Hybrid Compiler CI Proof](https://github.com/zongsm-cmyk/Go-Hybrid/actions/runs/40126865308)**

---

## What I work on

- AI workflow automation and integration
- Python + FastAPI
- REST APIs, webhooks and system handoffs
- LLM API integrations and structured output reliability
- Agent guardrails, bounded retries and stop conditions
- Pydantic v2 and JSON Schema validation
- Regression testing with pytest
- Docker / AWS Lambda / cloud deployment
- Workflow reliability, observability and failure recovery

## Featured public engineering proof

### [LLM Reliability Rescue](https://github.com/zongsm-cmyk/llm-reliability-rescue-demo)

[![CI](https://github.com/zongsm-cmyk/llm-reliability-rescue-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/zongsm-cmyk/llm-reliability-rescue-demo/actions/workflows/ci.yml)

A self-built public engineering proof for unreliable structured LLM output.

It demonstrates:

- safe JSON extraction without `eval` or fabricated repair
- strict Pydantic v2 validation
- explicit structured error states
- FastAPI endpoints
- Docker support
- AWS Lambda deployment
- **11/11 public regression tests passing**

**Live API docs:**  
https://7hjfrxuwyxgke2h7fqhaubykda0benzq.lambda-url.us-east-1.on.aws/docs

### [Agent Runaway Guard](https://github.com/zongsm-cmyk/agent-runaway-guard-demo)

A runnable public proof for containing common agent failure modes before dispatch.

It focuses on:

- repeated identical tool-call detection
- bounded execution
- projected LLM-spend controls
- explicit stop conditions
- testable guard behavior

### [CRM webhook reliability — offline proof](https://github.com/zongsm-cmyk/zongsm-cmyk/blob/main/resources/fde/crm-webhook-proof/README.md)

A self-contained example of idempotent **single-batch** contact imports, data validation, CSV formula defenses and audit-safe error reporting. **18/18 local Python regression tests passed (25 Oct 2026)**; not a live CRM integration or paid-client reference. [Review the tested source and limitations](https://github.com/zongsm-cmyk/zongsm-cmyk/blob/main/resources/fde/crm-webhook-proof/README.md).

### [Askoure Systems — Commercial Proof Portfolio](https://askoure-systems.floot.app)

A public portfolio of sanitized, real engineering and operations proofs.

Current case studies:

- **[Automation Reliability Proof](https://askoure-systems.floot.app/proof/reliability)** — verified cloud-to-browser acceptance facts, serialization, persistent session continuity, fail-closed binding checks and regression gating.
- **[Connector-First Outreach Operations](https://askoure-systems.floot.app/proof/outreach-ops)** — research → enrichment → one-to-one outreach → booking CTA → reply/bounce monitoring, with clear boundaries between sent state and actual conversion.
- **[Recovery Engineering](https://github.com/zongsm-cmyk/zongsm-cmyk/blob/main/proofs/recovery-engineering.md)** — evidence-led incident isolation that preserves known-good controls instead of rebuilding a healthy core.
- **[Deployment Runtime Verification](https://github.com/zongsm-cmyk/zongsm-cmyk/blob/main/proofs/deployment-runtime-verification.md)** — a real cloud deployment case showing why saved configuration, deployment status and actual serving runtime must be verified separately.
- **[LLM Structured Output Reliability](https://github.com/zongsm-cmyk/zongsm-cmyk/blob/main/proofs/llm-structured-output-reliability.md)** — a focused case study on safe extraction, strict Pydantic contracts, explicit failure states and regression testing for model outputs.

Private implementation details, secrets, session identifiers and proprietary control-stack internals are intentionally not published.

## Free practical resources

- **[Agency change-order billing check](resources/gumroad/agency-change-order-billing-check.md)** — free Excel exercise distinguishing approved unbilled work, receivables and cleared cash; optional Scope to Cash V3.1 offer.

- **[Free freelance partial-payment control](resources/gumroad/freelance-partial-payment-control.md)** — Excel SUMIFS example for separating approved work, invoices and cleared receipts; optional disclosed Scope to Cash V3.1 offer ($13.30 with SCOPEDEC30 while available).

- **[Free Python CSV reconciliation preflight: five key-group checks](resources/gumroad/csv-reconciliation-five-case-preflight.md)** — runnable synthetic finance/data fixture, 5/5 assertion pass, manual-review controls and disclosed optional paid toolkit.

- **[Free SaaS budget comparison: email, social scheduling and cloud prototypes](resources/affiliate/budget-saas-comparison-2026-11-27.md)** — published free-plan limits, use-case recommendations and deployment caveats; includes a clearly disclosed Railway referral link that may earn us a commission on qualifying purchases.
- **[Free n8n workflow export preflight checklist](resources/gumroad/n8n-workflow-export-preflight-checklist.md)** — a practical ten-step manual review of JSON exports, credential rebinding, dependencies and safe client handoff. No signup; optional independent local auditor is clearly disclosed.
- **[Free B2B video ad creative brief](resources/gumroad/b2b-video-ad-creative-brief.md)** — a no-signup 15–30s hook, proof, CTA and media-rights checklist, with transparent links to optional $75/$190 custom video services.
- **[Free overdue-invoice follow-up plan + email sample](resources/gumroad/invoice-followup-5-minute-plan.md)** — a five-minute manual workflow: verify invoice facts, ask for a confirmed payment date, track next action and handle disputes without aggressive templates. No signup; optional clearly disclosed paid kit.
- **[Open-source Landing Page Release Checker (Python)](https://github.com/zongsm-cmyk/zongsm-cmyk/blob/main/resources/LANDING_PAGE_QA_README.md)** — a bounded, read-only 13-check command-line tool for page metadata, server rendering, sitemap discovery, affiliate disclosure, and external-link hygiene; includes executable offline fixtures.
- **[Landing Page Self-Audit — free interactive tool](https://askoure-systems.floot.app/tools/landing-page-audit?src=audit_plan_fit&utm_source=github&utm_medium=profile&utm_campaign=landing_audit_plan_fit_20261212)** — check ten essentials before launching a client landing page. If you are evaluating a paid subscription, use the new plan-fit section to compare contact, funnel, automation-rule and domain requirements before paying. Keep your current platform if it meets your needs. No login required. **Affiliate disclosure:** the linked tool and guide contain referral links; we may receive a commission on eligible purchases.
- **[Choosing a lead-capture plan for your next client project: free plan-fit checker and setup kit](https://askoure-systems.floot.app/guides/systeme-io-free-landing-page?src=github_profile&utm_source=github&utm_medium=profile&utm_campaign=lead_capture_purchase_20261211#plan-fit)** — enter your expected contacts, funnels, automation rules and domains before committing to a paid subscription. Confirm current plan limits with the vendor. The guide includes a free downloadable copy-and-QA kit. **Affiliate disclosure:** we may earn a commission on qualifying purchases via the guide; no purchase is required.
- **[Créer une page de capture gratuite avec systeme.io (français)](https://askoure-systems.floot.app/fr/guide-page-capture-gratuite-systeme-io)** — guide pratique en français, exemples pour indépendants et entreprises de services, modèle et checklist gratuits. L'article précise les liens d'affiliation.
- **[2026 Moroccan blue zellige & small-space decor guide](resources/etsy/2026-moroccan-blue-zellige-small-space-decor-guide.md)** — five renter-friendly wall-art ideas inspired by clearly dated Pinterest trend data, with accurate digital-only disclosures and the [existing Etsy shop](https://www.etsy.com/shop/ALFAROUQWorks).
- **[Free 4×6 / 5×7 printable art printing guide](resources/etsy/small-printable-art-printing-guide.md)** — avoid accidental cropping, choose the matching JPG, understand DPI-versus-image-detail, and see the current [ALFAROUQWorks Etsy shop](https://www.etsy.com/shop/ALFAROUQWorks). Digital downloads only; current shop availability should be checked on Etsy.

## Developer kits — direct checkout

The public engineering proofs are free to inspect. Separate paid downloads are optional and contain reusable assets, setup instructions and/or test examples as described on each listing. The purchase does not include custom deployment or ongoing engineering support.

| Product | Regular price | Current offer | Suitable for |
| --- | ---: | ---: | --- |
| [LLM Reliability Rescue Kit](https://mhamedasskoure.gumroad.com/l/lujvp/EARLY30DEV?utm_source=github&utm_medium=profile&utm_campaign=developer_kits_20261124) | $10 | **$7 with EARLY30DEV** | Python circuit breaker, provider fallback, SQLite dead-letter queue examples and tests. |
| [Agency Tech Master Bundle](https://mhamedasskoure.gumroad.com/l/ktkuv/EARLY30DEV?utm_source=github&utm_medium=profile&utm_campaign=developer_kits_20261124) | $21.90 | **$15.33 with EARLY30DEV** | LLM reliability examples bundled with CleanQuote Excel estimation tools and an agency operations manual. |
| [Automation ROI Scenario Planner](https://mhamedasskoure.gumroad.com/l/automation-roi-scenario-planner-offline/EARLY30DEV?utm_source=github&utm_medium=profile&utm_campaign=developer_kits_20261124) | $9 | **$6.30 with EARLY30DEV** | Offline automation cost/benefit scenarios, CSV export, printable report and pilot brief. |
| [CleanQuote Estimation System](https://mhamedasskoure.gumroad.com/l/hblauc?utm_source=github&utm_medium=profile&utm_campaign=developer_kits_20261124) | $14.90 | Regular price | Excel cost/margin estimator and editable proposal/scope templates. |
| [Freelance Ops Suite](https://mhamedasskoure.gumroad.com/l/freelance-ops-three-pack?utm_source=github&utm_medium=profile&utm_campaign=developer_kits_20261124) | $35 | Regular price | Offline project economics, scope documents, and payment follow-up templates. |
| [AI Business Automation Reliability Kit](https://mhamedasskoure.gumroad.com/l/agxtzr?utm_source=github&utm_medium=profile&utm_campaign=automation_reliability_dec2026) | $39 | Listed price | 15 n8n templates tested with synthetic fixtures, three optional probes and a SQLite ledger. Own n8n instance and manual setup required. |
| [CSV Reconcile Guard](https://mhamedasskoure.gumroad.com/l/lssaj/GUARD20?utm_source=github&utm_medium=profile&utm_campaign=csv_guard_reconciliation_20261206&utm_content=developer_kits_discount) | $24 | **$19.20 with GUARD20** while valid | Offline CSV comparison v0.3 with explicit mapping, numeric tolerance and local reports; retained RC passed 47/47 tests on Windows and Linux, live ZIP hash and complete checkout not verified. |

Coupon `EARLY30DEV` applies only to the three eligible products marked above; it is not a site-wide or engineering-service discount. Confirm applicable taxes and the final payable total at Gumroad checkout. Prefer the bundle over separate purchases when the same included kits are needed; review the included files first.

**Free resources:** [Buyer guide and detailed comparison](https://mhamedasskoure.gumroad.com/product-guide-faq?utm_source=github&utm_medium=profile&utm_campaign=developer_kits_20261124) · [Scope-change checklist](https://mhamedasskoure.gumroad.com/free-scope-change-checklist?utm_source=github&utm_medium=profile&utm_campaign=developer_kits_20261124).


## B2B short-video creative services — optional custom commissions

For founders who need to show their B2B digital product in a short, readable vertical video, Askoure Tools also offers **custom video production**, distinct from the downloadable Python and Excel kits above.

- **[Single B2B Video Ad — $75](https://mhamedasskoure.gumroad.com/l/pgzezs?utm_source=github&utm_medium=profile&utm_campaign=b2b_creative_services_20261124&utm_content=single_video)**: one 15–30 second vertical creative, one revision round; first-cut target after completed brief and payment.
- **[Three-Hook Video Variation Pack — $190](https://mhamedasskoure.gumroad.com/l/ejeuyn?utm_source=github&utm_medium=profile&utm_campaign=b2b_creative_services_20261124&utm_content=three_hook_variations)**: one product narrative with A/B/C opening hooks, one revision round; first-cut target after completed brief and payment.
- **[Free creative brief and A/B/C testing checklist](resources/gumroad/b2b-video-ad-creative-brief.md)**: a free worksheet to determine fit before purchase.

These are *services*, not instant MP4 downloads. Provide a public product link and authorized brand assets; confirm scope, acceptance criteria, licensing and production timeline before checkout. Views, CTR and paid conversions are not guaranteed.

## How I approach automation and rescue work

1. Reproduce or measure one concrete problem.
2. Define the expected contract or outcome.
3. Isolate the smallest failing component.
4. Add the smallest reliable fix.
5. Make failures explicit instead of silently inventing data.
6. Lock behavior with focused regression tests.
7. Document the handoff and keep known-good controls intact.

## Work with me

- **Direct Scoped Engineering Inquiries:** [`zongsm@gmail.com`](mailto:zongsm@gmail.com?subject=Scoped%20Backend%2FWebhook%20Fix)
- **Fixed-Scope 48h Service (Contra):** https://contra.com/s/YeUP6oqq-fast-api-webhook-and-n8n-reliability-fix-48h
- **Askoure Systems:** https://askoure-systems.floot.app
- **Upwork:** https://www.upwork.com/freelancers/~01f95546c501a4254e
- **Fiverr:** https://www.fiverr.com/mhamedaskoure
- **LinkedIn:** https://www.linkedin.com/in/mhamed-askoure-1b02b7438/

---

**Current focus:** AI Automation · Python · FastAPI · APIs/Webhooks · LLM Reliability · Agent Guardrails · pytest · Docker · AWS

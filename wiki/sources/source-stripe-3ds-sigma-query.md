---
title: "Stripe Docs — Querying authentication conversion"
type: source
date_ingested: 2026-05-08
original_format: webpage
canonical_url: "https://docs.stripe.com/payment-authentication/writing-queries"
raw_files:
  - "stripe-payment-authentication-writing-queries-2026-11-07.md"
  - "stripe-3ds-sigma-query-2025.md"
tags: [stripe, 3d-secure, sigma, analytics, sca, authentication-rate, deduplication]
date_updated: 2026-12-20
---

## November 2026 · payment-authentication/writing-queries

The November 7, 2026 guide shows how to use Stripe Sigma’s `authentication_report_attempts` table to analyze 3DS challenges, SCA exemption requests and setup authentication rates. Retries can produce multiple rows per PaymentIntent or SetupIntent. The `is_final_attempt` flag selects a representative transaction per group and can take a few days to stabilize. The setup example doubles the final-attempt success fraction, so its displayed rate difference cannot be attributed to deduplication alone.

- **Querying authentication conversion, L9, and Attempt conversion information, L13–15.** Find `authentication_report_attempts` under **Analytics Tables** in the Sigma schema. Each row represents one attempt. A single PaymentIntent or SetupIntent can have multiple attempts, including retries after a decline.
- **Attempt conversion information, L17–32.** The payment query filters final attempts to `authentication_flow = 'challenge'` and `threeds_outcome_result = 'authenticated'`. It returns `charge_outcome` separately and does not filter for authorization.
- **SCA exemption information, L44–61.** Sigma can report on exemptions used by Stripe or the issuing bank. The example selects final payment attempts where Stripe requested a `low_risk` exemption in the authorization message and the payment was declined for a reason unrelated to that request (`non_sca_decline`).
- **Impact of deduplication, L73–75.** Stripe groups closely timed transactions with matching `customer_id`, `currency` and `amount`. All except possibly the last must be declines. Each group counts as one unit for conversion calculations. Sigma retains all raw rows, and `is_final_attempt` selects a representative from each group.
- **Impact of deduplication, L77–101.** The daily setup query includes only attempts where 3DS was triggered. For this calculation, it counts `attempt_acknowledged`, `authenticated`, `delegated` and `exempted` as successes.

> [!warning] Contradiction
> **Impact of deduplication, L95–106.** The printed raw numerator uses `1.0 * count_if(threeds_succeeded)`. The deduplicated numerator uses `2.0 * count_if(threeds_succeeded and is_final_attempt)` and divides by the final-attempt count, with `nullif` guarding against zero. This doubles the final-attempt success fraction. The October 29, 2021 row displays 59% raw and 80% deduplicated. The guide gives no explanation for the multiplier or underlying counts to verify those figures.
>
> The older summary below treats 59% and 80% as a deduplication comparison. Both captures print a multiplier of 2.0 for the final-attempt calculation. The difference cannot be attributed to deduplication alone. The four success outcomes apply to the illustrated 3DS setup query.

## Summary

Guide for querying 3DS authentication data via Stripe Sigma. Covers the `authentication_report_attempts` table, key columns, deduplication with `is_final_attempt`, and three example SQL queries.

## Key Table: `authentication_report_attempts`

- **Location**: Analytics Tables in Stripe Sigma schema
- **Granularity**: one row per attempt (PI/SI can have multiple attempts)
- **`is_final_attempt`**: key deduplication column — eventually consistent after a few days

- [[source-stripe-data-query-disputes-and-fraud-data#November 2026 Stripe dispute and fraud data queries]] — Disputes and fraud reporting tables with exact measurement scope.

## Key Columns

| Column | Purpose |
| --- | --- |
| `threeds_outcome_result` | Auth result: `authenticated`, `attempt_acknowledged`, `delegated`, `exempted`, `failed` |
| `authentication_flow` | `challenge` or `frictionless` |
| `sca_exemption_requested` | e.g., `low_risk` |
| `sca_exemption_mechanism` | `authorization` = direct to authorization |
| `sca_exemption_status` | `non_sca_decline` = declined for non-SCA reason |
| `charge_outcome` / `charge_outcome_reason` | Payment outcome |
| `is_final_attempt` | Filter to deduped representative transaction |
| `is_threeds_triggered` | Whether 3DS was triggered |

## Auth Success Definition

`threeds_outcome_result` IN `('attempt_acknowledged', 'authenticated', 'delegated', 'exempted')`

## Deduplication Impact

Dedup groups: same `customer_id` + `currency` + `amount` appearing close in time. Example: raw auth rate 59% → deduped rate 80%.

## Three Example Queries

1. Challenge-flow authenticated payments (payment intents)
2. Low-risk SCA exemption direct authorization declined for non-SCA reason
3. Raw vs deduped authentication rate comparison for setup intents

## Related Pages

- [[stripe-3d-secure]] — 3D Secure concept page (Sigma Analytics section)
- [[stripe]] — Stripe company page

- [[source-stripe-api-sigma-scheduled-queries-object]] — Scheduled Query Run object for a separate way to inspect completed or failed Sigma query runs.

- [[source-stripe-api-sigma-scheduled-queries]] — Scheduled Query Runs API and completion event for the separate Sigma result workflow.

## Raw Sources
- [[raw/stripe-payment-authentication-writing-queries-2026-11-07|payment-authentication/writing-queries · 2026-11-07]]

- [[stripe-3ds-sigma-query-2025]] — verbatim webpage content (109 lines)

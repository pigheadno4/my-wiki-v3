---
title: "Stripe — Payout Trace IDs"
type: source
date_ingested: 2026-05-11
original_format: webpage
canonical_url: "https://docs.stripe.com/payouts/trace-id"
raw_files:
  - "stripe-payouts-trace-id-2026-11-07.md"
  - "stripe-payouts-trace-ids-2026.md"
tags: [stripe, payouts, trace-id, missing-payout, bank, sigma, connect]
date_updated: 2026-12-21
---

## November 2026 · payouts/trace-id

The November 7, 2026 guide described how to use a banking partner’s unique payout Trace ID to investigate a late or missing payout. Stripe advised contacting the bank and supplying the Trace ID if the expected payout had not appeared after 10 business days. A separate 10-day retrieval window began when the payout was marked as paid. (L9, L19)

- While Stripe awaited the bank’s Trace ID for a paid payout, `trace_id.status` was `pending` and `value` was null. If retrieval remained unsuccessful after 10 days, the status became `unsupported`. That status also covered unsupported payout countries and other retrieval failures. A `supported` status meant the bank had supplied the ID in `trace_id.value`. (L19, L31–37)
- The Dashboard showed the Trace ID in the payout’s **Details** section and displayed **Unsupported** when the ID was unavailable. The guide did not explain what the Dashboard displayed while the API status was `pending`. (L27, L35)
- The API example requested one payout at `/v1/payouts/po_xxx`, but its illustrative response showed a list with a `data` array. The example did not establish the response structure for retrieving a single payout. (L39–62)
- Connect platforms could retrieve Trace IDs through the API and share them with connected accounts so they could investigate with their banks. Other lookup options included the Payout Reconciliation Report and Sigma, whose example selected `trace_id_status` and `trace_id` from `transfers`. (L9–11, L64–85)
- The guide excluded payouts to Argentina, Bolivia, Chile, Colombia, Egypt, Japan and the Philippines. The UK exclusion applied only to Instant Payouts. (L87–98)

- [[stripe]]

## Summary

Trace IDs are banking partner identifiers for tracking missing or delayed payouts. Provide to your bank if payout is missing after 10 business days.

## Key Details

- **Format**: varies by bank (no standard)
- **Availability**: retrieved from banking partner up to 10 days after payout marked as paid

## 3 Statuses

| Status | Meaning |
| --- | --- |
| `pending` | Not yet received; `value` = null |
| `supported` | Available in `trace_id.value` |
| `unsupported` | Country unsupported or retrieval failed |

- [[raw/stripe-changelog-acacia-2024-11-20-payout-trace-id-api-2026-11-07]] — 2024-11-20.acacia reference. Historical payout trace_id lookup and distinct retrieval status.

## Access Methods

- **Dashboard**: Payout → Details section
- **API**: `payout.trace_id.value` + `.status` via `stripe.payouts.retrieve('po_xxx')`
- **Sigma**: `transfers` table — `trace_id_status`, `trace_id` columns
- **Payout Reconciliation Report**

- [[raw/stripe-changelog-acacia-2024-11-20-payout-trace-id-api-2026-11-07]] — 2024-11-20.acacia reference. Historical payout trace_id lookup and distinct retrieval status.

- [[source-stripe-api-payouts-object#December 2024 Acacia payout trace ID requiredness]] — 2024-12-18.acacia reference. Payout trace_id response requiredness and separate bank trace availability.

## Unsupported Countries

Argentina, Bolivia, Chile, Colombia, Egypt, Japan, Philippines, UK (Instant Payouts only).

## Connect

Platforms can retrieve trace IDs for connected accounts via API — connected accounts can self-service.

## Related Pages

- [[stripe-payouts]] — concept page (updated with trace ID note)
- [[source-stripe-payouts-reconciliation]] — payout reconciliation

## Raw Sources

- [[raw/stripe-payouts-trace-id-2026-11-07|payouts/trace-id · 2026-11-07]]

- [[stripe-payouts-trace-ids-2026]] — verbatim payout trace IDs guide

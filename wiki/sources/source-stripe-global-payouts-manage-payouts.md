---
title: "Managing Stripe Global Payouts"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/manage-payouts"
raw_files:
  - "stripe-global-payouts-manage-payouts-2026-12-29.md"
  - "stripe-global-payouts-manage-payouts-2026-11-07.md"
tags: [stripe, global-payouts, treasury, outbound-payments]
---

## December 29, 2026 · Manage payouts

Monitor a Stripe Global Payout through its `PayoutIntent` and inspect individual attempts through `OutboundPayment`. A `posted` payout has left the financial account but might still be awaiting release by the recipient’s bank.

- Sandbox secret keys work. Live requests require a limited-permission secret key. Choose **Money movement** → **Send payouts to recipients** or build a custom key. Before creation, check for Recipient Configuration Write, Money Management Financial Accounts Read and Money Management Write access for Payout Methods, Outbound Payments and Payout Intents (lines 11–21).
- A scheduled `pending` intent reserves no funds. A held attempt remains `processing` with funds reserved and no `expected_arrival_date`. Reviews typically take up to 2 business days. Contact Stripe Support before retrying a `review_rejected` failure. For other failures or returns, check the reason and destination before retrying (lines 62–78, 113–125, 248–254).
- Cancel a `pending` or `requires_action` intent, or a `processing` intent while its attempt remains cancelable. Direct attempts require `processing` and `cancelable=true`. Eligibility can lapse before Stripe handles the request. After posting, Support can attempt reversal for US domestic ACH or Fedwire within 24 hours of creation without guaranteeing success. US domestic RTP, UK domestic FPS, cross-border and crypto payouts are excluded (lines 219–246).

On November 7, 2026, Stripe directed live integrations to create a restricted key, described Transaction filters by movement type and created or posted date, and used `2026-10-28.preview` examples (lines 11–19, 163–175). On December 29, 2026, it adds a key template and permission check, lists `financial_account`, `flow` for a specific movement ID and `created`, and uses `2026-12-16.preview` examples (lines 11–21, 161–175). The revised list omits posted date without establishing API removal. The reversal table adds explicit exclusions for US domestic RTP and crypto while retaining the other eligibility rules (November 7 lines 238–245, December 29 lines 237–246).

Evidence — [[raw/stripe-global-payouts-manage-payouts-2026-12-29|Manage payouts, December 29]] · December 29, 2026 — Use API keys, lines 11–21. View payout status and state changes, lines 25–111. Risk review and tracing, lines 113–147. Reports and Transaction filters, lines 149–191. Cancellation, reversal and recovery, lines 207–254. Optional defaults, lines 256–275.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 managing Stripe Global Payouts

Use Dashboard Payouts to view status, the timeline and receipts. Through the API, retrieve the PayoutIntent for the payout as a whole, and its latest OutboundPayment ID via `latest_payout.outbound_payment` for the most recent attempt. The OutboundPayment holds `receipt_url` and, if available for tracing, `tracking_details.bank_account.trace_id` (raw lines 21–52 and 131–149).

Sandbox secret keys work. Live Global Payouts requires a restricted key. The guide's standard key has Recipient Configuration Write, Financial Accounts Read, and Write for Money Management Payout Methods, Outbound Payments and Payout Intents. Its versioned management examples use `2026-10-28.preview` (raw lines 11–19 and 34–50).

### Intent, attempt and balance effects

| State or condition | Scope |
| --- | --- |
| Scheduled intent | Scheduled PayoutIntents are `pending` with `schedule_options.execute_on`. Stripe does not hold funds and moves the payout to `processing` on the send date. |
| Processing attempt | Funds are reserved while the related Transaction is pending. A held review keeps the attempt in `processing`. |
| Intent requires action | Inspect `next_action` for confirmation or recovery after a failed or returned attempt. |
| Posted | Funds leave the financial account. Recipient receipt remains unconfirmed. If the bank has not released them, check the trace ID if available. |
| Attempt failed or canceled | Stripe voids the pending Transaction and releases the reserved funds. |
| Attempt returned | Funds did not arrive. Stripe returns them in a separate Transaction. The typical return timing is two to three business days and can vary by recipient country. |

The tables and Timeline are described in raw lines 54–90. PayoutIntent webhook events and OutboundPayment attempt events are distinct. The `v2.money_management.outbound_payment.under_review` event leaves the attempt `processing`. Verify signatures before acting on received events (raw lines 92–113).

### Risk rejection and holds

A rejection before attempt creation returns `outbound_payment_cannot_be_processed` without creating an OutboundPayment. A held attempt remains `processing` with `status_details.processing.reason=under_review`, reserved funds and no `expected_arrival_date` during review. Reviews typically take up to two business days. Approval resumes processing. Review rejection fails with `status_details.failed.reason=review_rejected`, voids the pending Transaction and returns funds. Contact Stripe Support before retrying after that review rejection. If conversion is required, excessive rate drift after approval can fail with `status_details.failed.reason=fx_rate_drift_exceeded_after_review` and funds return (raw lines 115–129).

### Cancellation, reversal and retry

Cancel a `pending` or `requires_action` PayoutIntent, or a processing Intent only while the attempt remains cancelable. Direct OutboundPayment cancellation requires `processing` and `cancelable=true`. Eligibility can change between inspection and handling. After posting, the guide lists a Support reversal request for US domestic ACH or Fedwire within 24 hours of payout creation. UK domestic FPS and cross-border payouts are excluded. Stripe does not guarantee a reversal (raw lines 206–245).

For ordinary failures or returns, inspect the PayoutIntent's `next_action.handle_failure.failure_reason`, the OutboundPayment's `status_details.returned`, or the Dashboard Timeline as applicable. Confirm or correct the destination and retry using the relevant Intent or direct OutboundPayment flow. Escalate recurring or unclear failures to Stripe Support (raw lines 247–253).

### Reports and defaults

In Dashboard **Payouts**, use **Export** for the historical payout CSV. For reports downloaded from **Balances**, fees can take up to 96 hours and other activity up to 24 hours to appear. The separate **Reports > Financial account balance summary** view offers **Balance summary** and **Balance change from activity** downloads. Transactions can be filtered by money movement type and created or posted date. TransactionEntries describe more detailed balance changes. Individual entries are immutable and a pending Transaction can gain entries until posting or voiding. Sigma or Data Pipeline reporting for Global Payouts is in private preview (raw lines 151–204).

Global payout method defaults apply to new payouts and new recipients. The separate communication preference controls whether Stripe can email recipients on your behalf. Both settings can be overridden through the API or Dashboard (raw lines 255–274).

## Related Pages

- [[stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-global-payouts#November 2026 Stripe Global Payouts overview]]
- [[source-stripe-global-payouts-send-money#November 2026 sending Stripe Global Payouts]]
- [[source-stripe-global-payouts-testing#November 2026 Stripe Global Payouts testing]]
- [[source-stripe-api-v2-money-management-outbound-payments-cancel#Cancel a processing Outbound Payment]]
- [[source-stripe-api-changelog#June 2026 preview outbound internal review]]

## Raw Sources

- [[raw/stripe-global-payouts-manage-payouts-2026-12-29|December 29, 2026 · Manage payouts]]

- [[raw/stripe-global-payouts-manage-payouts-2026-11-07|November 2026 Global Payout management guide]]

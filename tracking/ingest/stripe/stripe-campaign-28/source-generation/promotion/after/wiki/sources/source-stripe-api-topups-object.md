---
title: "November 2026 Balance Top-up Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/topups/object"
raw_files:
  - "stripe-api-topups-object-2026-11-07.md"
tags: [stripe, stripe-balance, top-ups, api]
---

## Status and reconciliation

The November 7, 2026 [[stripe|Stripe]] reference defines `topup` with statuses `pending`, `succeeded`, `failed`, `canceled`, and `reversed`. The nullable, expandable `balance_transaction` identifies the Top-up's impact on the Stripe balance and may be absent depending on status. The nullable `expected_availability_date` estimates when funds will arrive for payouts, accounting for weekends and bank holidays. It can also be absent depending on status. Nullable `failure_code` and `failure_message` explain failures when available (raw lines 29–59 and 88–95).

- [[source-stripe-api-treasury-received-debits-object#January 2026 Clover ReceivedDebit top-up linkage]] — 2026-01-28.clover reference. Dated Treasury ReceivedDebit union and top-up linkage.

## Funding and display fields

Nullable `initiated_by` distinguishes Stripe- and user-initiated Top-ups. Nullable, expandable `payment_method` can identify a `us_bank_account` PaymentMethod. The response object's `source` field is deprecated and might be omitted. The statement descriptor must contain at least one letter. See the Create reference for its separate request parameters (raw lines 61–86).

The non-live pending example illustrates an expected date and a null `balance_transaction`. It does not establish a per-status field matrix or actual funds availability (raw lines 9–27).

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-payment-method-support-to-top-ups-2026-11-07]] — 2026-07-29.dahlia reference. Dated PaymentMethod funding scope for top-ups.

- [[raw/stripe-changelog-dahlia-2026-07-29-top-up-initiated-by-property-2026-11-07]] — 2026-07-29.dahlia reference. Dated Top-up initiated_by readback.

## Related Pages

- [[stripe-topups#Status and reconciliation]] — Top-up lifecycle and reconciliation.
- [[source-stripe-api-topups-create]] — separate creation and funding inputs.
- [[source-stripe-api-topups#Operations and events]] — API family and event triggers.
- [[source-stripe-api-balance-transactions-object]] — separate Stripe balance ledger object.

- [[raw/stripe-api-topups-list-2026-11-07]] — List Balance Top-ups, including the optional status selector and v1 cursors.

- [[raw/stripe-api-topups-retrieve-2026-11-07]] — Top-ups Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-topups-object-2026-11-07|Balance Top-up object, captured 2026-11-07]]

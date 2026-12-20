---
title: "Stripe Issuing — Consumer Credit Issuing webhook events"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing/webhooks"
raw_files:
  - "stripe-issuing-consumer-issuing-webhooks-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, webhooks, repayments]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture maps webhook events and GET readback for Consumer Credit Issuing. It directs platforms to use the synchronous `/v1/accounts` response for account creation and KYC changes. The guide uses `account.updated` for deactivation of the named Celtic revolving-credit capability after detected abnormal activity, `issuing.credit_underwriting_record.updated` for underwriting records, and `issuing_credit_policy.created` and `issuing_credit_policy.updated` for policy creation and changes. The illustrated suspended credit policy is a non-live fixture (raw lines 9–60).

See [[stripe-issuing#Overview]], [[source-stripe-connect-webhooks#Environment and follow-up API requests|Connect webhook account and environment rules]], and [[source-stripe-api-events-types#Selection and preview scope|Event Types selection and preview scope]] for separately scoped references.

## Cards and authorizations

- The guide lists `issuing_cardholder.created`, `issuing_card.created` and `issuing_card.updated`, including card shipping and tracking updates. For lost or stolen cards, either the platform cancels and creates the replacement or Stripe Support handles the API calls, depending on the channel the consumer uses. Both paths trigger card updated and created events (raw lines 63–74).
- `issuing_authorization.created` can carry `approved: false` for a decline. The capture separately lists `issuing_authorization.updated` and the real-time `issuing_authorization.request`. The Event Types reference describes explicit selection for the synchronous request and private-preview scope for the listed created and updated events on verification authorizations. The consumer guide associates `issuing_transaction.created` with settlement driven by clearing or capture (consumer webhooks raw lines 105–112 and Event Types raw lines 620–633).

## Funding obligations and repayments

- Funding obligation events are attributed to the platform account, which owes Stripe. The guide lists `issuing_funding_obligation.created` and a daily `issuing_funding_obligation.updated` when the obligation changes. A transition to `unpaid` means the amount is finalized and ready for repayment. See [[stripe-issuing#Funding]] and the [[source-stripe-issuing-consumer-issuing-integrate#Funding and consumer records|consumer integration funding flow]] (webhooks raw lines 76–83).
- SetupIntent creation, success, and failure are covered by their own events. The guide lists `issuing.credit_repayment.created`, `issuing.credit_repayment.processing` on ACH initiation, `issuing.credit_repayment.succeeded` on settlement, `issuing.credit_repayment.failed` on failure including an ACH return, and `issuing.credit_repayment.canceled`. It points to Payment Records for additional failure details. Separate `issuing.credit_repayment_schedule.created` and `issuing.credit_repayment_schedule.updated` events cover the schedule, including changes to the next repayment date (raw lines 85–103).

## Disputes, statements, and finance charges

- The consumer guide uses the dispute object for state and `credit_ledger_entries` for the associated money movements. It describes `issuing_dispute.created` when a dispute is submitted through the API or Dashboard and separately lists updated and closed. The [[source-stripe-api-issuing-disputes#Event triggers|Issuing Disputes API family]] lists distinct created and submitted triggers. The dated descriptions leave the overlap unresolved (consumer webhooks raw lines 114–122 and the separate API family event table).
- `issuing_credit_statement.created` opens the billing period. The guide says `issuing_credit_statement.finalized` includes a `statement_pdf` URL at billing-cycle finalization and can also be sent when the statement becomes past due (raw lines 124–129).
- `issuing.credit_ledger_finance_charge.created` records an applied finance charge. The guide also names `issuing.credit_balance_category.created` and `issuing.credit_balance_category.updated`, with the latter available for detecting prime rate changes (raw lines 131–142).

These are the dated capture’s event spellings and triggers. It leaves delivery order, retry timing, and full catalog coverage unspecified.

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-webhooks-2026-11-07|November 7, 2026 capture]]

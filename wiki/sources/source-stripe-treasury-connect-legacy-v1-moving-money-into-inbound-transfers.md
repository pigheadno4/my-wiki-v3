---
title: "Stripe — Treasury for platforms legacy v1 inbound transfers"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/into/inbound-transfers"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-into-inbound-transfers-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how Treasury for platforms legacy v1 used `InboundTransfer` objects to pull funds by ACH from a financial account owner’s external US bank account into their financial account. It warned against building new v1 integrations and pointed to [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Standard transfers took 2–4 business days (L9–L17).

## Key takeaways and detail locators

- Third-party external accounts were ineligible. The guide directed platforms to accept those funds through ACH Debit into the Payments balance, then pay out to the financial account (L17).
- `POST /v1/treasury/inbound_transfers` required an amount in cents, `usd`, the destination `financial_account` and an `origin_payment_method`. The owner had to authorize the debit. The source could be an account-attached payment method set up for inbound flows with bank verification through a SetupIntent, or a BankAccount already verified as an ExternalAccount. The example’s `Stripe-Account` identified the owner of both the financial account and payment method. Updates after creation were unsupported, including metadata changes (L21–L26, L44–L50, L130–L133).
- Stripe could cancel a creation request in rare risk cases and return HTTP 402. Separately, same-day ACH was a limited preview requiring access through treasury-support@stripe.com. Requests with same-day parameters errored before approval. With `origin_payment_method_options.us_bank_account.ach.submission` set to `same_day`, success before the linked cutoff meant same-business-day arrival, otherwise arrival was the following business day (L87–L95).
- A high-risk same-day creation request could fail with `inbound_transfer_not_same_day_eligible`. The guide instructed platforms to retry with `standard`. The platform was responsible if a connected account withdrew funds before a return and the return caused a negative financial account balance (L99–L113).
- Platforms could request `inbound_transfers.ach.platform_review` for new or existing financial accounts. With the feature enabled, all inbound transfers required confirmation before bank submission. The platform had five business days to confirm through `/v1/treasury/inbound_transfers/{id}/confirm` or cancel before automatic cancellation. At confirmation, optional `funds_availability_delay` held funds for a specified number of seconds. The guide recommended 432,000 seconds to extend the hold beyond the ACH return window (L295–L321, L323–L338).
- The transition table allowed `processing` to move to `requires_confirmation`, `failed`, `canceled` or `succeeded`. A held transfer could move to `processing` or `canceled`. Failure created no Transaction and did not debit the payment method. Cancellation before network submission voided the transaction without moving funds. Success credited the account and created a Transaction (L346–L350).
- A bank return after success set `returned=true` and created a ReceivedDebit for the removed funds. Stripe sent a ReceivedDebit creation event without another InboundTransfer event for the flag change. Platforms could reconcile the return through `received_debit.linked_flows.inbound_transfer`. The webhook list explicitly named only `treasury.inbound_transfer.created`, `treasury.inbound_transfer.succeeded` and `treasury.inbound_transfer.failed` (L354–L358, L431–L436).
- The list request required `financial_account` and allowed a `status` filter. The retrieval and list examples showed only `processing`, `succeeded` and `failed`. The full transition table also included `requires_confirmation` and `canceled`, without establishing filter support for those additional states (L144, L270–L290, L346–L350).
- End-to-end tests used a test SetupIntent and PaymentMethod. The token tables covered success, continued processing, failures and a dispute after success. A separate same-day ineligibility token simulated creation failure. Test helpers simulated success, failure and return after success. The failure helper defaulted to `could_not_process` when the request body omitted `failure_details.code`. The guide described checking relevant webhooks and retrieving the transfer after transitions (L362–L387, L391–L427).

> [!warning] Contradiction
> The retrieval prose described expanding `transaction` in the body, but the curl GET example selected `expand[]=financial_account` in the query. The response showed a financial account ID and an expanded `transaction` (L176–L182, L196, L234–L264). The concept’s general statement that creation starts in `processing` also needs the guide’s exception for accounts with platform review enabled, where transfers start in `requires_confirmation` (L295, L319, L346–L347).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-into-inbound-transfers-2026-11-07|treasury/connect/legacy/v1/moving-money/into/inbound-transfers · 2026-11-07]]

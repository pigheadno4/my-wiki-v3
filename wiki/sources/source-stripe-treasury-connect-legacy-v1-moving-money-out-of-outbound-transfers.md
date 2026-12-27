---
title: "Stripe — Moving money using OutboundTransfer objects"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/out-of/outbound-transfers"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-transfers-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described outbound transfers for legacy Treasury for platforms v1. It warned against building a new v1 integration and linked to Treasury for platforms v2. It covered transfers from a financial account to the connected account’s own external bank account and a separate Multi FA beta route between financial accounts belonging to that same connected account (L9–L17).

## Key takeaways and detail locators

- ACH and domestic wires typically reached the receiving bank the same day or within two business days, depending on the network. The guide supported a `us_bank_account` PaymentMethod or an existing business-owned BankAccount used as an ExternalAccount. For Multi FA beta participants, it described transfers over the `stripe` network arriving within minutes (L13–L21).
- `POST /v1/treasury/outbound_transfers` took an amount in cents, a three-letter ISO currency code, the source `financial_account` and one destination. `destination_payment_method` identified a PaymentMethod or BankAccount. `destination_payment_method_data` specified a financial account and excluded the bank network options. Metadata could only be set at creation (L25–L62). The ACH request and the non-live response showing a `stripe` financial-account destination were different examples, not evidence of a matching request and result (L66–L77, L91–L115).
- Same-day ACH was a limited preview. Access requests went to treasury-support@stripe.com, and calls using the preview parameters errored until access was granted. Same-business-day arrival depended on successful completion before a linked cutoff whose time the guide did not specify. The required options under `destination_payment_method_options.us_bank_account` were `network=ach` and `ach.submission=same_day` (L130–L136).
- A wire routing error could require a new PaymentMethod with the bank’s wire routing number. Wires required ACH metadata plus the recipient’s name and billing address. The address belonged to the receiving account holder, not the bank. A partially completed address caused an error. If all address fields were omitted, Stripe defaulted to the primary Stripe account holder’s legal entity (L138–L148).
- Creation immediately held funds in a pending Transaction while they remained in the current balance. During `processing`, cancellation depended on `cancelable=true`. Network submission made the transfer noncancelable and subsequent cancellation attempts errored. The documented `POST /v1/treasury/outbound_transfers/{id}/cancel` operation returned `canceled` on success (L193–L200, L273–L281, L337–L338).
- Cancellation or failure to send to the network voided the pending Transaction and released the funds. Posting adjusted the balance, but a transfer could still be returned if it failed to arrive. The original Transaction stayed posted and `returned_details.transaction` restored the funds. `canceled`, `failed` and `returned` were terminal states (L193–L200, L337–L341).
- Retrieval supported Transaction expansion. Listing required the source `financial_account` and allowed status filtering and pagination (L150–L163, L303–L329). Expected arrival could change during processing. Network tracking details could appear after cancellation became unavailable. The guide listed webhook events for creation, status changes, revised arrival dates and tracking updates (L187–L192, L251–L265, L401–L412).
- Sandbox test PaymentMethods initially returned `processing`. The test IDs covered posting, an arrival delay, continued processing, cancellation, failure and specific returns. Webhooks and subsequent retrieval exposed the resulting state (L343–L358). The guide listed post and fail helpers from `processing`. It mentioned cancellation without supplying a cancellation helper route. The return helper accepted an optional `returned_details.code` in the request body, defaulting to `declined`. The update helper simulated tracking details on test objects only (L360–L378, L397–L399).

> [!warning] Contradiction
> The guide described the sandbox return helper as moving an OutboundTransfer from `posted` to `returned` (L372–L374). The Treasury Money Movement concept’s test-mode Return reference says it requires `processing`. The starting state remains unresolved.

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-transfers-2026-11-07|treasury/connect/legacy/v1/moving-money/out-of/outbound-transfers · 2026-11-07]]

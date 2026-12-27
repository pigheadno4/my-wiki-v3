---
title: "Stripe — Moving money using DebitReversal objects"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/out-of/debit-reversals"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how connected accounts using legacy Treasury for platforms v1 could recover eligible funds pulled from a financial account by an external account holder. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L5–L13, L39–L43).

## Key takeaways and detail locators

- Returning funds from a `ReceivedDebit` created a separate `DebitReversal`. Eligibility depended on the network and source flow. In `reversal_details`, a null restricted reason with a deadline allowed a return until that timestamp. `deadline_passed` barred an API return, `already_reversed` meant the funds had already been returned even if a deadline remained, and `source_flow_restricted` meant the source flow was irreversible (L13–L22).
- The ACH API return window was approximately one business day after receipt. After the deadline, users could ask support to recover funds without any guarantee of success. For debits arising from Issuing card activity, the guide directed readers to Issuing disputes (L24–L28).
- Creation used `POST /v1/treasury/debit_reversals` with the original debit ID in the required `received_debit` body parameter. The examples used the `Stripe-Account` header for the connected account. Reversals could not be updated, so optional metadata had to be set at creation (L32–L43, L75–L77, L132–L136).
- The non-live creation example returned `processing` with a null resolution, without establishing that funds had been recovered. The request supplied `metadata[reason]`, but the response showed empty metadata without explanation (L39–L68).
- Retrieval used the reversal ID in the GET path. Listing used `GET /v1/treasury/debit_reversals` with a required `financial_account` query parameter and optional `status`, `received_debit` and pagination parameters (L72–L80, L112–L137).

> [!warning] Contradiction
> The guide’s retrieval and list examples listed `processing`, `canceled` and `completed` as status values. The retrieval example also showed null or `won` as resolution values (L93–L101, L120–L125). The Treasury Money Movement concept’s DebitReversal Object entry describes `failed` and `succeeded` as network outcomes after `processing`. The difference remains unresolved. The guide’s examples establish neither transition order nor an exhaustive lifecycle.

- Testing required creating a test `ReceivedDebit` first, then passing its ID as `received_debit` to the creation endpoint. The captured guide linked back to itself without explaining how to create that prerequisite. It listed `treasury.debit_reversal.created` on creation and `treasury.debit_reversal.completed` on completion (L139–L148).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals-2026-11-07|treasury/connect/legacy/v1/moving-money/out-of/debit-reversals · 2026-11-07]]

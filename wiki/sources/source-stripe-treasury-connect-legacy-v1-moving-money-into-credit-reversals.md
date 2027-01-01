---
title: "Stripe — Moving money using CreditReversal objects"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/into/credit-reversals"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-into-credit-reversals-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how connected accounts using legacy Treasury for platforms v1 could return funds from eligible received credits by creating a CreditReversal. It warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L5–L13).

## Key takeaways and detail locators

- Eligibility depended on the network and source flow. In `ReceivedCredit.reversal_details`, `source_flow_restricted` with a null deadline blocked reversal of Stripe network credits from flows other than `OutboundPayment`. The guide illustrated `network_restricted` with a null deadline using wire and Real-Time Payments credits (L13–L20).
- A null `restricted_reason` allowed reversal until the specified `deadline`, or at any time if the deadline was also null. `deadline_passed` meant the window had closed. ACH credits had a limited reversal window after creation, but the guide gave no duration. An `already_reversed` credit could have a null or non-null deadline (L21–L24).
- The connected-account example used the `Stripe-Account` header. `POST /v1/treasury/credit_reversals` required the original credit ID in the `received_credit` request body field. Optional metadata had to be set at creation because reversals could not be updated (L26–L39).
- Successful creation returned a new reversal. The non-live ACH example showed `processing` with no posting timestamp. Retrieval by reversal ID showed the original credit’s network, the transaction representing the balance impact, and `processing` or `posted` status. The guide did not establish cancellation behavior (L42–L62, L66–L98, L114–L115).
- `GET /v1/treasury/credit_reversals` required the `financial_account` query parameter. Optional filters included `status` and the original `received_credit` ID. The example requested the three most recent posted reversals for the specified financial account (L106–L134).
- Testing required creating a test `ReceivedCredit` first, then posting its ID as `received_credit` to the same creation endpoint. The guide did not provide the test-credit setup steps (L136–L138).
- Stripe described separate webhook triggers for `treasury.credit_reversal.created` on creation and `treasury.credit_reversal.posted` on posting (L140–L145).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-into-credit-reversals-2026-11-07|treasury/connect/legacy/v1/moving-money/into/credit-reversals · 2026-11-07]]

---
title: "Stripe — Moving money using ReceivedDebit objects"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/out-of/received-debits"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 Treasury for platforms legacy v1 guide described how externally initiated withdrawals from a financial account created ReceivedDebits and how webhooks could identify late returns of previously successful InboundTransfers. It warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L9–L19, L139–L149).

## Key takeaways and detail locators

- Examples included Stripe Issuing card spending, ACH debits into an external account and top-ups from a platform’s financial account into its own Stripe Payments balance. In live mode, integrations observed creation through webhooks and could not create ReceivedDebits directly. Insufficient funds caused failure in most cases (L13–L19, L137).
- Stripe emitted `treasury.received_debit.created` on creation. For a late return, the original InboundTransfer retained `succeeded` while `returned` changed to `true`. The guide instructed recipients to inspect `linked_flows.inbound_transfer` and retrieve the InboundTransfer if an ID was present to match the debit to the original transfer (L139–L149).
- The guide documented retrieval by ID with optional `expand[]` values (L21–L31). The debit-specific description said `transaction` was set only for successful ReceivedDebits (L104–L105). The earlier status comment referred to ReceivedCredits (L46–L49). Reversal restrictions, the deadline and the link to a DebitReversal appeared in the response example (L87–L96).
- `GET /v1/treasury/received_debits` required `financial_account` and allowed an optional `status` filter of `succeeded` or `failed` alongside standard list parameters (L109–L121).
- In sandboxes, `POST /v1/test_helpers/treasury/received_debits` simulated a third-party debit. The guide specified the sending account in `financial_account`, `network` set to `ach` and optional `source_details.aba`. It said test debits failed when available funds were insufficient (L135–L137).

> [!warning] Contradiction
> The response example used `linked_flows.returns_flow` for the InboundTransfer ID (L91–L96), while the late-return instructions used `linked_flows.inbound_transfer` (L149). The guide did not resolve which field to use. It also described the list example as retrieving the last successful debit, but the request supplied `limit=1` and `ending_before` without `status=succeeded` (L124–L133).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits-2026-11-07|treasury/connect/legacy/v1/moving-money/out-of/received-debits · 2026-11-07]]

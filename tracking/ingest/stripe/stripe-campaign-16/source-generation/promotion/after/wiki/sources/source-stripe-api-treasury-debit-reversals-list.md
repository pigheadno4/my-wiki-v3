---
title: "November 2026 List Treasury DebitReversals API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/debit_reversals/list"
raw_files:
  - "stripe-api-treasury-debit-reversals-list-2026-11-07.md"
tags: [stripe, treasury, debit-reversals, api-reference]
---

## List filters

`GET /v1/treasury/debit_reversals` requires `financial_account` and can restrict results to a specific `received_debit`. Use `starting_after` or `ending_before` for cursor pagination. The `limit` ranges from 1 to 100 and defaults to 10. The response contains up to that many DebitReversals in `data` and an empty array when exhausted. The reference does not specify sort order or an error response. (Raw lines 50–62, 73–74 and 88–90.)

| Filter | Documented values |
| --- | --- |
| `resolution` | `lost` means no Transactions will be created. `won` means a crediting Transaction will be created. |
| `status` | `processing` is the initial state. `completed` means the network gave a resolution. `canceled` describes stopping before network submission without funds returning and is marked currently unsupported. |

The Endive example uses `financial_account` and `limit=3` with no resolution or status filter and shows one non-live ACH result in `processing`. (Raw lines 11–46 and 64–86.)

> [!warning] Contradiction
> The List status filter documents `processing`, `completed`, and unsupported `canceled`. The November DebitReversal Object documents `processing`, `failed`, and `succeeded` as object statuses. The captures do not reconcile those sets or define a mapping between the filters and the object statuses. (List raw lines 76–86 and DebitReversal Object [raw lines 72–82](../../raw/stripe-api-treasury-debit-reversals-object-2026-11-07.md).)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Credit and Debit Reversals|Treasury Credit and Debit Reversals]]
- [[source-stripe-api-treasury-debit-reversals|Treasury Debit Reversals API]]
- [[source-stripe-api-treasury-debit-reversals-object|Treasury DebitReversal Object]]
- [[source-stripe-api-treasury-received-debits-object|Treasury ReceivedDebit Object]]

## Raw Sources

- [[raw/stripe-api-treasury-debit-reversals-list-2026-11-07|November 2026 List Treasury DebitReversals API reference]]

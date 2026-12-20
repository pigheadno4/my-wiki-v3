---
title: "November 2026 Create a Transfer Reversal API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfer_reversals/create"
raw_files:
  - "stripe-api-transfer-reversals-create-2026-11-07.md"
tags: [stripe, connect, transfers, transfer-reversals, api-reference]
---

## Create a reversal

`POST /v1/transfers/{id}/reversals` requires the original Connect Transfer ID and returns a Transfer Reversal object on success. The optional `amount` is a positive integer in the currency's smallest unit and is capped at the unreversed amount. Partial reversals apply only to transfers to Stripe Accounts and can repeat until the transfer is fully reversed. An invalid transfer ID, fully reversed transfer, or requested amount above the remaining amount causes an error. (Raw lines 7–20, 39–45 and 56–58.)

The parameter description states that the default is the entire transfer amount. The same capture caps the amount at what remains and gives no separate omitted-amount rule after a previous partial reversal. (Raw lines 9–11 and 44–45.)

The request can set a description or metadata, which support clearing by posting empty values under their respective rules. When `refund_application_fee` requests a refund, a full reversal refunds the entire application fee and a partial reversal refunds the proportional amount. The Endive example uses `amount=400` and shows a reversal with a balance transaction and destination payment refund and a null `source_refund`. (Raw lines 15–35 and 47–54.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfer Reversals|Connect Transfer Reversals]]
- [[source-stripe-api-transfer-reversals#Related Pages|Transfer Reversals operation map]]
- [[stripe-refunds#Connect|Refunds for Connect charges]]
- [[stripe-multicapture|Multicapture and Connect transfers]]

## Raw Sources

- [[raw/stripe-api-transfer-reversals-create-2026-11-07|November 2026 Create a Transfer Reversal API reference]]

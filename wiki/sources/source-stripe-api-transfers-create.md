---
title: "November 2026 Create a Connect Transfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfers/create"
raw_files:
  - "stripe-api-transfers-create-2026-11-07.md"
tags: [stripe, connect, transfers, api-reference]
---

## Transfer funds to a connected account

`POST /v1/transfers` requires a positive amount in the smallest currency unit, a supported lowercase ISO currency code, and the destination connected Stripe account ID. The ordinary balance-funded path requires enough Stripe balance and gives an “Insufficient Funds” error otherwise. A returned Transfer means the request encountered no initial creation errors. (Raw lines 5–19, 51–60 and 81–83.)

- [[source-stripe-payouts#November 2026 legacy Custom connected account payouts]] — Dated legacy Custom payout and transfer terminology and controls.

### Transfer creation and funds availability

When `source_transaction` ties the transfer to a charge, Stripe describes transferring pending balance immediately. The transferred funds become available when the original charge becomes available. `source_type` chooses the source balance (`bank_account`, `card`, or `fpx`) and defaults to `card` for most users. `transfer_group` identifies a grouping. The Endive request and non-live response illustrate a grouped transfer with a null `source_transaction`; that fixture supplies no evidence about availability in the charge-linked path. (Raw lines 11–47 and 62–79.)

- [[source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers#Transfer acceptance and funds availability]] — The separate November Marketplace walkthrough describes pre-availability request acceptance and later execution.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfers|Connect Transfers]]
- [[source-stripe-api-transfers#Operations and events|Connect Transfers operation and event map]]
- [[source-stripe-api-transfers-object|Connect Transfer Object]]
- [[stripe-terminal#Terminal + Connect|Separate charges and transfers with Terminal]]
- [[source-stripe-terminal-connect#Separate charges and transfers|Terminal separate charges and transfers guide]]

## Raw Sources

- [[raw/stripe-api-transfers-create-2026-11-07|November 2026 Create a Connect Transfer API reference]]

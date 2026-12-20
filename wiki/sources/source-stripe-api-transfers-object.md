---
title: "November 2026 Connect Transfer Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfers/object"
raw_files:
  - "stripe-api-transfers-object-2026-11-07.md"
tags: [stripe, connect, transfers, api-reference]
---

## Transfer fields for funding and reconciliation

- `amount` and `amount_reversed` use the currency's smallest unit. The latter can be less than `amount` after a partial reversal. `reversed` means fully reversed and stays false after a partial reversal. `reversals` lists the applied reversals. (Raw lines 45–49 and 75–79.)
- The nullable, expandable `balance_transaction` describes the account balance impact. Nullable, expandable `destination` identifies the Stripe account. For a Stripe account destination, the nullable, expandable `destination_payment` identifies the payment that account received for the transfer. (Raw lines 51–52 and 63–67.)
- The nullable, expandable `source_transaction` identifies the funding charge. Its null value means the transfer used available balance. The nullable `source_type` specifies the source balance (`card`, `fpx`, or `bank_account`), and nullable `transfer_group` identifies the grouping. (Raw lines 81–88.)

The example is non-live and shows a Transfer with a destination payment, a null funding-charge field, and an empty reversal list. Use the creation and reversal references for eligibility and timing. (Raw lines 9–34 and 69–70.)

- [[raw/stripe-changelog-2014-03-13-renames-statement-descriptor-field-transfers-2026-11-07]] — 2014-03-13 historical Stripe API change. Renames the statement descriptor field.

- [[raw/stripe-changelog-2014-05-19-renames-account-field-transfers-bank-account-2026-11-07]] — 2014-05-19 historical Stripe API change. Replaces the account field on transfers.

- [[source-stripe-api-transfers#August 2014 transfer balance-history change]] — 2014-08-04 historical Stripe API change. You can now retrieve balance histories rather than relying on Transfer fields.

- [[raw/stripe-changelog-2013-08-13-fee-details-moved-balance-transactions-transfers-2026-11-07]] — 2013-08-13 historical Stripe API change. Fee details have moved from transfers to their corresponding balance transactions.

- [[source-stripe-connect-customize-express-dashboard#November 2026 Express Dashboard customization]] — Dated Express Dashboard customization and enabled feature scope.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfers|Connect Transfers]]
- [[source-stripe-api-transfers-create|Create a Connect Transfer]]
- [[source-stripe-api-transfer-reversals-list|List Transfer Reversals]]
- [[source-stripe-terminal-connect#Separate charges and transfers|Terminal separate charges and transfers]]

- [[raw/stripe-api-transfers-list-2026-11-07]] — List Connect Transfers using the documented filters and group selector.

- [[raw/stripe-api-transfers-retrieve-2026-11-07]] — Transfers Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-transfers-object-2026-11-07|November 2026 Connect Transfer Object reference]]

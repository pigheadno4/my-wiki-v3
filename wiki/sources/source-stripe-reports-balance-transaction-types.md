---
title: "Stripe — Balance transaction types"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/balance-transaction-types"
raw_files:
  - "stripe-reports-balance-transaction-types-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide described how balance transaction types identify the activity behind funds moving through a Stripe account, including payments, balance changes, Issuing, Connect and Fee Credits. It recommended balance transactions as a starting point for reporting and `reporting_category` for accounting classification instead of `type`.

## Key takeaways and detail locators

- Payments initially appeared as `pending` after Stripe fees and became `available` according to settlement timing, which could vary by market, payment method or transaction type. `status` indicated the balance state. The `source` field identified the related Stripe object, and Sigma supported joins through `source_id` (L9–21).
- `charge` identified a successful credit card charge and `payment` a successful local payment method charge. For delayed notification methods, an initial pending `payment` could be followed by `payment_failure_refund` if the payment failed. `payment_reversal` removed previously credited merchant funds following a banking partner debit or failure (L33–48).
- `payment_refund` covered initiation of a local payment method refund and `refund` initiation of a credit card refund. With separate authorization and partial capture, the guide showed a `charge` for the full authorization and a `refund` for the uncaptured portion (L42–53).
- The guide gave overlapping descriptions of funds returned after a refund failed. It listed `payment_refund` for bank or issuer processing problems, `refund_failure` for failed credit card refunds and `adjustment` for bank or issuer failures where the description identified the refund. It gave no rule for choosing among these descriptions (L45, L55–58, L64–67).
- Dispute deductions and returns after a dispute win appeared as `adjustment` entries with a dispute as the source. The guide described software and service fees and Connect platform fee refunds as historical uses of `adjustment`. It separately listed `stripe_fee` and `application_fee_refund` for those activities (L68–73, L150–151, L197–198).
- `advance` credited a new settlement date and `advance_funding` debited the original date. The guide also covered Brazilian anticipation loan repayments, balance transfers, currency conversions, network reserves and customer funds unreconciled for more than 90 days (L75–115).
- A `payout` moved funds to a bank account. Cancellation or failure returned funds to the Stripe balance. For Stripe reserves, `reserved_funds` recorded the account debit and later credit, while `reserve_hold` credited the reserve balance and `reserve_release` debited it. Fee, tax and top-up entries appear at L150–166 (L117–139).
- For Issuing, an approved authorization held funds until capture or void. Capture released the hold through `issuing_authorization_release` and simultaneously deducted the purchase through `issuing_transaction`. The guide separately identified dispute returns, provisional credits and their reversals (L168–188).
- For Connect, `reserve_transaction` temporarily held platform funds when a connected account went negative and released a corresponding amount as the deficit shrank. After 180 days of a negative balance, `connect_collection_transfer` moved platform funds to bring that account to zero (L190–206).
- A Connect `transfer` moved platform funds to a connected account. Both `transfer_failure` and `transfer_refund` increased the platform balance and reduced the connected account balance. The latter covered platform reversals and reversals caused by failed delayed notification payments (L208–218).
- The guide placed accounts using neither Connect nor Issuing in the first two groups only. It also listed a separate Fee Credits group with `fee_credit_funding` for credit creation, without explaining how that group fit the earlier qualification (L25–27, L220–225).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-balance-transaction-types-2026-11-07|reports/balance-transaction-types · 2026-11-07]]

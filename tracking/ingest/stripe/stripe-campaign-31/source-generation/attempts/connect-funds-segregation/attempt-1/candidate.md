---
title: "November 2026 Connect funds segregation"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/funds-segregation"
raw_files:
  - "stripe-connect-funds-segregation-2026-11-07.md"
tags: [stripe, connect, transfers, preview]
---

## November 2026 Connect funds segregation

This [[stripe|Stripe]] Connect guide documents private-preview funds segregation for separate charges and transfers. It places captured proceeds in an allocated holding state on the platform account. Platform automatic payouts, unrelated refunds and chargebacks, Stripe fees and other payments-balance debits do not draw from that allocation. The Dashboard might combine allocated and other funds without identifying the allocation.

### Eligibility and fee timing

- The capture lists BE, CH, DE, DK, ES, FR, GB, NL, SE and US. The platform must be responsible for connected-account negative balances. Relevant requests require `allocated_funds_preview=v1` and, when using a Stripe SDK, the private-preview release with the `alpha` or `a` suffix. The create, retrieve, transfer and balance-transfer cURL fixtures show `Stripe-Version: 2026-10-28.preview; allocated_funds_preview=v1`.
- The guide allows Visa, Mastercard, Discover, American Express and Swish. It excludes `automatic_payment_methods`, `on_behalf_of`, overcapture, multicapture, incremental authorization and cross-border payouts to connected accounts under a recipient service agreement.
- When enabled, Stripe treats all transaction fees on the platform as standalone, including for transactions without allocated funds. The guide says this changes the timing of transaction-fee debits while preserving rates and amounts.

### Capture and transfer

Create a PaymentIntent with `allocated_funds[enabled]=true`. Allocation occurs at successful capture and availability still depends on settlement timing. A unique `transfer_group` tracks the flow. Expand `latest_charge.allocated_funds.balance` to distinguish available and pending funds for that charge.

Set `source_transaction` to the associated Charge ID and `destination` to the connected account ID. Multiple transfers can use the same allocation within the original payment amount. Optional `application_fee_amount` moves its amount from the allocation directly to the platform payments balance.

### Refunds, disputes and reversals

Refunds and disputes draw first from the associated payment’s remaining allocation, with any shortfall drawn from the platform balance. Dispute fees always debit the platform balance. A transfer reversal restores an allocation if the payment was originally allocated. With `refund_application_fee=true`, Stripe also debits that fee from the platform payments balance and returns it to the allocation.

Reversed funds involved in a dispute stay allocated regardless of the outcome. A win permits transfer back to the connected account. After a loss the guide also describes contacting Stripe to request that it unallocate the funds into the platform balance. The guide requires the preview header for relevant operations, while the reversal cURL fixture omits it. The fixture supplies no evidence of a successful request without the header.

### Move allocation to the platform payments balance

The opening restriction describes transfers to connected accounts. A separate Balance Transfer operation moves funds from a charge’s `allocated_funds` into the platform `payments` balance in the charge’s settlement currency. The guide gives clearing an allocation left by a late reversal and collecting a platform fee later as use cases for that separate operation.

## Related Pages

- [[stripe-connect-transfers#Transfers]]
- [[stripe-connect-transfers#Transfer Reversals]]
- [[source-stripe-connect-charges#Settlement and payment methods]]
- [[source-stripe-connect-charges#Refunds and disputes]]

## Raw Sources

- [[raw/stripe-connect-funds-segregation-2026-11-07|Funds segregation for separate charges and transfers]]

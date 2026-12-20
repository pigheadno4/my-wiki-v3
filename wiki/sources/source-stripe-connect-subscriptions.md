---
title: "Create Subscriptions with Stripe Connect"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/subscriptions"
raw_files:
  - "stripe-connect-subscriptions-2026-11-07.md"
tags: [stripe, connect, subscriptions, billing, application-fees]
---

## November 2026 subscriptions with Connect

The November 7, 2026 [[stripe|Stripe]] guide describes three billing relationships. A shopper can subscribe to a connected business using direct or destination charges. A shopper can also buy a platform subscription without a connected account. To charge a connected business for platform access in this guide’s Customer-object recipe, create one platform Customer per business entity with its payment method and pass the ID in `customer`. The connected Account separately lets that business accept payments. The guide’s event section separately discusses representing customers with Accounts v2 or Customer objects and uses `customer.subscription` events in both cases. [Raw lines 13–40](../../raw/stripe-connect-subscriptions-2026-11-07.md#L13-L40), [168–228](../../raw/stripe-connect-subscriptions-2026-11-07.md#L168-L228) and [248–263.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L248-L263)

### Charge context and controls

- **Direct charges.** Create the Subscription in connected-account context using its Customer and Price. For a Customer without a default payment method, the guide specifies `payment_behavior=default_incomplete`. Expand `latest_invoice.confirmation_secret` for Payment Element confirmation. [Raw lines 63–100.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L63-L100)
- **Destination charges.** Use platform Customer and Price with `transfer_data[destination]`. An Accounts v2 connected account needs Recipient and active `stripe_balance.stripe_transfers`. The platform is merchant of record unless `on_behalf_of` designates the connected account. [Raw lines 102–140](../../raw/stripe-connect-subscriptions-2026-11-07.md#L102-L140) and [164–166.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L164-L166)
- **On-behalf-of settlement.** Designating the connected account affects settlement, statement information, applicable fee structure and payout delay. A payments capability is required. For Accounts v2, the connected account needs Merchant, plus Recipient and active transfers for destination and separate charges and transfers. Accounts under the recipient service agreement cannot use `on_behalf_of`. For separate charges and transfers, the Subscription is on the platform and transfers are created independently. Configure tax liability and invoice issuer independently of that designation. [Raw lines 121–166.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L121-L166)

A platform cannot update or cancel a Subscription created by another platform. It cannot add an invoice application fee to an Invoice it did not create or one that contains items it did not create. A connected account needs the full Stripe Dashboard to manage its own customers’ Subscriptions. [Raw lines 33–40.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L33-L40)

### Application fees and lifecycle

The recurring `application_fee_percent` accepts 0–100 with up to two decimals and applies to the final billing-cycle Invoice amount after items, discounts and balance adjustments and before Stripe fees. It does not apply to invoices outside the subscription billing period, including immediately invoiced prorations. Set `application_fee_amount` directly on those invoices when charging a fee. Per-invoice `application_fee_amount` overrides the calculated percentage fee and is capped at the final charge. The guide describes using `invoice.created` to set an invoice-level fee programmatically. [Raw lines 308–381.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L308-L381)

The guide distinguishes a Subscription whose status becomes `paused`, which stops invoicing until resume, from pausing payment collection, during which invoices continue. It distinguishes invoice finalization failure from payment failure and limits its `incomplete` statement on failed collection to the first invoice. The trial path can create an immediate zero-amount Invoice without requiring a payment method at creation. [Raw lines 248–284](../../raw/stripe-connect-subscriptions-2026-11-07.md#L248-L284) and [387–416.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L387-L416)

### Disconnect behavior

Disconnection does not automatically cancel Subscriptions. The guide distinguishes these payment and invoice outcomes. [Raw lines 432–452.](../../raw/stripe-connect-subscriptions-2026-11-07.md#L432-L452)

| Charge pattern | Documented behavior after disconnect |
| --- | --- |
| Direct charges | The Subscription continues on the connected account. An existing `application_fee_percent` continues to pay the platform. The platform can remove it before disconnection, and the connected account can clear the field through the API afterward. |
| Destination charges | Subscriptions continue generating invoices, which cannot finalize while the destination is disconnected. |
| Separate charges and transfers | Subscriptions continue generating invoices but cannot transfer funds to a connected account. |
| Destination charges with `on_behalf_of` | For `charge_automatically` invoices, the guide says customers are not charged, and invoices stay draft with `auto_advance=false`. It directs reconnection or removal of the referenced fields followed by reattempting payment, without enumerating every required field or showing recovery. |

The capture supplies no observed subscription payment, account-specific eligibility or disconnect recovery result.

## Related Pages

- [[stripe-subscriptions#Integration Paths|Subscription integration paths]]
- [[source-stripe-connect-charges#Direct and indirect charges|Connect charge models]]
- [[source-stripe-connect-invoices#Account context and application fees|Connect invoice context and fees]]
- [[source-stripe-connect-integrate-billing-connect#November 2026 Billing with Connect|Separate Accounts v2 SaaS billing and Stripe Balance paths]]

## Raw Sources

- [[raw/stripe-connect-subscriptions-2026-11-07|November 7, 2026 Connect subscriptions and disconnect behavior guide]]

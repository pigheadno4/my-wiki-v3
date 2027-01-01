---
title: "November 2026 Marketplace application fees"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/app-fees"
raw_files:
  - "stripe-connect-marketplace-tasks-app-fees-2026-11-07.md"
tags: [stripe, connect, marketplace, application-fees]
---

## November 2026 Marketplace application fees

This [[stripe|Stripe]] Connect task describes marketplace monetization when the platform pays Stripe transaction, connected-account and dispute fees. Those Stripe fees debit the platform balance.

### Destination charges

Set rules in the Dashboard Platform Pricing Tool or send an explicit `application_fee_amount` on the PaymentIntent. The explicit amount overrides the tool’s pricing logic. The Checkout fixture passes it in `payment_intent_data` together with `transfer_data.destination`.

After capture, the full charge amount transfers to the connected account’s pending balance. The application fee, capped at the charge amount, transfers back to the platform. Stripe fees debit the platform’s amount. The application fee is computed in the charge currency and settles in the connected account’s settlement currency, which can differ from the platform's currency on cross-border destination charges. Its availability follows the platform’s normal transfer schedule in the guide.

Collection creates an Application Fee object. The guide points to its `amount` for itemized reporting and to the Dashboard, API list and Sigma for retrieval. The USD 10 charge, USD 1.23 application fee, USD 0.59 Stripe fee and USD 0.64 platform remainder are values from the example.

- [[source-stripe-connect-platform-pricing-tools#November 2026 Connect Platform Pricing Tool]] — Connect Platform Pricing Tool scope, liability and pricing prerequisites.

- [[source-stripe-connect-platform-pricing-tools-pricing-schemes#November 2026 Connect platform pricing schemes]] — Connect Platform Pricing Tool scheme setup and conditions.

### Separate charges and transfers

The platform can retain revenue by reducing the amounts of its separate transfers to destination accounts. The example subtracts Stripe fees and two seller transfers from a USD 100 payment, leaving USD 6.80 on the platform. The guide describes keeping a ledger to track allocations. It separately describes a private-preview funds-segregation feature that can debit application fees directly from allocated funds during transfer. The capture provides no account-specific pricing or observed settlement.

## Related Pages

- [[source-stripe-api-application-fees#Related Pages]]
- [[source-stripe-connect-charges#Direct and indirect charges]]
- [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges#November 2026 Marketplace destination charges]]
- [[source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers#November 2026 Marketplace separate charges and transfers]]
- [[source-stripe-connect-funds-segregation#Capture and transfer]]

## Raw Sources

- [[raw/stripe-connect-marketplace-tasks-app-fees-2026-11-07|Collect application fees]]

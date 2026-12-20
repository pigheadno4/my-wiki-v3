---
title: "Stripe Organization Customer and Payment Method Sharing"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/orgs/sharing/customers-payment-methods"
raw_files:
  - "stripe-get-started-account-orgs-sharing-customers-payment-methods-2026-11-07.md"
tags: [stripe, organizations, customers, payment-methods]
---

## November 2026 Stripe organization customer and payment method sharing

The guide starts with an Organization of standalone accounts, an Organization sandbox for testing and customer consent before enabling sharing across accounts or legal entities. The business obtains and confirms consent. In **Organization settings > Customer and payment method sharing**, select at least two accounts, confirm consent and enable. The procedure gives no self-service reversal. Contact Stripe to disable sharing.

Creating or expanding a group triggers a check for Customer IDs present in multiple affected accounts. Stripe Support must resolve duplicates before proceeding. Existing Customers and PaymentMethods become usable from other group accounts after the initial sync, which can take minutes to hours, or days to weeks for large groups. The setup guide describes new Customers and PaymentMethods as shared immediately (raw line 36). The companion [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works#November 2026 Stripe organization sharing behavior|sharing behavior guide]] says peer accounts can take a few seconds to see a new Customer or newly attached PaymentMethod (companion raw lines 53 and 78).

### Use and maintain shared records

The Checkout fixture requests Customer creation and payment method saving. The guide says that after payment completion Stripe shares the two new records, emits `customer.created` for each account’s Customer instance and emits `payment_method.attached` only for the originating account. Updating shared `email` and `metadata` propagates those values and emits `customer.updated` for each group account.

Group accounts can list a Customer’s saved card payment methods. With methods saved across many accounts, retrieval covers the requesting account and four other accounts selected by most recently attached payment methods. Updating or removing a shared method syncs across the group and triggers `payment_method.updated` or `payment_method.detached`. Changes can affect subscriptions using that method.

The guide separately illustrates a one-time payment and a subscription for a shared Customer in another group account. The subscription-mode example leaves recurring settings out of its inline `price_data`, so it only illustrates the shared Customer scope. Payments are visible to their owning account and the Organization. Sharing does not give sibling accounts payment visibility.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-orgs#November 2026 Stripe organizations overview]]
- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works#November 2026 Stripe organization sharing behavior]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-api-customers-object#September 2026 Endive additional shared Customer fields]]

## Raw Sources

- [[raw/stripe-get-started-account-orgs-sharing-customers-payment-methods-2026-11-07|November 2026 capture]]

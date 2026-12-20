---
title: "November 2026 Connect Marketplace quickstart"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/quickstart"
raw_files:
  - "stripe-connect-marketplace-quickstart-2026-11-07.md"
tags: [stripe, connect, marketplace, checkout]
---

## November 2026 Connect Marketplace quickstart

This [[stripe|Stripe]] Connect capture illustrates a hosted Checkout marketplace flow. The platform creates connected recipients, maintains the seller-linked catalog on its own account, and routes funds to the connected account from Checkout.

### Recipient account and hosted onboarding

The v2 Account examples request Express Dashboard with application fee and loss collectors, a US company identity fixture, and Recipient `stripe_balance.stripe_transfers`. Creating the Account returns an ID in the examples. A request for the capability does not establish that it is active.

The v2 Account Link samples pass `use_case.account_onboarding.configurations=['recipient']`. Their effective request API versions are unspecified. The separate [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal|September Endive changelog]] says Create requests with `configurations` in either use case fail on `2026-09-30.endive` or later, and that Stripe determines which configurations require onboarding. The older-shaped samples do not establish compatibility with that release.

The guide says the onboarding return shows that the account entered and exited the flow. Outstanding requirements and requested capability status need their own check. It describes refreshing for expired or previously visited links, loss of platform access to the account, or account rejection. The refresh handler creates a new onboarding link and redirects to it. The examples use placeholder URLs.

### Platform catalog and Checkout variants

- The main examples create Product and Price on the platform and typically put `stripeAccount` metadata on both. Active Price search uses that metadata and expands `data.product`. The Ruby creation snippet writes `stripe_account` on both, but its search uses `stripeAccount`. The Next.js snippet writes seller metadata on Product and omits it from Price creation, although its search filters Price metadata. These are differences between captured examples.
- The introduction specifies one-time hosted payments. The main Node and Go examples determine `payment` or `subscription` from Price type. The snippets show destination under `payment_intent_data.transfer_data` for payment and `subscription_data.transfer_data` for subscription. The hard-coded application fee value of 123 belongs to those examples and corresponding language fixtures.
- The separate Next.js excerpt passes an existing `mode` value, adds the destination and fee 123 under `payment_intent_data` when `accountId` exists, and otherwise submits with no such routing in that excerpt. It shows no parallel `subscription_data` branch. The main flow redirects to the hosted `session.url`. These request examples show no confirmed recurring checkout result.

### Payment result and fulfillment

The sample done pages display a success message and use or read a Session ID from the URL. That display establishes no payment or fulfillment outcome. The guide instructs obtaining a webhook endpoint secret. Several snapshot-handler fixtures include an unsigned fallback and placeholder fulfillment handlers for `checkout.session.completed` and `checkout.session.async_payment_failed`. The separate Ruby thin example checks the literal `v2.account.created` and illustrates fetching the related object and event. Its example does not establish the supported event catalog or verified delivery.

The separate [[source-stripe-checkout-fulfillment#Key Takeaways|Checkout fulfillment guide]] illustrates verifying signatures against the raw payload with the endpoint secret, checking the retrieved Session's `payment_status` and fulfilling idempotently by Session ID. Delayed methods can succeed after session completion and have a separate `checkout.session.async_payment_succeeded` event. The quickstart's examples do not demonstrate that fulfillment pattern or verify a live payment.

## Related Pages

- [[stripe-connect-transfers#Related routes]]
- [[source-stripe-connect-charges#November 2026 Connect charge types]]
- [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal]]
- [[source-stripe-checkout-fulfillment#Key Takeaways]]

## Raw Sources

- [[raw/stripe-connect-marketplace-quickstart-2026-11-07|Marketplace quickstart]]

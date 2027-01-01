---
title: "November 2026 Connect Marketplace quickstart"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/quickstart"
raw_files:
  - "stripe-connect-marketplace-quickstart-2026-12-29.md"
  - "stripe-connect-marketplace-quickstart-2026-11-07.md"
tags: [stripe, connect, marketplace, checkout]
---

## December 29, 2026 · Marketplace quickstart

The platform onboards connected recipients, creates a seller-linked catalog on its own account and redirects customers to Stripe-hosted Checkout. The guide introduces one-time payments and also shows how to route subscription payments to a connected account and take a percentage fee.

- The v2 Account example requests Recipient `stripe_balance.stripe_transfers`. Neither the account ID nor the onboarding return establishes capability activation or clearance of outstanding requirements. The refresh handler creates a new Account Link and redirects the recipient when the link expires, was already visited, the platform loses access or the account is rejected.
- The Node example selects `subscription` for a recurring Price and `payment` otherwise. It sets `transfer_data.destination` under `subscription_data` or `payment_intent_data` respectively. The Next.js excerpt adds routing only when `accountId` is present. The success page and sample webhook logging do not establish fulfillment.

> [!warning] Contradiction
> The quickstart still passes `use_case.account_onboarding.configurations` in v2 Account Link creation without specifying the request API version. The September Endive change recorded in the earlier chapter says Create requests containing this field fail on `2026-09-30.endive` or later. The sample does not establish compatibility with those versions.

On 2026-11-07 the fee prose described an amount and the Node sample used `application_fee_amount` of 123 in both modes. On 2026-12-29 the guide distinguishes fixed one-time fees from subscription percentages and the subscription example uses `application_fee_percent` of 10. The one-time amount and connected destination remain unchanged (2026-11-07 lines 244–283, 2311–2317 and 2026-12-29 lines 296–335, 2338–2344). Next.js now branches by mode when `accountId` is present and writes the seller metadata on Price as well as Product. Ruby now writes `stripeAccount` to match its Price search and checks `v2.core.account.created` instead of `v2.account.created` in its thin handler (2026-11-07 lines 341–363, 439–448, 542–566, 1998–2083 and 2026-12-29 lines 339–361, 437–446, 540–565, 1999–2094).

Evidence — [[raw/stripe-connect-marketplace-quickstart-2026-12-29|Marketplace quickstart, December 29]] · 2026-12-29 lines 122–175, 176–335, 1999–2094, 2284–2316 and 2334–2366

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect Marketplace quickstart

This [[stripe|Stripe]] Connect capture illustrates a hosted Checkout marketplace flow. The platform creates connected recipients, maintains the seller-linked catalog on its own account, and routes funds to the connected account from Checkout.

### Recipient account and hosted onboarding

The v2 Account examples request Express Dashboard with application fee and loss collectors, a US company identity fixture, and Recipient `stripe_balance.stripe_transfers`. Creating the Account returns an ID in the examples. A request for the capability does not establish that it is active. [lines 161–196](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L161-L196).

The v2 Account Link samples pass `use_case.account_onboarding.configurations=['recipient']`. Their effective request API versions are unspecified. The separate [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal|September Endive changelog]] says Create requests with `configurations` in either use case fail on `2026-09-30.endive` or later, and that Stripe determines which configurations require onboarding. The older-shaped samples do not establish compatibility with that release. [lines 197–215](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L197-L215).

The guide says the onboarding return shows that the account entered and exited the flow. Outstanding requirements and requested capability status need their own check. It describes refreshing for expired or previously visited links, loss of platform access to the account, or account rejection. The refresh handler creates a new onboarding link and redirects to it. The examples use placeholder URLs. [lines 2257–2289](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L2257-L2289).

### Platform catalog and Checkout variants

- The main examples create Product and Price on the platform and typically put `stripeAccount` metadata on both. Active Price search uses that metadata and expands `data.product`. [lines 123–156](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L123-L156), [lines 217–226](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L217-L226). The Ruby creation snippet writes `stripe_account` on both, but its search uses `stripeAccount`. [lines 341–363](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L341-L363), [lines 439–448](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L439-L448). The Next.js snippet writes seller metadata on Product and omits it from Price creation, although its search filters Price metadata. [lines 1998–2042](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L1998-L2042). These are differences between captured examples.
- The introduction specifies one-time hosted payments. [line 11](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L11). The main Node and Go examples determine `payment` or `subscription` from Price type. The snippets show destination under `payment_intent_data.transfer_data` for payment and `subscription_data.transfer_data` for subscription. The hard-coded application fee value of 123 belongs to those examples and corresponding language fixtures. [lines 244–283](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L244-L283), [lines 903–958](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L903-L958).
- The separate Next.js excerpt passes an existing `mode` value, adds the destination and fee 123 under `payment_intent_data` when `accountId` exists, and otherwise submits with no such routing in that excerpt. It shows no parallel `subscription_data` branch. [lines 2055–2083](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L2055-L2083). The main flow redirects to the hosted `session.url`. These request examples show no confirmed recurring checkout result.

### Payment result and fulfillment

The sample done pages display a success message and use or read a Session ID from the URL. That display establishes no payment or fulfillment outcome. [lines 26–43](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L26-L43). The guide instructs obtaining a webhook endpoint secret. [lines 2327–2339](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L2327-L2339). Several snapshot-handler fixtures include an unsigned fallback and placeholder fulfillment handlers for `checkout.session.completed` and `checkout.session.async_payment_failed`. [lines 711–753](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L711-L753). The separate Ruby thin example checks the literal `v2.account.created` and illustrates fetching the related object and event. [lines 542–566](../../raw/stripe-connect-marketplace-quickstart-2026-11-07.md#L542-L566). Its example does not establish the supported event catalog or verified delivery.

The separate [[source-stripe-checkout-fulfillment#Key Takeaways|Checkout fulfillment guide]] illustrates verifying signatures against the raw payload with the endpoint secret, checking the retrieved Session's `payment_status` and fulfilling idempotently by Session ID. [Fulfillment signature workflow, lines 101–129](../../raw/stripe-checkout-fulfillment-2025.md#L101-L129). Delayed methods can succeed after session completion and have a separate `checkout.session.async_payment_succeeded` event. The quickstart's examples do not demonstrate that fulfillment pattern or verify a live payment.

## Related Pages

- [[stripe-connect-transfers#Related routes]]
- [[source-stripe-connect-charges#November 2026 Connect charge types]]
- [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal]]
- [[source-stripe-checkout-fulfillment#Key Takeaways]]

## Raw Sources

- [[raw/stripe-connect-marketplace-quickstart-2026-12-29|December 29, 2026 · Marketplace quickstart]]

- [[raw/stripe-connect-marketplace-quickstart-2026-11-07|Marketplace quickstart]]

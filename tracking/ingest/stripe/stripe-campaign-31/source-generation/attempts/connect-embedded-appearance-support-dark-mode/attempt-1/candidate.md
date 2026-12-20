---
title: "November 2026 fully embedded Connect integration"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/build-full-embedded-integration"
raw_files:
  - "stripe-connect-embedded-appearance-support-dark-mode-2026-11-07.md"
  - "stripe-connect-build-full-embedded-integration-2026-11-07.md"
tags: [stripe, connect, embedded-components, account-sessions, direct-charges]
---

## November 2026 fully embedded Connect integration

The November 7, 2026 guide describes a fully embedded Connect platform. Connected accounts use the platform website and have no Stripe Dashboard. Stripe manages credit and fraud risk and contacts connected accounts directly for risk and compliance actions. Register and verify the platform, complete its profile and branding, and choose who controls pricing. In the documented Stripe-controlled pricing example, the v1 Create request sets `controller.stripe_dashboard.type=none` and requests `card_payments` and `transfers`. The response illustrates Stripe handling losses and requirement collection with `controller.fees.payer=account` (raw lines 9–69).

### Account Sessions, components and onboarding

Provide Account onboarding, Account management and Notification banner, plus Documents when Stripe directly charges its fees to connected accounts. Tax invoice and 1099 email notifications follow that same direct-fee condition. Provide a way to submit dispute evidence for individual payments, through an API or component. The guide recommends offering an embedded Balances or Payouts route for adding funds to avoid negative balances (lines 30–36, 72–89, 912–923).

An `AccountSession` enables specific components and features. Prefill known account information before onboarding. In the illustrated Stripe-loss model, when onboarding completes the connected account must update sensitive payout or legal-entity fields itself. Present onboarding to the primary owner. Use `details_submitted` from `account.updated` or Account Retrieve to decide whether to show onboarding again. Use `onExit` for navigation and `charges_enabled` for payment readiness. The components separately support risk alerts, account management, payments, and payouts (lines 102–177, 179–325).

#### November 2026 Connect web embedded appearance and dark mode

The [November 7, 2026 Connect dark mode guide](https://docs.stripe.com/connect/embedded-appearance-support-dark-mode) uses the web application's current theme to keep Connect embedded components in sync. Use app-specific appearance variables. Stripe's dark preset and the example light and dark values are starting points (appearance guide lines 9–56).

Initialize `@stripe/connect-js` with `loadConnectAndInitialize`, the publishable key and `fetchClientSecret`, choosing `appearance.variables` for the application's current mode. After a theme toggle, call the initialized instance's `update` with the new mode's `appearance.variables`. The application manages the mode. The guide demonstrates no automatic system-theme detection or tested rendering outcome (appearance guide lines 58–86). See [Supported appearance options](https://docs.stripe.com/connect/embedded-appearance-options.md) for the separate property reference.

### Direct charges and payment status

For businesses transacting directly with shoppers, the guide uses direct charges. Its hosted Checkout request uses the connected account's `Stripe-Account` context and optional `payment_intent_data[application_fee_amount]`. Its Payment Element path instead creates a PaymentIntent under that same connected context with a server-controlled amount. The two PaymentIntent cURL examples put `application_fee_amount` at the top level (lines 428 and 446), while the accompanying prose names `payment_intent_data[application_fee_amount]` (line 454). That wording conflict remains unresolved by the examples. See [[stripe-connect-transfers#Transfers]] for separate charge and transfer routing (lines 327–456).

The Checkout prose says `checkout.session.completed` is sent when payment completes, but its delayed-method table describes authorization at `completed` and instructs the platform to wait for payment success or failure. It fulfills on `checkout.session.async_payment_succeeded` and separately handles `checkout.session.async_payment_failed`. The PaymentIntent flow uses `payment_intent.succeeded` for fulfillment and treats `processing` as pending before success or failure. The guide discusses early fulfillment of digital goods as a business choice during `processing`. Use server events and [[source-stripe-checkout-fulfillment#Key Takeaways]] for the separate fulfillment authority (lines 390–404, 898–910).

The Payment Element uses the Intent client secret with the publishable-key client scoped to the same connected account. The guide says to avoid logging, manually embedding in URLs, or exposing the secret beyond the customer. Separately, its return-page example describes Stripe appending `payment_intent` and `payment_intent_client_secret` to the `return_url`. Retrieve the Intent to choose a customer display state (lines 458–555, 639–645, 736–852).

### Live Site links and email routing

Set the Site links URLs for payments and account workflows before creating an `AccountSession` or `AccountLink` in live mode. Testing uses the same URLs. The guide separately describes configuring the sending domain as part of email setup (lines 923–935, 950–952). Provide routes for Notification banner, Account management, Payments, Payouts and Balances, plus Documents when Stripe directly collects fees. Use Stripe's emailed `stripe_account_id` query value to identify the connected account and verify its user is authenticated before displaying the correct component. The captured demo and test descriptions establish no live eligibility or payment result (lines 912–965).

## Related Pages

- [[stripe]] and [[stripe-index#Account Sessions]] — provider and Account Session navigation.
- [[source-stripe-api-account-sessions#Related Pages]] — Account Session operation scope.
- [[source-stripe-connect-account-emails-config]] and [[source-stripe-api-authentication#Connected-account request context]] — linked email and request-context topics.
- [[source-stripe-checkout-fulfillment#Key Takeaways]] — Checkout payment-status and fulfillment guidance.

## Raw Sources

- [[raw/stripe-connect-embedded-appearance-support-dark-mode-2026-11-07|Connect embedded appearance and dark mode, captured 2026-11-07]]
- [[raw/stripe-connect-build-full-embedded-integration-2026-11-07|Fully embedded Connect platform integration, 2026-11-07]]

---
title: "November 2026 fully embedded Connect integration"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/build-full-embedded-integration"
raw_files:
  - "stripe-connect-supported-embedded-components-notification-banner-2026-11-07.md"
  - "stripe-connect-embedded-appearance-support-dark-mode-2026-11-07.md"
  - "stripe-connect-embedded-comms-2026-11-07.md"
  - "stripe-connect-build-full-embedded-integration-2026-11-07.md"
tags: [stripe, connect, embedded-components, account-sessions, direct-charges]
---

## November 2026 fully embedded Connect integration

The November 7, 2026 guide describes a fully embedded Connect platform. Connected accounts use the platform website and have no Stripe Dashboard. Stripe manages credit and fraud risk and contacts connected accounts directly for risk and compliance actions. Register and verify the platform, complete its profile and branding, and choose who controls pricing. In the documented Stripe-controlled pricing example, the v1 Create request sets `controller.stripe_dashboard.type=none` and requests `card_payments` and `transfers`. The response illustrates Stripe handling losses and requirement collection with `controller.fees.payer=account` (raw lines 9–69).

### Account Sessions, components and onboarding

Provide Account onboarding, Account management and Notification banner, plus Documents when Stripe directly charges its fees to connected accounts. Tax invoice and 1099 email notifications follow that same direct-fee condition. Provide a way to submit dispute evidence for individual payments, through an API or component. The guide recommends offering an embedded Balances or Payouts route for adding funds to avoid negative balances (lines 30–36, 72–89, 912–923).

An `AccountSession` enables specific components and features. Prefill known account information before onboarding. In the illustrated Stripe-loss model, when onboarding completes the connected account must update sensitive payout or legal-entity fields itself. Present onboarding to the primary owner. Use `details_submitted` from `account.updated` or Account Retrieve to decide whether to show onboarding again. Use `onExit` for navigation and `charges_enabled` for payment readiness. The components separately support risk alerts, account management, payments, and payouts (lines 102–177, 179–325).

- [[source-stripe-connect-embedded-payments-quickstart#November 2026 Connect embedded Payments quickstart]] — Dated Connect embedded Payments setup with server-created Account Sessions.

- [[raw/stripe-connect-customize-connect-embedded-components-2026-11-07]] — Exact November Connect embedded component customization archive.

- [[source-stripe-connect-dashboard-onboarding-insights#November 2026 Connect Dashboard Onboarding Insights]] — Dated Dashboard onboarding insights measures and eligibility.

- [[source-stripe-connect-embedded-appearance-options#November 2026 Connect embedded component appearance]] — Dated Connect web embedded component styling, variables and component scope.

- [[source-stripe-connect-build-full-embedded-integration#November 2026 Connect web embedded appearance and dark mode]] — Dated Connect web appearance initialization and application-managed dark mode.

- [[source-stripe-connect-embedded-risk#November 2026 Connect embedded Managed Risk]] — Dated risk communications, component routes and Managed Risk scope.

- [[source-stripe-connect-marketplace-tasks-onboard#November 2026 Connect Marketplace onboarding]] — Dated Marketplace onboarding, account readiness and embedded or hosted paths.

- [[source-stripe-connect-migrate-from-api-onboarding#November 2026 migration from Connect API onboarding]] — Dated migration routes from fully owned API onboarding.

- [[source-stripe-connect-networked-onboarding#November 2026 Connect networked onboarding]] — Dated Connect reuse of verified business information in onboarding.

- [[raw/stripe-connect-supported-embedded-components-2026-11-07]] — Connect supported embedded components top-level selector.

- [[source-stripe-connect-supported-embedded-components-account-management#November 2026 Connect embedded account management]] — Embedded account management, Account Session permission and component configuration.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded balances]] — Connect embedded balances and role-scoped payout controls.

#### November 2026 Connect web embedded appearance and dark mode

The [November 7, 2026 Connect dark mode guide](https://docs.stripe.com/connect/embedded-appearance-support-dark-mode) uses the web application's current theme to keep Connect embedded components in sync. Use app-specific appearance variables. Stripe's dark preset and the example light and dark values are starting points (appearance guide lines 9–56).

Initialize `@stripe/connect-js` with `loadConnectAndInitialize`, the publishable key and `fetchClientSecret`, choosing `appearance.variables` for the application's current mode. After a theme toggle, call the initialized instance's `update` with the new mode's `appearance.variables`. The application manages the mode. The guide demonstrates no automatic system-theme detection or tested rendering outcome (appearance guide lines 58–86). See [Supported appearance options](https://docs.stripe.com/connect/embedded-appearance-options.md) for the separate property reference.

- [[source-stripe-connect-embedded-appearance-options#Shared variables and overlays]] — See the detailed November Connect appearance source for supported variables and popup scope.

#### November 2026 Connect embedded notification banner

Show the banner after initial onboarding, once the connected account has `details_submitted`. It surfaces risk interventions that require a response or currently due requirements. Without `details_submitted` it renders no UI, while an account with no banner items can load the component without content. [Display and onboarding gates](../../raw/stripe-connect-supported-embedded-components-notification-banner-2026-11-07.md#L5-L11) · [Empty content and onboarding](../../raw/stripe-connect-supported-embedded-components-notification-banner-2026-11-07.md#L122-L131)

Enable `components.notification_banner` in the connected account’s Account Session and render `notification-banner` in ConnectJS. Enabling `external_account_collection` requires Stripe user authentication unless `disable_stripe_user_authentication=true` is set for an eligible account. The component guide says `disable_stripe_user_authentication` normally defaults to the opposite of external account collection. When `external_account_collection` is unset, it normally defaults to `true`. With `controller.requirement_collection=stripe`, both flags default to `false`. The opt-out can be `true` only with `controller.requirement_collection=application`. Stripe recommends platform 2FA or equivalent and describes liability for unrepaid connected-account negative balances for supported configurations such as Custom. The separate demo note gives Custom accounts without Dashboard access as a production example that needs no user authentication. [Demo scope](../../raw/stripe-connect-supported-embedded-components-notification-banner-2026-11-07.md#L9-L11) · [Session and authentication rules](../../raw/stripe-connect-supported-embedded-components-notification-banner-2026-11-07.md#L17-L53)

The [[source-stripe-api-account-sessions-object#November 2024 Acacia Account Session authentication response|2024-11-20 Acacia changelog]] separately makes the authentication field always present in supported Account Session responses, including Notification banner, and describes a `false` default for all accounts in its dated scope. Retain the November 2026 component guide’s collector-specific request defaults alongside that historical response description. The two captures leave a universal effective default unverified. [Dated response description](../../raw/stripe-changelog-acacia-2024-11-20-account-sessions-stripe-authentication-response-2026-11-07.md#L5-L25)

The client defaults to `currently_due` and omits future requirements. Choosing `eventually_due` includes both currently and eventually due requirements. React collection options are set on initial render. The HTML and JavaScript method table prints `future_requirements` in the type but uses `futureRequirements` in its default and JavaScript example. The optional notification callback reports `total` and `actionRequired`. The sample uses those counts for action needed, items in review or no items. The guide gives a sandbox address-mismatch example and suggests checking zero notifications and the loader signal when the mounted component has no content. [Collection options](../../raw/stripe-connect-supported-embedded-components-notification-banner-2026-11-07.md#L55-L80) · [Callbacks and diagnostics](../../raw/stripe-connect-supported-embedded-components-notification-banner-2026-11-07.md#L82-L131)

### Direct charges and payment status

For businesses transacting directly with shoppers, the guide uses direct charges. Its hosted Checkout request uses the connected account's `Stripe-Account` context and optional `payment_intent_data[application_fee_amount]`. Its Payment Element path instead creates a PaymentIntent under that same connected context with a server-controlled amount. The two PaymentIntent cURL examples put `application_fee_amount` at the top level (lines 428 and 446), while the accompanying prose names `payment_intent_data[application_fee_amount]` (line 454). That wording conflict remains unresolved by the examples. See [[stripe-connect-transfers#Transfers]] for separate charge and transfer routing (lines 327–456).

The Checkout prose says `checkout.session.completed` is sent when payment completes, but its delayed-method table describes authorization at `completed` and instructs the platform to wait for payment success or failure. It fulfills on `checkout.session.async_payment_succeeded` and separately handles `checkout.session.async_payment_failed`. The PaymentIntent flow uses `payment_intent.succeeded` for fulfillment and treats `processing` as pending before success or failure. The guide discusses early fulfillment of digital goods as a business choice during `processing`. Use server events and [[source-stripe-checkout-fulfillment#Key Takeaways]] for the separate fulfillment authority (lines 390–404, 898–910).

The Payment Element uses the Intent client secret with the publishable-key client scoped to the same connected account. The guide says to avoid logging, manually embedding in URLs, or exposing the secret beyond the customer. Separately, its return-page example describes Stripe appending `payment_intent` and `payment_intent_client_secret` to the `return_url`. Retrieve the Intent to choose a customer display state (lines 458–555, 639–645, 736–852).

- [[raw/stripe-connect-direct-charges-2026-11-07]] — Exact November Connect direct-charge integration guide.

- [[source-stripe-connect-saas-tasks-accept-payment#November 2026 acceptance of direct charges in Connect SaaS]] — Connect SaaS hosted Checkout direct charges and fulfillment scope.

### Live Site links and email routing

Set the Site links URLs for payments and account workflows before creating an `AccountSession` or `AccountLink` in live mode. Testing uses the same URLs. The guide separately describes configuring the sending domain as part of email setup (lines 923–935, 950–952). Provide routes for Notification banner, Account management, Payments, Payouts and Balances, plus Documents when Stripe directly collects fees. Use Stripe's emailed `stripe_account_id` query value to identify the connected account and verify its user is authenticated before displaying the correct component. The captured demo and test descriptions establish no live eligibility or payment result (lines 912–965).

- [[source-stripe-connect-dashboard-remediation-links#November 2026 Connect Dashboard remediation links]] — Dated Connect Dashboard remediation-link lifecycle and messaging.

- [[source-stripe-connect-build-full-embedded-integration#November 2026 Connect embedded communications]] — Dated Connect embedded communications and email routing.

- [[source-stripe-connect-embedded-risk#November 2026 Connect embedded Managed Risk]] — Dated risk communications, component routes and Managed Risk scope.

#### November 2026 Connect embedded communications

The [November 7, 2026 embedded communications guide](https://docs.stripe.com/connect/embedded-comms) specifies which emails Stripe sends directly to connected accounts: account-information verification, compliance and risk messages, and tax-invoice or 1099 availability only when Stripe collects its fees directly from the connected account. The platform sends other payment-related messages. The dispute example listens for connected-account `charge.dispute.created` and uses the Disputes API for details (communications guide lines 9–24).

The communications guide requires Site links before a live Account Session. Its sandbox uses the same URLs. For an action handled by an embedded component, choose **Yes** and provide its host URL. Otherwise choose **No** and provide the URL where the action can be completed. Use **Validate** to check the links. Set Notification banner, Account management, Payments, Payouts and Balances URLs, plus Documents when Stripe collects fees directly. Stripe appends `stripe_account_id` to the email redirect for identification. The platform verifies authentication separately before showing the component. The full integration above also covers AccountLink setup in its own scope (communications guide lines 26–45).

In Connect email settings, customize branding and the sending domain. Stripe determines the actual sending address. Preview the content and links or send a test. **Emails to this account** appears on account details only after Stripe has sent an email to the account. Select an entry to see the content, recipient and available status such as delivered or opened. The guide supplies no observed live routing or delivery result (communications guide lines 47–65). See [[source-stripe-connect-account-emails-config#November 2026 Connect account emails]] for the separate configuration guide.

## Related Pages

- [[stripe]] and [[stripe-index#Account Sessions]] — provider and Account Session navigation.
- [[source-stripe-api-account-sessions#Related Pages]] — Account Session operation scope.
- [[source-stripe-connect-account-emails-config]] and [[source-stripe-api-authentication#Connected-account request context]] — linked email and request-context topics.
- [[source-stripe-checkout-fulfillment#Key Takeaways]] — Checkout payment-status and fulfillment guidance.

- [[source-stripe-connect-embedded-support#November 2026 Connect embedded support]] — Dated Connect embedded support surfaces and configured scope.

- [[raw/stripe-connect-get-started-connect-embedded-components-2026-11-07]] — Exact Connect embedded component platform-variant index.

## Raw Sources

- [[raw/stripe-connect-embedded-appearance-support-dark-mode-2026-11-07|Connect embedded appearance and dark mode, captured 2026-11-07]]
- [[raw/stripe-connect-embedded-comms-2026-11-07|Email communications in embedded Connect integrations, captured 2026-11-07]]
- [[raw/stripe-connect-build-full-embedded-integration-2026-11-07|Fully embedded Connect platform integration, 2026-11-07]]
- [[raw/stripe-connect-supported-embedded-components-notification-banner-2026-11-07|Connect embedded notification banner]]

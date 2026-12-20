---
title: "November 2026 embedded Connect onboarding"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/embedded-onboarding"
raw_files:
  - "stripe-connect-embedded-onboarding-2026-11-07.md"
tags: [stripe, connect, onboarding, embedded-components, account-sessions]
---

## November 2026 embedded Connect onboarding

The November 7, 2026 [[stripe|Stripe]] guide describes the embedded Account onboarding component, which reads Account requirements, provides a localized form with validation, and supports networked onboarding. A country supplied at Account creation or a capability request prevents the owner from changing country. Otherwise full Dashboard users can choose an acquiring country, Express users choose from the platform's configured countries, and accounts with no Dashboard choose an acquiring country only when Stripe collects requirements. Otherwise the platform must set country and request capabilities. The illustrated Accounts v1 Dashboard type is immutable (raw lines 9–54).

- [[source-stripe-connect-design-an-integration#November 2026 Connect onboarding surfaces and eligibility]] — Connect hosted, embedded, networked and API onboarding surfaces and eligibility.

- [[source-stripe-connect-onboarding-quickstart#November 2026 Connect onboarding quickstart choices]] — Interactive Connect onboarding configuration, v1 and v2 fixture boundaries, and hosted and embedded lifecycle.

### Requirements and agreements

The account holder can edit and confirm prefilled data before accepting the service agreement. Use `exclude` to hide listed requirements or `only` to restrict access to the listed requirements through the component. Upfront and incremental collection target `eventually_due` and `currently_due`, respectively. The platform can include future requirements when it owns collection. Such platforms can handle acceptance themselves and customize policy links while incorporating Stripe's terms and securing acceptance (raw lines 56–125).

### Session, status and authentication

Enable `account_onboarding` in a server-created Account Session and render `account-onboarding` after ConnectJS initialization. The example's exit handler records an exit. Use `account.updated` and the Account's outstanding requirements to decide when to send the user back. Fields still `currently_due` when the deadline arrives become `past_due` and their corresponding functionality is disabled. When `controller.requirement_collection=stripe`, the platform stops receiving updates to identity information in `company` and `individual` after creating an Account Link or Account Session. This does not replace monitoring the requirements (raw lines 127–211).

The authentication section says Stripe user authentication is enabled by default and documents `disable_stripe_user_authentication` for supported configurations such as Custom. It says the platform assumes liability if those accounts cannot repay negative balances, and recommends two-factor authentication or equivalent protection. The demo caveat separately describes no user authentication in production for Custom accounts without Stripe Dashboard access. The capture supplies no reason to apply that demo example across configurations or treat a component exit as verified onboarding (raw lines 22–24 and 213–217).

- [[source-stripe-connect-onboarding-quickstart#November 2026 Connect onboarding quickstart choices]] — Interactive Connect onboarding configuration, v1 and v2 fixture boundaries, and hosted and embedded lifecycle.

- [[source-stripe-api-v2-core-account-links-create#November 2026 SaaS hosted onboarding preview]] — Connect SaaS hosted onboarding preview and redirect transport guidance.

- [[raw/stripe-connect-supported-embedded-components-account-onboarding-2026-11-07]] — Account Onboarding embedded component variant selector.

## Related Pages

- [[source-stripe-connect-api-onboarding#November 2026 Connect API onboarding]] — Separate platform-built API flow.
- [[source-stripe-api-account-sessions-object#Client secret and component permissions]] — Session credentials and enablement.
- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding]] — Fully embedded platform implementation.

## Raw Sources

- [[raw/stripe-connect-embedded-onboarding-2026-11-07|Embedded Connect onboarding, captured 2026-11-07]]

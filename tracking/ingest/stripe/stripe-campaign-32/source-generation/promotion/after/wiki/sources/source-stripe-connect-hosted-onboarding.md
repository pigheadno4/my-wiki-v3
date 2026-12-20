---
title: "November 2026 Stripe-hosted Connect onboarding"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/hosted-onboarding"
raw_files:
  - "stripe-connect-hosted-onboarding-2026-11-07.md"
tags: [stripe, connect, onboarding]
---

## November 2026 Stripe-hosted Connect onboarding

This [[stripe|Stripe]] Accounts v1 guide covers the hosted form and its Account Link lifecycle. Configure the platform name, color and icon first. Stripe renders the form for the account's country, business type and requested capabilities.

- [[source-stripe-connect-design-an-integration#November 2026 Connect onboarding surfaces and eligibility]] — Connect hosted, embedded, networked and API onboarding surfaces and eligibility.

### Create and prefill

Setting the country or requesting capabilities fixes the country choice. With neither set, a full Dashboard account can choose any acquiring country and Stripe requests capabilities based on it. Express accounts choose from the countries configured in platform onboarding settings. A no-Dashboard account can choose any acquiring country if Stripe collects requirements. With platform collection, the custom flow sets the country and requests capabilities. The Dashboard type chosen at creation is permanent for that Account.

Prefill account details before generating the link. The connected account holder can review and edit the details before accepting the service agreement. The redirect section gives a broad warning about reading or writing information after link creation. Later, the guide specifically says platforms stop receiving identity-information updates after creating an Account Link or Account Session when Stripe collects requirements. Use the Account Object reference for field visibility.

Use `collection_options.fields=eventually_due` to collect up front or `currently_due` for incremental collection. When the platform collects requirements, the guide also offers `collection_options.future_requirements=include`.

- [[source-stripe-connect-onboarding-quickstart#November 2026 Connect onboarding quickstart choices]] — Interactive Connect onboarding configuration, v1 and v2 fixture boundaries, and hosted and embedded lifecycle.

### Secure redirects and status

- Use `account_onboarding` for a new account or newly outstanding requirements. Provide its temporary, single-use URL only to the authenticated account holder in the platform application. Email, text and link previews can spend a link before the user opens it.
- The server handling `refresh_url` generates a new link with the same parameters and redirects the account holder. Expiration, a repeat visit and a preview are documented triggers. The guide permits HTTP for both URLs in a sandbox and requires HTTPS in live mode.
- The `return_url` receives no state. It can be reached after completing the flow or using **Save for later**. Retrieve the Account's `requirements` or use `account.updated` to determine outstanding requirements. Unresolved `currently_due` fields move to `past_due` at the deadline and the corresponding functionality can be disabled. Neither returning nor closing the browser view establishes readiness.
- The `account_update` link displays populated fields for editing, with eligibility limited to accounts for which the platform collects requirements and that lack a Stripe-hosted Dashboard. The guide requires embedded components when there is no Stripe-hosted Dashboard and Stripe is liable for negative balances.
- The form supports web browsers. Mobile examples use Safari View Controller on iOS and Custom Tabs on Android. Embedded mobile and desktop web views are excluded.

- [[source-stripe-connect-onboarding-quickstart#November 2026 Connect onboarding quickstart choices]] — Interactive Connect onboarding configuration, v1 and v2 fixture boundaries, and hosted and embedded lifecycle.

## Related Pages

- [[source-stripe-api-account-links-create#Redirect handling]]
- [[source-stripe-api-account-links-create#Required fields and update eligibility]]
- [[source-stripe-api-accounts-object#Requirements and field visibility]]
- [[source-stripe-connect-api-onboarding#Related Pages]]
- [[source-stripe-connect-handle-verification-updates#November 2026 Connect verification updates]]

## Raw Sources

- [[raw/stripe-connect-hosted-onboarding-2026-11-07|Stripe-hosted onboarding]]

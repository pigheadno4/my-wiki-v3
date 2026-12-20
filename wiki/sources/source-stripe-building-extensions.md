---
title: "Stripe — Deprecated Legacy Connect Extensions"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/building-extensions"
raw_files:
  - "stripe-building-extensions-2026-11-07.md"
tags: [stripe, connect, stripe-apps, oauth, deprecation]
---

## Deprecation and migration route

The November 7, 2026 [[stripe|Stripe]] capture says new Connect extensions can no longer be built and [[stripe-apps|Stripe Apps]] replaces them. It keeps the original integration steps for historical reference and points existing extension operators to the separate [Stripe Apps migration guide](https://docs.stripe.com/stripe-apps/migrate-connect-extension.md) (raw lines 5–22).

## Historical OAuth and account scope

The legacy flow configured the extension's business details, branding, OAuth client ID and all redirect URIs in Dashboard. It used OAuth for Standard onboarding and advised against extension OAuth with Express. Development and production client IDs and redirect values served separate environments. The authorization screen let users allow or deny linking, and a successful link redirected to the configured URI. Store the returned `stripe_user_id` to identify the linked account (raw lines 26–83).

For connected-account API requests, use the extension account's secret key and the `Stripe-Account` header identifying the linked account. The historical `read_only` scope allowed most GET requests. The displayed curl omits an explicit GET selection despite the read-only prose. Extension webhook events identify the account where an event originated through the event's `account` property (raw lines 85–122).

The extension's own Stripe account could charge for its own application while linked accounts were read-only. The example flow associates the Customer record used to bill the app with the connected account ID (raw lines 124–128).

- [[raw/stripe-connect-oauth-changes-for-standard-platforms-2026-11-07]] — Exact dated Standard platform OAuth change reference.

## Disconnect and cleanup

When users disconnected their accounts, Stripe describes sending `account.application.deauthorized` to let the app clean up locally, such as disabling local access or removing stored data. The extension could also initiate disconnect via the OAuth deauthorization endpoint (raw lines 130–134). Keep this historical webhook and OAuth contract separate from Stripe Apps installation and authorization.

## Related Pages

- [[stripe-apps#Application Model]] — replacement platform and distinct permissions.
- [[source-stripe-api-apps-installs]] — current Stripe Apps install and reauthorization routes.
- [Migrate a Connect extension to Stripe Apps](https://docs.stripe.com/stripe-apps/migrate-connect-extension.md) — provider migration instructions.
- [Connect OAuth reference](https://docs.stripe.com/connect/oauth-reference.md) — legacy OAuth and deauthorization route.

## Raw Sources

- [[raw/stripe-building-extensions-2026-11-07|Stripe — Deprecated Legacy Connect Extensions, captured November 7, 2026]]

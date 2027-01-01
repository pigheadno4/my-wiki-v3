---
title: "PayPal JavaScript and React SDKs"
type: concept
category: technology
tags: [paypal, web-sdk]
---

## PayPal JavaScript and React SDKs

The PayPal web SDK guides cover JavaScript configuration, React integration and browser support. Check both SDK and npm package versions. The portal’s v5 examples use package-root imports. In the [[source-github-paypal-js|December 17 repository snapshot at 9ff5746]], core v12 and React v11 expose v6 at the package root and v5 through `/sdk-v5`. React v11 retains `/sdk-v6` and `/sdk-v6/server` as deprecated aliases. For payment flows, see [[paypal-checkout]] and [[paypal-vault]].

> [!warning] Contradiction - v6 availability
> [[source-github-ruleshub|RulesHub at f46b10a]] advises waiting for React, Apple Pay and Google Pay. The [[source-github-paypal-js|retained packages]] already expose a v6 React provider and wallet types, and the [[source-github-v6-web-sdk-sample-integration|direct v6 sample]] illustrates all three. Check the specific package and merchant prerequisites instead of using the migration pack as a support matrix.

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-v4-v6]] - 2026-12-26 · PayPal checkout.js migration from deprecated JavaScript SDK v4 to Web SDK v6, with eligibility checks before rendering and a required server migration to Orders v2 for Payments v1 callback users

### Earlier entries

- [[source-paypal-portal-sdk-js-reference]] - 2026-12-26 · PayPal JavaScript SDK v6 reference for web checkout eligibility and payment sessions, including `advanced_cards` for inline fields and `auto` as the only documented guest card presentation mode
- [[source-paypal-portal-sdk-js-v5-configuration]] - 2026-12-26 · JavaScript SDK v5 script configuration for `CardFields`, sandbox-only `buyer-country` and individual eligible payment buttons using `funding-eligibility` with `buttons`
- [[source-paypal-portal-sdk-react-reference]] - 2026-12-26 · React SDK v6 reference for checkout buttons, session hooks, card fields and server-side eligibility checks, with US-only Venmo one-time payments and conflicting subscription redirect guidance
- [[source-paypal-portal-reference-guidelines-browser-support]] - 2026-12-26 · JavaScript SDK v5 payment button browser support, including working third-party web views and PayPal’s warning against loading your own site in a web view

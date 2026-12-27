---
title: "Stripe — Store secret credentials and tokens in your app"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/store-secrets"
raw_files:
  - "stripe-stripe-apps-store-secrets-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide described how developers could use the Secret Store API to persist authentication credentials, keep users signed in to third-party services across Stripe sign-outs and pass secrets between a UI extension and its backend.

## Key takeaways and detail locators

- Stripe prohibited storing sensitive personal data, personal account numbers such as credit card numbers, and other data within PCI compliance using the Secret Store API. The guide described PCI compliance as a shared responsibility of Stripe and the business, applicable to any party processing, transmitting or storing credit card data (L19).
- Each app had one `account` scope accessible to all Dashboard users of the installing Stripe account and the app backend. Each user had one `user` scope per app accessible to that Dashboard user and the app backend. Each scope held up to 10 secrets (L25–32).
- The guide said only one app could be published per account, published apps could never share secrets and third-party app requests could never access the app’s secrets (L23).

> [!warning] Contradiction
> The guide limited access to the app and the users who owned the secrets (L9), yet described an uploaded app’s secrets as accessible only by other apps the developer had uploaded (L23). The latter statement also conflicts with the [[source-stripe-api-apps-secret-store-secret-resource#Secret Store scope and app isolation|Secret Store family reference]] statement (L27) that other apps cannot view an app’s secrets. Actual cross-app access remains unresolved.

- Setting a secret required adding `secret_write` and specifying a name and scope. The optional `expires_at` value was a Unix timestamp in seconds, neither in the past nor more than 100 years ahead. The guide said expired secrets were automatically deleted (L45–61).
- The guide described setting, finding and deleting secrets by name and scope, and listing them by scope, from a UI extension or backend. The displayed UI extension examples used Dashboard credentials, API version `2026-10-28.endive` and the current user’s scope. The find example explicitly expanded `payload` (L61–93, L99–130, L136–166, L174–203).
- To add a secret to a full scope, the developer had to delete at least one existing secret. Listing the scope could help identify which to delete (L170–174).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-store-secrets-2026-11-07|stripe-apps/store-secrets · 2026-11-07]]

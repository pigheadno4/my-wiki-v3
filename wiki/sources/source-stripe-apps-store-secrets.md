---
title: "Stripe — Store secret credentials and tokens in your app"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/store-secrets"
raw_files:
  - "stripe-stripe-apps-store-secrets-2026-12-29.md"
  - "stripe-stripe-apps-store-secrets-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Store secret credentials and tokens in your app

The December 29, 2026 Stripe Apps guide documents up to 25 secrets per `account` or `user` scope. Developers can use the Secret Store API to persist authentication credentials and pass them between a UI extension and its backend.

- Add `secret_write` to set a secret by name and scope. Choose the app’s `account` scope for all Dashboard users of the installing account or a per-app `user` scope for one Dashboard user. The app backend can access both. At capacity, delete at least one secret from that scope before adding another. Listing the scope can help you choose.
- Stripe prohibits sensitive personal data, personal account numbers such as credit card numbers and other PCI-covered data. Optional `expires_at` takes Unix seconds, cannot be in the past or more than 100 years ahead and triggers automatic deletion after expiry.

> [!warning] Contradiction
> The guide restricts access to the app and the users who own the secrets (L9), yet says only other apps uploaded by the same developer can access an uploaded app’s secrets (L23). The earlier Secret Store family reference said other apps cannot view an app’s secrets. Access across uploaded apps remains unresolved. The guide separately rules out sharing between published apps and access by third-party app requests (L23).

November 7, 2026 documented 10 secrets per scope (L31–32, L172). December 29, 2026 documents 25 (L31–32, L172). Both require deleting at least one secret before adding another to a full scope. The four UI extension examples moved from `2026-10-28.endive` to `2026-12-16.endive` (both captures L76, L114, L151, L189). December omits November’s two example app links (November L207–218, December L205–211).

Evidence — [[raw/stripe-stripe-apps-store-secrets-2026-12-29|Store secret credentials and tokens in your app, December 29]] · Overview and Scopes L9–32, Expiration and Set a secret L45–61, Find a secret L99–123, Delete a secret L136–159, List secrets L170–196

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-apps-store-secrets-2026-12-29|December 29, 2026 · Store secret credentials and tokens in your app]]

- [[raw/stripe-stripe-apps-store-secrets-2026-11-07|stripe-apps/store-secrets · 2026-11-07]]

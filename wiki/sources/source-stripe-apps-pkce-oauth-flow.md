---
title: "Stripe — Add PKCE OAuth authorization flows to a Dashboard UI extension"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/pkce-oauth-flow"
raw_files:
  - "stripe-stripe-apps-pkce-oauth-flow-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described how a Stripe App’s Dashboard UI extension could obtain a third-party OAuth provider’s access token without building an OAuth backend. The app could make requests only on behalf of the current user and could store the token for later sessions.

## Key takeaways and detail locators

- The provider had to support PKCE. The guide called for an app registered with the provider and a Stripe App with a UI extension (L14–18).
- Register both app-specific redirect URLs with the provider. General sandboxes and the test mode sandbox used `/test/apps-oauth/<app-id>` with `environment.mode` set to `test`. Live mode used `/apps-oauth/<app-id>` on the same `dashboard.stripe.com` host (L24–40, L66–71).
- The authorization link used `response_type=code`, the provider’s client ID, the redirect URI, the state and challenge returned by `createOAuthState`, and `code_challenge_method=S256` (L42–51, L73–85).
- The Dashboard exposed `code`, `verifier` and any custom `state` through `oauthContext` only for a valid attempt. The provider had to redirect to the specified `redirect_uri` with a `state` query parameter identical to the value returned by `createOAuthState` (L93–95).
- The extension exchanged the code and verifier with the provider using `grant_type=authorization_code`, the client ID and redirect URI. The example sent these parameters in the POST URL’s query string and supplied no request body. It logged exchange failures and returned `null` (L97–105, L128–155).
- For later sessions, the guide instructed developers to grant `secret_write`. The examples used Stripe API version `2026-10-28.endive` to save serialized token data as `oauth_token` under the current user’s ID and retrieve it with `payload` expanded. The save example logged write failures. The lookup example logged retrieval or parsing failures and returned `null` (L164–174, L213–247, L276–305).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-pkce-oauth-flow-2026-11-07|stripe-apps/pkce-oauth-flow · 2026-11-07]]

---
title: "Stripe — Add PKCE OAuth authorization flows to a Dashboard UI extension"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/pkce-oauth-flow"
raw_files:
  - "stripe-stripe-apps-pkce-oauth-flow-2026-12-29.md"
  - "stripe-stripe-apps-pkce-oauth-flow-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Add authorization flows

A Stripe Dashboard UI extension can obtain a third-party OAuth access token through PKCE without an OAuth backend. The app can make requests only on behalf of the current user.

- Use a PKCE-capable provider, create an app with that provider and build a Stripe App UI extension. Register both redirect URLs on `dashboard.stripe.com` using the Stripe app’s `public_id`. General sandboxes and the test mode sandbox use `/test/apps-oauth/` with `environment.mode` set to `test`. Live mode uses `/apps-oauth/` (L14–40).
- Before changing the app ID, register both URLs for the requested ID. Keep old registrations while installed builds use them. Changing the ID updates neither provider registrations nor installed code. Use the same build’s ID and redirect URL throughout the flow. Don’t count on a new build completing a flow started on an old build after an ID change (L42–57, L114, L182).
- Use `createOAuthState` for the state and challenge with `S256`. The provider must redirect to the specified `redirect_uri` with an identical `state` before the extension can read `oauthContext.code`, `oauthContext.verifier` and any custom state. Exchange the code and verifier with the provider. For later sessions, grant `secret_write` and use Secret Store with the current user’s scope (L46–53, L98–110, L172–182, L228–234, L291–299).

November 7, 2026 required both redirect registrations and embedded the example app ID directly in the URLs (L24–40, L66–71, L123–126). December 29, 2026 identifies `public_id`, uses a build-specific `appID` and adds registration and in-progress flow precautions for ID changes (L24–57, L70–76, L114–134). The Secret Store examples moved from `2026-10-28.endive` (November 7, L215, L278) to `2026-12-16.endive` (December 29, L224, L287). Both captures retain the same current-user restriction and callback validation (November 7, L93–105 and December 29, L98–110).

Evidence — [[raw/stripe-stripe-apps-pkce-oauth-flow-2026-12-29|Add authorization flows, December 29]] · Create an authorization link, L24–57 and L70–76. Retrieve an access token from the OAuth provider, L98–114. Set and find an access token, L172–182, L222–237 and L285–304.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-apps-pkce-oauth-flow-2026-12-29|December 29, 2026 · Add authorization flows]]

- [[raw/stripe-stripe-apps-pkce-oauth-flow-2026-11-07|stripe-apps/pkce-oauth-flow · 2026-11-07]]

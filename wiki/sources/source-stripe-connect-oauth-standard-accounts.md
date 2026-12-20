---
title: "Stripe OAuth for legacy Standard Connect accounts"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/oauth-standard-accounts"
raw_files:
  - "stripe-connect-oauth-standard-accounts-2026-11-07.md"
tags: [stripe, connect, oauth, standard-accounts]
---

## November 2026 OAuth for legacy Standard Connect accounts

The November 7, 2026 guide describes the OAuth connection flow for legacy Standard Connect accounts. For new Connect platforms, the guide recommends Connect Onboarding for Standard accounts. It dates the `read_write` restriction on connecting Standard accounts controlled by another platform to June 2021 and says extensions are unaffected by that change. The Standard account can see platform-created data, and other platforms connected to that account can also access it.

### Authorize and verify the redirect

Enable OAuth in Connect settings, choose the matching live or test `client_id`, and configure the allowed redirect URLs. If `redirect_uri` is omitted, the first configured address is used. A sandbox client ID is used for a sandbox account. The guide instructs Standard integrations to send `response_type=code`, `client_id` and `scope=read_write`, while the same page calls `read_only` the default. The separately captured [OAuth reference scope row](../../raw/stripe-connect-oauth-reference-2026-11-07.md#L46-L52) limits explicitly specified `read_only` to extensions. These captures leave the effect of omitted scope for a Standard platform unresolved.

Send a unique `state` value and verify that the returned value matches. After approval the redirect includes the granted scope, supplied state and a short-lived, one-use code. After denial the example shows an `access_denied` error in the redirect instead of a code. The Standard guide does not quantify the code lifetime.

- [[source-stripe-connect-testing#November 2026 Connect sandbox testing]] — Connect sandbox OAuth, verification outcomes, top-ups and payout fixtures.

### Complete the connection and handle disconnection

Exchange the code at `POST https://connect.stripe.com/oauth/token` using `grant_type=authorization_code` and the appropriate secret key for the environment. The invalid-code fixture shows `invalid_grant`. Store `stripe_user_id` from the token response and use it in the `Stripe-Account` header for requests on the connected account’s behalf. The [Standard guide’s prose and response fixture](../../raw/stripe-connect-oauth-standard-accounts-2026-11-07.md#L98-L133) discuss obtaining `refresh_token` at the initial POST, although the fixture omits it. The separate [OAuth reference response table](../../raw/stripe-connect-oauth-reference-2026-11-07.md#L149-L157) marks that field deprecated. The sample does not establish when the field is returned.

Use `account.application.deauthorized` to clean up platform data when the user disconnects. For an account with Stripe Dashboard access, the Standard guide also documents a platform-initiated `POST https://connect.stripe.com/oauth/deauthorize` using `client_id` and `stripe_user_id`. The examples illustrate the documented flow and contain no observed connection or revocation result.

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide|Legacy Connect Accounts v1 guide]]
- [[source-stripe-api-authentication#Connected-account request context|Connected-account request authentication]]
- [[source-stripe-connect-oauth-reference#November 2026 Connect OAuth reference|Connect OAuth endpoint contracts]]
- [[source-stripe-building-extensions#Historical OAuth and account scope|Historical extension OAuth scope]]
- [[source-stripe-building-extensions#Disconnect and cleanup|Historical extension cleanup]]

## Raw Sources

- [[raw/stripe-connect-oauth-standard-accounts-2026-11-07|Using OAuth with Standard accounts (November 2026 capture)]]

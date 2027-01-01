---
title: "Stripe Connect OAuth reference"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/oauth-reference"
raw_files:
  - "stripe-connect-oauth-reference-2026-12-29.md"
  - "stripe-connect-oauth-reference-2026-11-07.md"
tags: [stripe, connect, oauth]
---

## December 29, 2026 · Connect OAuth reference

Connect OAuth platforms must explicitly request `scope=read_write` when authorizing an account. Omitting `scope` or requesting `read_only` produces an error despite the listed default. Only registered extensions can use `read_only`, and Stripe directs developers seeking read-only access to another account’s data to Stripe Apps.

- Since June 2021, a platform using `read_write` can’t connect an account controlled by another platform. Extensions are exempt from that change. Other platforms connected to a Standard account also have access to data your platform creates for it.
- For `POST /oauth/token` and `POST /oauth/deauthorize`, use a secret key or a restricted key with **Write** permission for **Connect OAuth**. Missing permission produces `invalid_client`. Match the key mode to the authorization code for exchange or the original connection for revocation. Reusing a code revokes the connection.

To rotate an exposed access token, use the saved original `refresh_token`, `grant_type=refresh_token` and a key matching the exposed token’s mode. Specify the exposed token’s scope if narrower than the refresh token’s. Stripe immediately revokes the previous token with that scope and mode. Without the saved refresh token, the guide directs you to revoke account access. Deauthorization is limited to Standard accounts. Dashboard removal permanently resets platform controls even after reconnection.

> [!warning] Contradiction
> The rotation instructions say to store and use both returned tokens for future requests, while the response table marks both deprecated and directs connected-account requests to the platform secret key with `Stripe-Account` (lines 160–174). General refresh guidance allows test or live key selection and mentions a different `livemode` where applicable, but `invalid_grant` includes a key and refresh-token mode mismatch (lines 139, 174, 188). The guide does not resolve when cross-mode refresh works.

On November 7, 2026, the authorization table listed `read_only` as the default and limited explicit use to extensions without explaining omission by platforms. On December 29, 2026, it explicitly requires platforms to request `read_write`, describes the error for omission or `read_only`, and directs read-only integrations to Stripe Apps (both captures, line 51). November documented secret keys for token and deauthorization requests (lines 124, 191). December also documents restricted keys with Connect OAuth Write permission and adds compromised-token rotation instructions (lines 124–135, 149–162, 205). The same-scope, same-mode refresh revocation and code-reuse warning remain unchanged (November lines 137–139, December lines 139–141). The code and account ID substitutions are example edits only (November lines 131, 199, December lines 131, 213).

Evidence — [[raw/stripe-connect-oauth-reference-2026-12-29|Connect OAuth reference, December 29]] · December 29, 2026, lines 11–15, 48–54 and 88–98 for authorization, 124–147 and 149–188 for exchange, rotation and token errors, 195–227 and 241–249 for revocation and Dashboard removal.

Related — [[stripe]] · [[stripe-connect-oauth]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect OAuth reference

The November 7, 2026 reference describes the Connect OAuth authorization, token exchange and removal endpoints. It dates the restriction on `read_write` platforms connecting accounts controlled by another platform to June 2021 and exempts extensions from that change. Data a platform creates for a Standard account is visible to the account and can be visible to its other connected platforms.

- [[raw/stripe-connect-oauth-changes-for-standard-platforms-2026-11-07]] — Exact dated Standard platform OAuth change reference.

- [[source-stripe-connect-oauth-standard-accounts#November 2026 OAuth for legacy Standard Connect accounts]] — The November Standard walkthrough describes setup and callback scope alongside the OAuth reference.

### Authorize the account

`GET https://connect.stripe.com/oauth/authorize` uses the application `client_id` and `response_type=code`. An explicit `redirect_uri` must exactly match a configured URI and use HTTPS in live mode. Omission selects the first configured URI. Stripe returns any supplied `state`; the guide describes it as useful for CSRF protection. On success the browser returns to the configured URI with a one-use authorization code that expires in five minutes, the scope, and supplied state. The error prose says the browser redirects only for `access_denied`; it otherwise describes a JSON error dictionary. Optional `stripe_user[...]` prefill applies to new accounts. Field-specific limits and ignored invalid values are listed in the capture.

The scope table calls `read_only` the default and says only extensions can explicitly specify it. The table does not resolve how omitted scope affects eligibility for a Standard platform.

### Exchange or refresh a token

`POST https://connect.stripe.com/oauth/token` takes `grant_type=authorization_code` with `code`, or `grant_type=refresh_token` with `refresh_token`. An authorization-code exchange requires the key mode that matched the code. The endpoint is non-idempotent. Consuming the same code more than once revokes the account connection. A refresh can request equal or narrower scope, defaults to the refresh token’s scope, and revokes existing access tokens with the same scope and mode. The optional token-request `scope` has no effect on an authorization-code exchange.

Two details in the same capture need separate readings. The [token request prose and cURL fixture](../../raw/stripe-connect-oauth-reference-2026-11-07.md#L124-L133) show a `client_secret` POST parameter and HTTP Basic authentication via `-u`, respectively. The [refresh prose and response](../../raw/stripe-connect-oauth-reference-2026-11-07.md#L135-L157) describe live or test key selection and a different `livemode` where applicable. The [error table](../../raw/stripe-connect-oauth-reference-2026-11-07.md#L170-L175) lists a key/refresh-token mode mismatch under `invalid_grant`. The capture leaves the relationship between these statements unresolved.

The response identifies the account by `stripe_user_id` and also reports `scope`, `livemode` and bearer `token_type`. The `access_token`, `stripe_publishable_key` and `refresh_token` fields are marked deprecated. For subsequent connected-account requests, the reference routes to the platform key and `Stripe-Account` account context.

### Deauthorize or remove an account

`POST https://connect.stripe.com/oauth/deauthorize` is documented for Standard accounts. The platform sends `client_id` and `stripe_user_id` with a secret key matching the connection mode. A successful response returns the same `stripe_user_id`. Revocation removes platform Dashboard and API access and preserves the account holder’s access. The `no_deauth_on_controlled_account` error routes to account rejection. The Dashboard’s **Remove account** action also permanently resets platform controls such as payout timing, even if the account later reconnects. These are documentation claims without observed OAuth or removal outcomes in the capture.

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-api-authentication#Connected-account request context|Connected-account request authentication]]
- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide|Legacy Connect Accounts v1 guide]]
- [[source-stripe-building-extensions#Historical OAuth and account scope|Historical extension OAuth and account scope]]
- [[source-stripe-building-extensions#Disconnect and cleanup|Historical extension disconnect and cleanup]]
- [[source-stripe-api-account-reject#Dashboard and reversal routes|Account rejection and Dashboard routes]]

## Raw Sources

- [[raw/stripe-connect-oauth-reference-2026-12-29|December 29, 2026 · Connect OAuth reference]]

- [[raw/stripe-connect-oauth-reference-2026-11-07|Connect OAuth reference (November 2026 capture)]]

---
title: "Stripe — OAuth 2.0 authentication for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/api-authentication/oauth"
raw_files:
  - "stripe-stripe-apps-api-authentication-oauth-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how public Stripe Apps used OAuth 2.0 to authenticate API requests on behalf of users. Users selected a Stripe account and accepted installation permissions, then the app’s backend exchanged the callback authorization code for access and refresh tokens.

## Key takeaways and detail locators

- The guide specified `stripe_api_access_type` of `oauth`, `distribution_type` of `public`, the required app permissions and an ordered list of `allowed_redirect_uris`. UI extensions were optional. (L16–52)
- External testers used the link for their installation environment from the External test tab. Marketplace review required an onboarding page with clear installation instructions using public OAuth links from Settings. Public links depended on publication, with an exception for Stripe’s review team to install and test the app. (L55–79)
- The first configured callback was the default. An optional `redirect_uri` query parameter had to match a configured URI exactly and use HTTPS in live mode. The guide recommended a unique, unpredictable `state` value for CSRF protection, saved for verification against the unchanged callback value. It instructed developers to include the link type in `state` and exclude sensitive parameters. (L63–68, L83–84, L105, L159–172)
- The backend had five minutes to exchange the single-use code at `POST /v1/oauth/token` with `code` and `grant_type=authorization_code` in the request body. Live and test links required the developer account’s corresponding live or test API key. Sandbox links required the app’s managed sandbox API key. (L86–105)
- Access tokens lasted one hour. Each refresh exchange issued a new refresh token with a one-year lifetime from issuance and expired the previous token. The guide required secure backend storage of the refresh token. (L121–148)
- For a refresh permission error, the guide advised checking that the account’s secret key authorized the request. The refresh token belonged in the request body with `grant_type=refresh_token`. A refresh token, access token or restricted key was unsuitable for authorizing that call. (L125–131, L148–150)

> [!warning] Contradiction
> The manifest instructions and example use `allowed_redirect_uris`, while the URL parameter table refers to `redirect_uris` (L24, L39–41, L165). The refresh introduction describes exchanging an access token for a refresh token, while the command and surrounding guidance use a refresh token to obtain a new access token and a replacement refresh token (L123–148).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-api-authentication-oauth-2026-11-07|stripe-apps/api-authentication/oauth · 2026-11-07]]

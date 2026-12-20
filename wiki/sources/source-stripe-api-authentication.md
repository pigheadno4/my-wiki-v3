---
title: "Stripe — API authentication"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/api/authentication"
raw_files:
  - "stripe-context-2026-11-07.md"
  - "stripe-connect-authentication-2026-11-07.md"
  - "stripe-api-connected-accounts-2026-11-07.md"
  - "stripe-api-authentication-2026-11-07.md"
tags: [stripe, api, authentication, api-keys, workload-identity-federation, security]
---

## Summary

Stripe's November 7, 2026 API Authentication reference describes API-key authentication over HTTPS. With HTTP Basic Auth, the API key is the username and the password is blank. The page also documents the Bearer authorization scheme, although the captured command contains a malformed rendered placeholder. Plain HTTP and unauthenticated requests fail. The page cautions against submitting personally identifiable information with its sample test key (raw lines 7–19, 27–29 and 61).

- [[source-stripe-ips]] — Dated Stripe domain and address reference for API DNS, additive Terminal allowlisting and webhook origin.

## API keys and workload identity

The reference distinguishes the sandbox-scoped, unrestricted test secret key (`sk_test_`), the live secret key with access to all Stripe API resources (`sk_live_`), and restricted API keys with chosen permissions, such as `rk_live_` in live mode. Restricted keys can be created in either mode. Stripe recommends least-privilege restricted keys and server-side storage in a secrets vault, with environment variables when a vault is unavailable. Keep secret and restricted keys out of source code and client applications (raw lines 19–23).

With Workload Identity Federation, a service exchanges a short-lived cloud-provider identity token for a Stripe access token that expires after one hour. This avoids storing a long-lived Stripe API key for that service (raw line 25).

- [[source-stripe-api-ephemeral-keys-create]] — Short-lived resource-scoped key creation.

- [[raw/stripe-changelog-2014-10-07-create-card-bank-account-omit-fingerprints-2026-11-07]] — 2014-10-07 historical Stripe API change. Creating a Card or Bank Account with a publishable key omits fingerprints in API responses.

## CLI and SDKs

The guide points to Stripe CLI login to authenticate and store a restricted or secret key securely on the local machine. Its server SDK examples show supplying an API key in client configuration and using per-request overrides, with language-specific details in the raw capture (raw lines 31–59).

- [[raw/stripe-cli-api-keys-2026-11-07]] — Exact website key and environment selection reference.

- [[source-stripe-get-started-api-request#November 2026 Stripe first API request and key scope]] — Getting started with a first Stripe API request, sandbox keys and resource separation.

## Connected-account request context

The [November 7, 2026 Connected Accounts API reference](https://docs.stripe.com/api/connected-accounts) documents how a Connect integration acts on behalf of a connected account. Include that account's ID, typically beginning with `acct_`, in the `Stripe-Account` request header. The account ID is set per request. The reference also says methods on the returned object reuse that same ID (raw lines 14–16).

The cURL illustration fetches one Charge with a test secret-key placeholder and the connected-account header (raw lines 7–12). See the [[source-stripe-api-accounts|Accounts v1 API overview]] for operations on Account resources, and Stripe's [Connect API calls guide](https://docs.stripe.com/connect/authentication) for the separate server and client integration routes.

- [[source-stripe-api-reserves#Dashboard and API scope]] — Reserves API and dashboard scope for connected-account risk workflows.

- [[raw/stripe-changelog-2019-02-19-accounts-no-longer-provide-keys-field-2026-11-07]] — February 2019 Account creation note. The heading and Impact describe removal of `keys`, while What’s new uses rename wording. The note directs platforms to use their own key with `Stripe-Account`.

- [[source-stripe-connect-oauth-reference#November 2026 Connect OAuth reference]] — Dated Connect OAuth authorization, token and deauthorization contract.

- [[source-stripe-connect-oauth-standard-accounts#November 2026 OAuth for legacy Standard Connect accounts]] — Dated legacy Standard account OAuth integration and scope.

### November 2026 Connect authentication

The separate November 7, 2026 Connect guide uses the platform secret key on the server and the connected account's `acct_` ID in the `Stripe-Account` header on each on-behalf-of request. The v1 examples cover PaymentIntent creation, Balance retrieval, Product list, Customer deletion, and Customer creation. Stripe recommends Accounts v2 when retrieving connected accounts. Its v2 example scopes the request by including the ID in the Retrieve URL, uses the platform key as a Bearer credential, and pins `Stripe-Version: 2026-10-28.preview` for that example. See [[source-stripe-api-v2-core-accounts-retrieve#Retrieve an Account and select response fields]] for the separate endpoint reference (guide raw lines 9–72).

For client-side use, supply a publishable key and the connected-account ID. The examples pass `stripeAccount` to Stripe.js and React `loadStripe`, set `STPAPIClient.shared.stripeAccount` on iOS, pass the ID to the Android `Stripe` constructor, and set `stripeAccountId` on React Native `StripeProvider` (lines 74–155).

Connect embedded components handle API calls internally. The Payments component is the example. The guide distinguishes its demo from production use with real accounts and describes no user authentication for the illustrated production context of accounts without a Stripe Dashboard, such as Custom accounts. Keep that statement scoped to the component example. The capture establishes no SDK version floor, account permission grant, or actual request result (lines 157–165).

### November 2026 Stripe-Context account hierarchy

The November 7, 2026 [[stripe|Stripe]] guide says the default request scope is the account that generated the API key. When targeting another related account, include `Stripe-Context` and express the target relative to the key's owner. The listed scopes include the platform's connected accounts, v2 accounts with at least the merchant or recipient configuration, and accounts in the organization. The guide describes `Stripe-Context` as superseding `Stripe-Account` by expanding scope and the types of related accounts it can access. The separate Connect guidance above documents `Stripe-Account` for on-behalf-of requests and Account v2 Retrieve scoping through the URL. The hierarchy guide gives scope formats. It specifies neither universal endpoint compatibility nor a removal date for `Stripe-Account`. [Capture, lines 9–22](../../raw/stripe-context-2026-11-07.md#L9-L22)

| API key owner → target in the guide's example | `Stripe-Context` format | Example |
| --- | --- | --- |
| Organization → platform | Platform ID | `acct_111` |
| Organization → platform's connected account | Platform ID / connected account ID | `acct_111/acct_111a` |
| Platform → its connected account | Connected account ID | `acct_111a` |
| Platform → its connected account's recipient | Connected account ID / recipient ID | `acct_111a/acct_111b` |

These hierarchy examples specify which IDs identify the target relative to the key owner. [Capture, lines 24–46](../../raw/stripe-context-2026-11-07.md#L24-L46)

## Related Pages

- [[stripe]]
- [[stripe-cli]]
- [[stripe-node-sdk]]
- [[stripe-php-sdk]]
- [API keys](https://docs.stripe.com/keys.md)
- [API-key best practices](https://docs.stripe.com/keys-best-practices.md)
- [Workload Identity Federation](https://docs.stripe.com/workload-identity-federation.md)

## Raw Sources

- [[raw/stripe-connect-authentication-2026-11-07|Make API calls for connected accounts, 2026-11-07]]
- [[raw/stripe-api-connected-accounts-2026-11-07|Connected Accounts request context, 2026-11-07]]
- [[raw/stripe-api-authentication-2026-11-07|Stripe API Authentication reference, captured 2026-11-07]]
- [[raw/stripe-context-2026-11-07|Stripe-Context header guide]]

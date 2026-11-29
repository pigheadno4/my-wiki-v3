---
title: "Stripe — API authentication"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/authentication"
raw_files:
  - "stripe-api-authentication-2026-11-07.md"
tags: [stripe, api, authentication, api-keys, workload-identity-federation, security]
---

## Summary

Stripe's November 7, 2026 API Authentication reference describes API-key authentication over HTTPS. With HTTP Basic Auth, the API key is the username and the password is blank. The page also documents the Bearer authorization scheme, although the captured command contains a malformed rendered placeholder. Plain HTTP and unauthenticated requests fail. The page cautions against submitting personally identifiable information with its sample test key (raw lines 7–19, 27–29 and 61).

## API keys and workload identity

The reference distinguishes the sandbox-scoped, unrestricted test secret key (`sk_test_`), the live secret key with access to all Stripe API resources (`sk_live_`), and restricted API keys with chosen permissions, such as `rk_live_` in live mode. Restricted keys can be created in either mode. Stripe recommends least-privilege restricted keys and server-side storage in a secrets vault, with environment variables when a vault is unavailable. Keep secret and restricted keys out of source code and client applications (raw lines 19–23).

With Workload Identity Federation, a service exchanges a short-lived cloud-provider identity token for a Stripe access token that expires after one hour. This avoids storing a long-lived Stripe API key for that service (raw line 25).

## CLI and SDKs

The guide points to Stripe CLI login to authenticate and store a restricted or secret key securely on the local machine. Its server SDK examples show supplying an API key in client configuration and using per-request overrides, with language-specific details in the raw capture (raw lines 31–59).

## Related Pages

- [[stripe]]
- [[stripe-cli]]
- [[stripe-node-sdk]]
- [[stripe-php-sdk]]
- [API keys](https://docs.stripe.com/keys.md)
- [API-key best practices](https://docs.stripe.com/keys-best-practices.md)
- [Workload Identity Federation](https://docs.stripe.com/workload-identity-federation.md)

## Raw Sources

- [[raw/stripe-api-authentication-2026-11-07|Stripe API Authentication reference, captured 2026-11-07]]

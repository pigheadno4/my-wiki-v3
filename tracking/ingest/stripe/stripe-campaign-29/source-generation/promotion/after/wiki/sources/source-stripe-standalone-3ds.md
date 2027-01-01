---
title: "Stripe Docs — Standalone 3DS"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/3d-secure/standalone-3d-secure"
raw_files:
  - "stripe-api-three-d-secure-authentication-create-2026-11-07.md"
  - "stripe-api-three-d-secure-authentication-object-2026-11-07.md"
  - "stripe-api-three-d-secure-authentication-submit-2026-11-07.md"
  - "stripe-api-three-d-secure-authentication-cancel-2026-11-07.md"
  - "stripe-payments-3d-secure-standalone-3d-secure-2026-11-07.md"
  - "stripe-standalone-3ds-2025.md"
tags: [stripe, 3d-secure, standalone-3ds, interchange-plus, authentication, cryptogram, psp, connect]
---

## Summary

Stripe's standalone 3DS API runs EMV 3D Secure authentication separately from payment authorization. A merchant can authenticate through Stripe and then submit the authentication output in a separate authorization request through Stripe's result-import route or another payment service provider. Authentication success and a cryptogram alone do not prove payment authorization, capture, settlement, issuer approval, or liability shift.

## Features in the 2026-11-07 Capture

- **Request control:** request frictionless, challenge, or data-share-only flows, or supply a 3DS reason such as liability shift, processing cost, or regulatory compliance for Stripe's flow selection. These are documented request modes, not a guarantee that every issuer or transaction takes a requested path.
- **Issuer output:** the authentication result, Electronic Commerce Indicator (ECI), Directory Server (DS) Transaction ID, and cryptogram are available for authorization logic and performance analysis.
- **Complex scenarios:** parameters address recurring payments, installments, and card-on-file setups. 3DS Requestor Initiated (3RI) authentication can reference a previous authentication to obtain a new cryptogram for a later authorization when the cardholder is absent, such as travel booking or split shipments.
- **Non-payment use:** authentication for account verification, card enrollment, or identity confirmation without an associated payment amount.
- **Connect:** a platform can run standalone 3DS on behalf of connected accounts.

## Authentication Sequence and Payment Boundary

The 2026-11-07 guide describes creating a 3DS Authentication object with amount, currency, card details, and device browser information; optionally collecting device fingerprint data through an iframe or Stripe.js if the issuer supports it; submitting through the network Directory Server and issuer Access Control Server; presenting an issuer challenge if required, with a completion webhook; and retrieving the outcome. On authentication success, the returned cryptogram, ECI, and DS Transaction ID are available. A separate payment authorization request can then carry the cryptogram, either through Stripe's 3DS result-import path or another PSP. The older 2026-05-08 capture also distinguishes authentication output from later payment authorization. Neither capture documents an executed authorization or payment outcome for any transaction.

- [[raw/stripe-api-three-d-secure-authentication-2026-11-07]] — Standalone 3DS Authentication endpoint and event map, including challenge-start, error and failed events.

- [[raw/stripe-api-three-d-secure-authentication-list-2026-11-07]] — List Standalone 3DS Authentications with the documented selectors and example.

- [[raw/stripe-api-three-d-secure-authentication-retrieve-2026-11-07]] — Retrieve a Standalone 3DS Authentication to inspect its status and outcome.

- [[raw/stripe-changelog-endive-2026-09-30-standalone-3ds-2026-11-07]] — 2026-09-30.endive reference. Dated Standalone 3DS release and separate payment boundary.

### November 2026 Cancel Standalone 3DS Authentication API

The [November 7 Cancel reference](https://docs.stripe.com/api/three-d-secure/authentication/cancel) documents `POST /v1/three_d_secure/authentications/{id}/cancel`. An Authentication can be canceled in `requires_submission` or `requires_challenge`. Supply the Authentication ID, with optional metadata. A successful call returns the 3DS Authentication. A non-cancelable state returns an error (Cancel raw lines 5–15 and 59–69).

The `2026-10-28.endive` fixture shows a non-live Authentication with both `status` and `outcome` set to `canceled`. The response concerns cancellation of the Authentication. Payment authorization, cancellation and refunds are separate operations (Cancel raw lines 45–57).

### November 2026 Create Standalone 3DS Authentication API

The [November 7 Create reference](https://docs.stripe.com/api/three-d-secure/authentication/create) documents `POST /v1/three_d_secure/authentications`. Supply `channel` and `message_category`. Payment authentication requires a nonnegative integer `amount` in the smallest currency unit and a supported lowercase `currency`. Non-payment authentication disallows `amount`. If you supply `acquirer_details`, also supply `directory_server` (Create raw lines 81–107).

Supply either `payment_method` or `payment_method_data`. Choose at most one of `reason` and `flow_preference`. Selecting `liability_shift` prioritizes that objective, while the network decides whether it applies. The reference says the regulatory compliance reason applies even if you leave it unselected (Create raw lines 124–165).

| `submit` | When Stripe submits the Authentication |
| --- | --- |
| `always` | Immediately, skipping fingerprinting |
| `if_fingerprinting_not_supported` | Immediately only if fingerprinting is unavailable |
| `never` (default) | Creates the object in `requires_submission` |

The `2026-10-28.endive` example omits `submit` and illustrates a non-live Authentication with a fingerprinting URL and `status=requires_submission`. Create returns a 3DS Authentication. The example provides no issuer decision or payment outcome (Create raw lines 11–79 and 170–186).

### November 2026 Standalone 3DS Authentication Object

The [November 7 object reference](https://docs.stripe.com/api/three-d-secure/authentication/object) describes an Authentication for a payment or non-payment use case. A `challenge_url` is present in `requires_challenge`; a `fingerprinting_url` is present when the payment method supports issuer fingerprinting. Its non-live browser example shows `requires_submission` and a fingerprinting URL (Object raw lines 9–45, 61–65, and 91–110).

`status` records the Authentication’s stage or result. The nullable `outcome` distinguishes what happened. `authenticated` means authentication was successful. With `attempt_acknowledged`, the network acknowledged the attempt and supplied data to proceed separately to authorization, although authentication was not performed. For `rejected`, the issuer asks that authorization not be attempted. The reference allows retry later for `internal_error`. Nullable `outcome_details` is omitted by default and uses `expand` to obtain additional data for third-party gateway authorization (Object raw lines 115–152 and 182–201).

> [!warning] Status and outcome
> The Object reference describes `status=succeeded` as successful authentication. The separately captured [November 7 Submit example](https://docs.stripe.com/api/three-d-secure/authentication/submit) pairs that status with `outcome=attempt_acknowledged`. Read both fields. The non-live pair neither demonstrates authentication nor establishes liability shift, issuer payment approval, authorization or settlement (Object raw lines 121–125 and 200–201; Submit raw lines 49–54).

### November 2026 Submit Standalone 3DS Authentication API

The [November 7 Submit reference](https://docs.stripe.com/api/three-d-secure/authentication/submit) documents `POST /v1/three_d_secure/authentications/{id}/submit` for an Authentication in `requires_submission`. The Authentication ID is required. The issuer’s `fingerprinting_result` and `metadata` are optional. The endpoint returns the Authentication object (Submit raw lines 5–15 and 58–73).

The `2026-10-28.endive` non-live example supplies `fingerprinting_result`. It pairs `status=succeeded` with `outcome=attempt_acknowledged` (Submit raw lines 11–15 and 47–54). The [[#November 2026 Standalone 3DS Authentication Object|November Object reference]] calls the `succeeded` status successful authentication but defines `attempt_acknowledged` as authentication not performed, with network data to proceed to a separate authorization. Interpret both fields. The sample shows no actual authentication, liability shift, payment authorization, issuer payment approval, or settlement (Object raw lines 121–125 and 200–201).

## Networks, Geography, and Protocol

The 2026-11-07 page lists Visa, Mastercard, American Express, Discover, and Cartes Bancaires. It describes availability in countries where Stripe supports card payments except Malaysia and Thailand, and Stripe protocol support through version 2.3.1. This geographic statement and protocol ceiling do not establish a particular account's entitlement, network/issuer path, transaction eligibility, or support for every mode on every protocol version.

## Pricing Qualification

The 2026-05-08 capture said standalone 3DS was available to businesses on Interchange Plus pricing. It did **not** state that Interchange Plus was the exclusive tier. The 2026-11-07 capture omits pricing eligibility altogether. Current pricing-tier and account-specific eligibility cannot be resolved from these two captures; the omission is not evidence that the earlier condition was removed.

## Related Pages

- [[stripe-3d-secure]] — 3D Secure concept, including a distinct result-import topic
- [[stripe]] — Stripe company page
- [Import 3D Secure results with Stripe](https://docs.stripe.com/payments/payment-intents/three-d-secure-import) — linked authorization path; its separate availability rules were not assessed in this update

## Raw Sources

- [[raw/stripe-api-three-d-secure-authentication-create-2026-11-07|Create Standalone 3DS Authentication API, captured 2026-11-07]]
- [[raw/stripe-api-three-d-secure-authentication-object-2026-11-07|Standalone 3DS Authentication object, captured 2026-11-07]]
- [[raw/stripe-api-three-d-secure-authentication-submit-2026-11-07|Submit Standalone 3DS Authentication API, captured 2026-11-07]]
- [[raw/stripe-api-three-d-secure-authentication-cancel-2026-11-07|Cancel Standalone 3DS Authentication API, captured 2026-11-07]]
- [[raw/stripe-payments-3d-secure-standalone-3d-secure-2026-11-07|2026-11-07 standalone 3DS guide]] — feature modes, workflow, output, networks, geography, and protocol version
- [[raw/stripe-standalone-3ds-2025|2026-05-08 standalone 3DS overview]] — dated Interchange Plus availability and authentication/authorization distinction

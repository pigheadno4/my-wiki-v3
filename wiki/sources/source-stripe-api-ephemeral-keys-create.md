---
title: "Stripe — Create an ephemeral key"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/ephemeral_keys/create"
raw_files:
  - "stripe-api-ephemeral-keys-create-2026-11-07.md"
tags: [stripe, api-v1, ephemeral-keys, authentication, issuing, identity]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference documents `POST /v1/ephemeral_keys`. It creates a short-lived API key for a specific resource and returns the key object (raw lines 5–15 and 51–53).

## Resource scope

The reference lists three resource selectors. `customer` identifies a Customer to modify. `issuing_card` identifies an Issuing Card to access. `verification_session` identifies an Identity VerificationSession to access, including the credential context surfaced by the [[stripe-android-sdk#Specialized Modules|Android Identity module]]. The separate `nonce` parameter is a single-use token created by Stripe.js for creating Issuing Card ephemeral keys without exchanging sensitive information (raw lines 37–49).

The parameters are each labeled optional. The capture does not specify allowed combinations or errors for missing or invalid selectors. It gives no universal key lifetime.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded issuing card]] — Embedded issuing card details, Account Session scope and scoped ephemeral keys.

- [[source-stripe-issuing-elements]] — November 2026 Stripe guide — Using Issuing Elements.

## Request and response example

The dated Customer example posts with a secret-key placeholder and example header `Stripe-Version: 2026-10-28.endive`. Its non-live key object associates the key with that Customer and contains `created`, `expires` and `secret` fields (raw lines 11–35). The example timestamps and header describe that fixture.

## Related

- [[source-stripe-api-authentication]] — REST authentication and client/server key context.
- [[stripe-ios-sdk#Payment UI choices]] — Customer Session configuration and historical Customer ephemeral-key migration for CustomerSheet.

## Raw Sources

- [[raw/stripe-api-ephemeral-keys-create-2026-11-07|Create an ephemeral key, captured 2026-11-07]]

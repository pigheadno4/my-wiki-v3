---
title: "Stripe — Immediately invalidate an ephemeral key"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/ephemeral_keys/delete"
raw_files:
  - "stripe-api-ephemeral-keys-delete-2026-11-07.md"
tags: [stripe, api-v1, ephemeral-keys, authentication]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference documents `DELETE /v1/ephemeral_keys/{id}` to immediately invalidate the resource-scoped key. The path takes the required ephemeral key ID. The key is the object being invalidated, with any associated resource identified separately (raw lines 5–15 and 35–42).

## Request and result

The operation returns a key object. The example uses a secret-key placeholder and `Stripe-Version: 2026-10-28.endive`. The non-live response retains the key identifier and its Customer association, including `created` and `expires` (raw lines 11–33). That illustrated expiry timestamp does not postpone the documented invalidation. The capture gives no error or repeat-call contract.

## Related

- [[source-stripe-api-ephemeral-keys-create]] — create a short-lived key for a Customer, Issuing Card or Identity VerificationSession.
- [[source-stripe-api-authentication]] — REST API key authentication.
- [[stripe-android-sdk#Specialized Modules|Android Identity module]] — client integration context for a server-created ephemeral-key secret.

## Raw Sources

- [[raw/stripe-api-ephemeral-keys-delete-2026-11-07|Immediately invalidate an ephemeral key, captured 2026-11-07]]

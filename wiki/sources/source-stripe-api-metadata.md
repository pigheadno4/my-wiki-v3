---
title: "Stripe — API metadata"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/metadata"
raw_files:
  - "stripe-api-metadata-2026-11-07.md"
tags: [stripe, metadata, api, payments]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes `metadata` as string key–value pairs attached to updateable objects such as Account, Charge, Customer, PaymentIntent, Refund, Subscription and Transfer. Examples include storing internal order IDs and recording refund context (raw lines 5–11 and 67–71).

## Limits and visibility

Use up to 50 keys. A key name can have up to 40 characters and a value up to 500. Neither square bracket is allowed in a key name. Both keys and values are stored as strings (raw lines 7–9).

The generic reference says Stripe does not use metadata to authorize or decline a charge and users see it only if you show it. Custom Radar rules that explicitly reference metadata are documented separately at [[source-stripe-radar-rules-reference]] and [[stripe-radar#Rules (Custom + Built-in)]]. The separate `description` field is a single string and may appear to customers, for example on emailed receipts. Keep sensitive information out of both fields (raw lines 11–15).

## Example and object-specific routes

The example sends `metadata[order_id]=6735` to Customer Create and shows the string value `"6735"` in a non-live response. It does not specify an API version or document general propagation or update semantics (raw lines 19–65).

- [[source-stripe-payment-intents#Descriptor and metadata boundaries]] — PaymentIntent and Charge copying.
- [[source-stripe-subscriptions-invoices#Metadata propagation]] — subscription invoice snapshots and line-specific rules.
- [Metadata guide](https://docs.stripe.com/metadata.md) — related guide from the captured reference.

## Raw Sources

- [[raw/stripe-api-metadata-2026-11-07|Stripe API metadata, captured 2026-11-07]]

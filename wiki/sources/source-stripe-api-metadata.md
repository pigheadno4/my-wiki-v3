---
title: "Stripe — API metadata"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/metadata"
raw_files:
  - "stripe-metadata-2026-11-07.md"
  - "stripe-api-metadata-2026-11-07.md"
tags: [stripe, metadata, api, payments]
date_updated: 2026-12-20
---

## November 2026 · metadata

The November 7, 2026 metadata guide supplements the separate API reference with rules for reading, updating, deleting and copying metadata on supported Stripe objects. It distinguishes creation-time snapshots from current subscription metadata and explains how nested parameters and webhook events carry metadata between objects and integrations.

- **Storage and visibility** (`### Data`). Each object supports up to 50 metadata pairs. Keys have a 40-character limit and exclude square brackets. Values have a 500-character limit. Store larger records externally and save their IDs in metadata. Never store sensitive information in metadata. Customers see metadata only if you display it.
- **Radar qualification** (`### Data` and `## Prevent fraud with metadata and Radar`). The guide qualifies the generic statement that Stripe does not use metadata to authorize or decline charges. Integrations can explicitly use metadata in custom Radar fraud rules.
- **Request access** (`### Requests`). Stripe returns metadata only for requests using a secret key. Responses to publishable-key requests, including client-side Stripe.js and Mobile SDK requests, omit metadata.
- **Create and update** (`## Add and update metadata`, `### Add key-value pairs to existing metadata`, `### Update metadata values` and `### Update metadata keys`). Supply pairs at creation or merge additions into existing metadata without disturbing other keys. Supply a new value under an existing key to replace its value. Rename a key by deleting it and assigning its value to a new key. A single request can combine additions, updates and deletions.
- **Deletion scope** (`### Delete a single key` and `### Delete all keys`). An empty string assigned to a named key removes that key. An empty string assigned to the entire `metadata` attribute deletes every key.
- **Related objects** (`## Copy metadata to another object`). Metadata generally stays on the object where it was set. To read a related object's metadata, locate and inspect that object. Explicit copying generally requires a custom flow.
- **One-time snapshots** (`### Exceptions`). When a PaymentIntent creates a Charge or a Payment Link creates a Checkout Session, the new object receives the originating object's metadata. When a Subscription creates an Invoice, the snapshot goes into `parent.subscription_details.metadata`. Later changes to the originating object's metadata do not update these snapshots.
- **Current subscription values** (`### Exceptions`). An Invoice Line Item whose `type` is `subscription` presents the Subscription's current metadata. This differs from the Invoice's creation-time snapshot.
- **Checkout Sessions and Payment Links** (`## Set metadata indirectly`). At creation, use `payment_intent_data.metadata` for the underlying PaymentIntent or `subscription_data.metadata` for the underlying Subscription. For a Payment Link, these inputs apply to each corresponding object it creates.
- **Other nested inputs** (`## Set metadata indirectly`). A Price's `product_data.metadata` sets metadata on the associated Product. A Subscription Schedule's `phases.metadata` applies to the underlying Subscription when the phase begins. A Quote's `subscription_data.metadata` applies to the Subscription when the Quote is accepted.
- **Webhook delivery** (`## Events and webhook endpoints`). Stripe includes the corresponding object and its metadata in an Event sent to a webhook endpoint. To receive Checkout Session metadata when the customer completes checkout, set it on the Session and configure the endpoint to listen for `checkout.session.completed`.
- **Search** (`## Search metadata`). On supported objects, metadata searches can match a field's value or check whether a key is present.

See [[stripe-metadata]].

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
- [[raw/stripe-metadata-2026-11-07|metadata · 2026-11-07]]

- [[raw/stripe-api-metadata-2026-11-07|Stripe API metadata, captured 2026-11-07]]

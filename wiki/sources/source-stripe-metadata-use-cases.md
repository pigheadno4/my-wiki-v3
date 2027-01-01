---
title: "Stripe — Metadata use cases"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/metadata/use-cases"
raw_files:
  - "stripe-metadata-use-cases-2026-12-29.md"
  - "stripe-metadata-use-cases-2026-11-07.md"
tags: [stripe, metadata]
---

## December 29, 2026 · Metadata use cases

Choose where to set Stripe metadata based on the object your webhook receives. For invoices created by a subscription, the December guide shows the copied metadata at `parent.subscription_details.metadata` in the `2026-12-16.endive` example.

- In subscription-mode Checkout, top-level `metadata` stays on the Session. After checkout completes, Stripe sets `subscription_data.metadata` on the new Subscription as its top-level `metadata`.
- Keep sensitive data out of metadata. Each string allows up to 500 characters, including serialized JSON. Store excess data externally and save a lookup key.

On November 7, 2026, the `invoice.finalized` example used `subscription_details.metadata` with API version `2024-06-20` (lines 282–305). On December 29, 2026, it used `parent.subscription_details.metadata` with `2026-12-16.endive` (lines 282–309). Both captures retain the same Checkout Session and Subscription placement rules and `2024-06-20` examples (lines 217–280). Other edits replace sample IDs, rename an example identifier and update the Payment Links reference.

Evidence — [[raw/stripe-metadata-use-cases-2026-12-29|Metadata use cases, December 29]] · Set metadata indirectly, lines 217–309, especially 282–308

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide explains how metadata placement determines which Stripe objects and webhook events carry your data. It covers record matching, PaymentIntent fulfillment, affiliate attribution, subscription and invoice metadata, storage limits, custom Radar rules and Search API indexing.

## Key takeaways and detail locators

- **Sensitive data** (`Metadata use cases`). Keep personally identifiable information, bank account details and customer card details out of `metadata`.
- **Record matching** (`Order or cart ID`, `Customer or CMS ID`). Store a cart ID on a Checkout Session or a CMS record ID on a Customer. Events containing the corresponding object expose the stored ID, including `checkout.session.completed` and `customer.updated`, respectively.
- **PaymentIntent fulfillment** (`Price or Product ID on a payment intent`, `Fulfillment status and tracking`). A directly created PaymentIntent lacks a dedicated field associating it with a Price or Product. Store those IDs in metadata and retrieve them from events containing the PaymentIntent, such as `payment_intent.succeeded`, for fulfillment or inventory processing. Your integration can update `fulfillment_status` in metadata and retrieve it alongside the payment status.
- **Affiliate attribution** (`Track affiliate links`). When a customer completes a purchase through a Payment Link, the Checkout Session inherits the link’s metadata. Read the affiliate identifier from the Session in `checkout.session.completed` to attribute the sale.
- **Subscription-mode Checkout** (`Set metadata indirectly`). Top-level `metadata` belongs to the Checkout Session and appears in `checkout.session.completed`. After checkout completes, Stripe sets `subscription_data.metadata` on the new Subscription as top-level `metadata`, shown in `customer.subscription.created`. Invoices created by that subscription receive the values in `subscription_details.metadata`, illustrated by `invoice.finalized`. The example event payloads specify API version `2024-06-20`.
- **Storage limits** (`Store structured data`, `Store metadata externally`). Each metadata string can contain up to 500 characters, including serialized JSON. Store excess data in your own database and put its ID or lookup key in metadata.
- **Custom Radar rules** (`Perform initial review of customer transactions`, `Split testing rules`). The review example flags payments when Customer metadata has `verified_customer` set to `false`. Updating it to `true` exempts subsequent payments from that rule. The split-test example blocks prepaid cards only for payments labeled `treatment`. Both actions depend on explicitly configured rules.
- **Search visibility** (`The Search API`). Metadata can filter searches for supported objects. Objects appear in results only after indexing completes.

## Related

- [[stripe]]
- [[stripe-metadata]]

## Raw Sources

- [[raw/stripe-metadata-use-cases-2026-12-29|December 29, 2026 · Metadata use cases]]

- [[raw/stripe-metadata-use-cases-2026-11-07|metadata/use-cases · 2026-11-07]]

---
title: "Stripe — Sources and customers (deprecated)"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/customers"
raw_files:
  - "stripe-sources-customers-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented how legacy Sources API integrations attached reusable sources to Customer objects, selected sources for charges, and associated single-use payments with customers. Stripe had deprecated the API and planned to remove support. Existing integrations had to migrate to Payment Intents and Payment Methods, and new integrations could not use Sources (L9–18).

## Key takeaways and detail locators

- The `usage` parameter distinguished reusable and single-use sources. A reusable source had to be attached to a Customer before charging to preserve reuse. Charging it unattached changed its status from `chargeable` to `consumed`, preventing further payments (L20–26).
- Creating a Customer with its first and only source made that source the default. Updating an existing Customer with a replacement `source` detached the previous default and made the replacement the new default. The attach method added a source without replacing an existing default. Updating `default_source` selected a different attached source as the default (L28–59).
- To charge a specific attached source, the guide required both `customer` and `source`. It also documented that a charge specifying only `customer` used the customer’s default source (L61–74).
- Detaching a source changed its status to `consumed` and prevented further use (L76–78).
- Each single-use payment required a fresh source. Stripe discouraged permanent attachment. Including `customer` in the charge request associated the payment with that Customer even when the source was unattached. The resulting Charge referenced both objects (L80–95).

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-customers-2026-11-07|sources/customers · 2026-11-07]]

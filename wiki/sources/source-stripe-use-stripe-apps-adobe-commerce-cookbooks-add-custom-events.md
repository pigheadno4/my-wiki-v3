---
title: "Stripe — Add custom webhook events in Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/add-custom-events"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-add-custom-events-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 Adobe Commerce cookbook showed developers how to extend the Stripe Payments module’s list of enabled webhook events through a separate Magento customization module (L5–L13, L41–L49).

## Key takeaways and detail locators

- Create and register a Magento module, replacing `Vendor` with the chosen vendor name. Declare its dependency on `StripeIntegration_Payments` in `etc/module.xml` (L11–L52).
- Configure a plugin for `StripeIntegration\Payments\Model\Webhooks\EnabledEvents` in `etc/di.xml`. Implement `afterGetEvents` to append event names to the existing array and return it (L54–L101).
- `custom.event.example` and `another.custom.event` were illustrative names. The guide directed developers to the Types of events reference for supported event types (L103–L105).
- Enable the customization module, run `setup:upgrade`, then clean and flush the Magento cache (L107–L116).
- Run `bin/magento stripe:webhooks:configure` and inspect the new endpoint in the Stripe Dashboard. Hover over the event count to confirm that the added event appears in the list. This check covered endpoint configuration and did not establish successful event delivery (L118–L126).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-add-custom-events-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/add-custom-events · 2026-11-07]]

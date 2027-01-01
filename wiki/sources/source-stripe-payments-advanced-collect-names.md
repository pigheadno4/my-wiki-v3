---
title: "Stripe — Collect customer names with Checkout Elements"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/advanced/collect-names"
raw_files:
  - "stripe-payments-advanced-collect-names-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 web guide shows how to collect business and individual names as top-level fields separate from billing and shipping names. It covers server-side Checkout Session configuration with `ui_mode=elements`, JavaScript and React entry forms, and retrieval during and after checkout.

## Key takeaways and detail locators

- **Server configuration** — Under “Enable name collection [Server-side]”, configure `name_collection` when creating the Checkout Session. Enable `business`, `individual`, or both and set each independently to required or optional.

> [!warning] Contradiction · Required business names and express checkout
> The earlier Checkout overview describes express checkout buttons as disabled. The November 7, 2026 Elements guide documents two possible outcomes when a business name is required. Express checkout and one-click buttons can move to the bottom of the payment form or be disabled. The guide does not specify which outcome applies in a given case (“Enable name collection [Server-side]”, L28).

- **Business name entry** — Under “Use the Tax ID Element”, a mounted Tax ID Element automatically shows the business name field when `name_collection.business.enabled` is `true`. For customers in countries without a supported tax ID type, it shows only the business name field.
- **Custom business form** — Under “Use a custom form” and “Use the Tax ID Element” (L89), call `updateBusinessName()` to submit a custom field. If the Tax ID Element is mounted, set `fields.businessName` to `never` before calling the method. Calling `updateBusinessName()` while the Element also displays the field causes `confirm()` to throw an error.
- **Individual name entry** — Under “Collect an individual name [Client-side]”, build a custom form and call `updateIndividualName()`. There is no prebuilt Element for this field.
- **During checkout** — Under “Read collected names from the session [Client-side]”, read `businessName` and `individualName` from `session.nameCollection` at any time during the Session.
- **After checkout** — Under “On the Checkout Session”, both `collected_information` and `customer_details` expose the collected `business_name` and `individual_name` values. After each successful Checkout Session, Stripe sends `checkout.session.completed` with the Session object and collected values.
- **Accounts v2** — Under “Accounts v2”, retrieve the resulting Account or listen for `v2.core.account.created`. Checkout stores the names in `identity.business_details.registered_name` or `display_name`.
- **Customers v1** — Under “Customers v1”, retrieve the resulting Customer or listen for `customer.created` to access `business_name` or `individual_name`. Checkout sets `Customer.name` to the business name first, falling back to the individual name.

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-advanced-collect-names-2026-11-07|payments/advanced/collect-names · 2026-11-07]]

---
title: "Stripe — Enable tax by default for Checkout Sessions"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/checkout/automatic-tax-default"
raw_files:
  - "stripe-tax-checkout-automatic-tax-default-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described a private-preview account default that let Checkout infer automatic tax for new Sessions in `payment` or `subscription` mode when the request omitted `automatic_tax`. A failed compatibility check left automatic tax disabled without preventing Session creation.

## Key takeaways and detail locators

- The default excluded `setup` mode and Payment Links. Direct Invoice and Subscription API requests used separate defaults. On Connect, only the connected account’s own configuration affected its Checkout Sessions. An explicit `automatic_tax[enabled]` value always took precedence. Until preview access was granted, the guide instructed integrations to pass that value explicitly on each Session. (L13–16, L32)
- With `checkout_sessions[automatic_tax_default_value]` set to `enabled_when_possible` and `automatic_tax` omitted, Checkout applied the same compatibility checks as an explicit `automatic_tax[enabled]=true` request. Stripe Tax had to be activated with an origin address and tax registrations configured, the customer’s tax location had to be resolvable from the request, and the request had to avoid incompatible parameters. (L20–26)
- In `subscription` mode, the resulting subscription inherited the Session’s inferred tax configuration. The `checkout_sessions` default governed the Session independently of the `subscriptions` default. The guide linked separately to subscription update rules. (L28)
- The private-preview `automatic_tax.enablement_details` field required explicit expansion when retrieving the Session and was intended only for debugging. The guide advised against using it for business logic. Its `source` distinguished an explicit request, Managed Payments enabling tax independently, and the account’s Tax integration configuration. (L38–54)
- `integration_configuration_disabled_reason.conflicting_field` identified the incompatible request or resource field only when Checkout attempted inference and a check failed. A `disabled` account default skipped inference and left both the reason and conflicting field `null`. (L56–58)
- The preview’s conflict list was subject to change and incomplete. The guide covered customer addresses, mode and UI restrictions, manual or dynamic line-item tax rates, and shipping fields. It also described resolving tax behavior issues through the Stripe Tax default or individual price, shipping rate and automatic surcharge settings. (L60–82)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-checkout-automatic-tax-default-2026-11-07|tax/checkout/automatic-tax-default · 2026-11-07]]

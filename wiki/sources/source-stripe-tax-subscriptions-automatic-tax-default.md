---
title: "Stripe — Enable tax by default for subscriptions"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/subscriptions/automatic-tax-default"
raw_files:
  - "stripe-tax-subscriptions-automatic-tax-default-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described a private preview that let each account enable automatic tax by default for compatible new subscriptions created through the Subscriptions API when the request omitted `automatic_tax`. Until access was granted, the guide instructed integrations to pass `automatic_tax[enabled]` explicitly at creation.

## Key takeaways and detail locators

- Changing the default left existing subscriptions unchanged. The guide directed readers to migration tools for those subscriptions. The default did not affect subscriptions created in the Dashboard or through quotes, Payment Links or Billing Cadences. Platform defaults did not propagate to connected accounts. An explicit `automatic_tax[enabled]` value always took precedence (L13–17, L35).
- With `subscriptions[automatic_tax_default_value]` set to `enabled_when_possible` and `automatic_tax` omitted, Stripe checked for usable Tax settings including an origin address, a resolvable customer tax location and compatible subscription parameters. A failed check resulted in subscription creation with automatic tax disabled rather than a compatibility error (L16, L21–27).
- If a later subscription or subscription item update introduced a conflict, Stripe applied the update and disabled inferred tax. Restoring tax required resolving the conflict and explicitly passing `automatic_tax[enabled]=true` (L27).
- Subscription invoices inherited the subscription’s tax configuration, including inference status. The separate `invoices` default did not control them. Automatic tax requirements still applied to invoice finalization and credit notes. Checkout-created subscriptions used the Checkout default, while subscription schedules used the `subscriptions` default with per-phase behavior (L29–31).
- The separate `automatic_tax.enablement_details` private preview required explicit expansion on subscription retrieval and was intended only for debugging. Its `source` distinguished explicit requests, independent Managed Payments enablement and the account’s Tax integration configuration. Subscription diagnostics described the current configuration. The guide directed readers to inspect the invoice’s own `automatic_tax` for a particular invoice (L41–57, L74).
- When account configuration determined a disabled result after a failed compatibility check, `integration_configuration_disabled_reason.conflicting_field` identified the conflicting field. A `disabled` account default skipped inference and left both the reason and conflicting field null (L59–61).
- The preview’s changing, non-exhaustive conflict table covered manual rates, caller-supplied filing currency, discountable negative items, unresolved customer addresses and missing product and account-default tax codes (L63–72). The tax behavior table documented fixes through the account default or individual `price` and `price_data` settings (L76–83).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-subscriptions-automatic-tax-default-2026-11-07|tax/subscriptions/automatic-tax-default · 2026-11-07]]

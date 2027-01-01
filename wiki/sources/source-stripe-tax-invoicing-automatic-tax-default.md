---
title: "Stripe — Enable tax by default for invoices"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/invoicing/automatic-tax-default"
raw_files:
  - "stripe-tax-invoicing-automatic-tax-default-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described a private preview for applying automatic tax by default to new standalone invoices created through the Invoices API. When a request omitted `automatic_tax`, Stripe could infer enablement from the caller’s configuration and compatibility checks. The default did not guarantee tax calculation.

## Key takeaways and detail locators

- The default excluded invoices created in the Dashboard or through Checkout, subscriptions, or quotes. Revisions inherited the original invoice’s tax configuration. Until Stripe granted preview access, the guide directed integrations to pass `automatic_tax[enabled]` explicitly at creation. An explicit value always took precedence. (L13–16, L30–32)
- For Connect, a platform key with the `Stripe-Account` header selected the platform’s default. The connected account’s default applied when it called the API directly. (L14)
- With `automatic_tax` omitted and `invoices[automatic_tax_default_value]` set to `enabled_when_possible`, Stripe required usable Tax settings including an origin address, a resolvable customer tax location and compatible invoice parameters. Failed checks, including conflicts in pending items, resulted in invoice creation with automatic tax disabled without a compatibility error. (L15, L20–26)
- If an invoice, invoice item or line item update introduced a conflict on a draft with inferred tax, Stripe applied the update and disabled automatic tax. After resolving the conflict, the integration had to pass `automatic_tax[enabled]=true` to restore it. Finalization and credit note requirements still applied, and the default left finalized invoices unchanged. (L26–28)
- The separate private-preview field `automatic_tax.enablement_details` required explicit expansion on invoice retrieval and was intended only for debugging. Its `source` distinguished explicit requests, independent Managed Payments enablement and the Tax integration configuration default. (L38–54)
- Only failed inference checks populated `integration_configuration_disabled_reason`, whose `conflicting_field` identified the incompatible field. A `disabled` account default skipped inference and left both values null. Finalization failures used `automatic_tax.disabled_reason`, for example `finalization_requires_location_inputs`. (L56–58, L73)
- The preview’s conflict list could change and was not exhaustive. The tables covered manual taxes, filing currency, customer address, discountable negative items, missing product tax codes and tax behavior. The guide described account defaults and individual shipping or item fixes for tax behavior, with `lines[]` prefixes possible on bulk updates. (L60–71, L75–88)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-invoicing-automatic-tax-default-2026-11-07|tax/invoicing/automatic-tax-default · 2026-11-07]]

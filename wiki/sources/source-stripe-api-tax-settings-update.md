---
title: "Stripe — Update Tax Settings"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/settings/update"
raw_files:
  - "stripe-api-tax-settings-update-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-settings]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tax/settings`. It updates configuration used in [[stripe-tax|Stripe Tax]] calculations and returns a Tax Settings object. All parameters are editable once set, and the reference says they cannot be removed. Check for `status=active` on the response (raw lines 5–7, 11–18 and 47–57).

The optional `defaults` supply calculation defaults and optional `head_office` identifies the business location. The [defaults](https://docs.stripe.com/api/tax/settings/update.md?query=defaults) and [head office](https://docs.stripe.com/api/tax/settings/update.md?query=head_office) query links locate their nested schemas (raw lines 47–53). See the separate [[source-stripe-api-tax-settings-object|Tax Settings object]] for calculation readiness and diagnostic fields.

The `2026-10-28.endive` secret-key fixture sets `tax_behavior=inclusive`, `tax_code=txcd_10000000` and `head_office.address.country=DE`. The illustrative response is test mode and `active`, with the other displayed address fields null. This fixture supplies no address rule for other countries or collection outcome (raw lines 11–45).

## Related Pages

- [[source-stripe-api-tax-settings]] — Settings API family and update event.
- [[source-stripe-checkout-collect-taxes#Setup]] — Checkout tax defaults and configuration.
- [[source-stripe-api-tax-registrations]] — Separate regional registration records.

## Raw Sources

- [[raw/stripe-api-tax-settings-update-2026-11-07|Update Tax Settings API, captured 2026-11-07]]

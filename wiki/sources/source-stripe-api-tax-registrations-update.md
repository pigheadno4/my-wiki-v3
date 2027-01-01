---
title: "Stripe — Update a Tax Registration"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/registrations/update"
raw_files:
  - "stripe-api-tax-registrations-update-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-registrations]
---

## Overview

> [!warning] Contradiction
> The registration guide referred to deleting and re-adding an active registration (L69), while the Tax Registrations Update API entry described deletion as prohibited. The guide documented expiration and a new registration for temporary stops (L54–67). See [[source-stripe-tax-registering]] for the November 7, 2026 evidence.

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tax/registrations/{id}` for a [[stripe-tax|Tax Registration]]. It requires the registration ID and returns a Tax Registration. The reference says a registration cannot be deleted after creation. Set `expires_at` to end it (raw lines 5–18 and 41–54).

Optional `active_from` and `expires_at` each accept `now` or a Unix timestamp in seconds. `expires_at` is when the registration stops being active. The reference says a registration with no expiry stays active indefinitely, and leaves how to clear an existing expiry unspecified (raw lines 46–50).

The `2026-10-28.endive` secret-key fixture sends `expires_at=now`. The illustrative test response shows a numeric expiry and still reports `status=active`. The example does not establish transition timing or legal deregistration (raw lines 13–39).

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax registrations]] — Embedded tax registration listing, creation scope and Account Session permissions.

## Related Pages

- [[source-stripe-api-tax-registrations]] — Registration family and external registration scope.
- [[source-stripe-api-tax-registrations-object]] — Activation, expiry and derived status.
- [[source-stripe-api-tax-registrations-create]] — Separate Create API.

## Raw Sources

- [[raw/stripe-api-tax-registrations-update-2026-11-07|Update a Tax Registration API, captured 2026-11-07]]

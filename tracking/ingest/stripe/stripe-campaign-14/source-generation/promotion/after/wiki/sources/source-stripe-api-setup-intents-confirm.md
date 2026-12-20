---
title: "Stripe — Confirm a SetupIntent"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/setup_intents/confirm"
raw_files:
  - "stripe-api-setup-intents-confirm-2026-11-07.md"
tags: [stripe, api-v1, setup-intents, payment-methods, confirmation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/setup_intents/{id}/confirm`. Confirmation records the customer's intent to set up the current or provided PaymentMethod for future use. The endpoint returns the resulting [[stripe-setup-intents|SetupIntent]] (raw lines 5–11, 22–27 and 397–399).

## Confirmation outcomes

When no additional customer steps are required, the SetupIntent transitions to `succeeded`. If more steps are required, it enters `requires_action` and supplies `next_action`. A failed setup leads to `requires_payment_method`, or `canceled` once the confirmation limit is reached. This reference leaves the exact limit unspecified (raw lines 7–11).

## Credentials, method and next actions

The ID is required, and a publishable key requires the SetupIntent's `client_secret`. Explicit request values override overlapping `confirmation_token` properties. `payment_method` specifies an existing method, while `payment_method_data` creates and sets a method. `allowed_payment_method_types` filters which types Stripe considers when deciding what to offer. Its enum is a request schema (raw lines 66–72 and 371–389).

`return_url` is for cards and other redirect-based methods. It can use a mobile app URI scheme. Set `use_stripe_sdk=true` for server-side confirmation when Stripe.js, iOS or Android handles the next actions on the client (raw lines 391–395).

The secret-key fixture first creates a SetupIntent with automatic payment methods. The `2026-10-28.endive` Confirm example sends `pm_card_visa` and shows a non-live `succeeded` result with `next_action=null` (raw lines 13–64).

## Related Pages

- [[source-stripe-payment-intents#Saving a payment method]] — Separate no-charge setup guide and consent context.
- [[source-stripe-api-setup-intents-object]] — SetupIntent state and diagnostic fields.
- [[source-stripe-inapp-migrate-confirmation-tokens]] — Mobile ConfirmationToken integration guidance.

## Raw Sources

- [[raw/stripe-api-setup-intents-confirm-2026-11-07|Confirm a SetupIntent API, captured 2026-11-07]]

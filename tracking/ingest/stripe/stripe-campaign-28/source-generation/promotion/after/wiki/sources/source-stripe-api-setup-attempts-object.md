---
title: "Stripe — SetupAttempt object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/setup_attempts/object"
raw_files:
  - "stripe-changelog-dahlia-2026-04-22-setup-attempt-payment-method-details-for-cards-moto-2026-11-07.md"
  - "stripe-api-setup-attempts-object-2026-11-07.md"
tags: [stripe, api-v1, setup-intents, setup-attempts, payment-methods]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes `setup_attempt`, the record of one [[stripe-setup-intents|SetupIntent]] confirmation attempt. It identifies the parent SetupIntent and PaymentMethod, records the method details at confirmation, and can expose a nullable `setup_error` for that attempt (raw lines 69–88). Customer, customer account, application, `on_behalf_of` and usage attributes describe the SetupIntent at this confirmation (raw lines 41–42, 52–56, 69–70 and 87–88).

`status` describes the attempt. The documented values are `requires_confirmation`, `requires_action`, `processing`, `succeeded`, `failed` and `abandoned` (raw lines 84–85). The reference's `succeeded` example is a test-mode, off-session card setup with `setup_error=null` (raw lines 9–31). A later payment outcome belongs to the payment flow.

- [[raw/stripe-changelog-2020-08-27-updates-3d-scure-charge-object-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical removal of old Charge and SetupAttempt 3D Secure fields.

- [[source-stripe-api-payment-methods-object#June 2026 Dahlia BLIK buyer ID]] — 2026-06-24.dahlia reference. Dated BLIK merchant-scoped identifier and separately named response surfaces.

### April 2026 Dahlia Setup Attempt card MOTO readback

The April 22, 2026 Dahlia changelog adds Boolean `payment_method_details.card.moto` to the SetupAttempt object. It indicates whether the card attempt was processed as mail order or telephone order (MOTO), which the note describes as outside the scope of Strong Customer Authentication. Stripe relates the returned field to the existing Charge indicator and points to SetupIntent `latest_attempt` as the setup-side readback route alongside PaymentIntent `latest_charge` for payments.

The REST matrix lists only the SetupAttempt object’s card details. The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The release leaves field nullability, omission, backfill, request inputs, and case-specific compliance outcomes unspecified. See [[stripe-setup-intents#Attempts and diagnostics|SetupIntent attempts and diagnostics]], the separate [[source-stripe-terminal-moto|Terminal MOTO integration]], and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Ownership and Money Movement

`attach_to_self` attaches the PaymentMethod to the in-context Stripe Account for that account's own money movement. It cannot be `true` when setting up a PaymentMethod for a Customer and defaults to `false` when attaching to a Customer (raw lines 44–47). The separate nullable `flow_directions` attribute describes intended money movement. `inbound` identifies the origin to pull funds from, while `outbound` identifies the destination to send funds to. Both may be included (raw lines 58–65).

## Related Pages

- [[source-stripe-payment-intents#Saving a payment method]] — SetupIntent workflow and lifecycle context.
- [[source-stripe-api-setup-intents-object]] — Parent SetupIntent attributes.
- [List SetupAttempts](https://docs.stripe.com/api/setup_attempts/list) — Related operation reference.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-04-22-setup-attempt-payment-method-details-for-cards-moto-2026-11-07|April 2026 Dahlia Setup Attempt card MOTO changelog]]
- [[raw/stripe-api-setup-attempts-object-2026-11-07|SetupAttempt object API, captured 2026-11-07]]

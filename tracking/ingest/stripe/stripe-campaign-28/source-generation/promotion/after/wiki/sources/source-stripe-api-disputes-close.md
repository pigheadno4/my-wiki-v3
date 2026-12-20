---
title: "Stripe — Close a Dispute"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/disputes/close"
raw_files:
  - "stripe-api-disputes-close-2026-11-07.md"
tags: [stripe, disputes, chargebacks, evidence, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/disputes/:id/close` with a required Dispute ID. Closing accepts the dispute as lost without submitting evidence. The endpoint prose describes the transition from `needs_response` to `lost` and states that closure is **irreversible**. The endpoint returns a Dispute object (raw lines 5–9, 18–24, 81–88).

- [[source-stripe-disputes-responding#June 2026 Dahlia Mastercard compliance dispute API]] — 2026-06-24.dahlia reference. Dated Mastercard compliance classification, options and fee scope.

## Inquiry fixture

The setup illustrates creating a PaymentIntent with the inquiry test method `pm_card_createDisputeInquiry`. The `2026-10-28.endive` response example shows `livemode: false` and `status: warning_needs_response`, unlike the `lost` outcome described in the endpoint prose. The capture leaves this discrepancy unresolved. The example does not establish an inquiry-close transition or eligibility (raw lines 7–9, 11–24, 72–78).

## Related

- [[disputes#Stripe Disputes API]] — Stripe dispute operations and evidence context
- [[source-stripe-disputes-api#Disputes REST event map]] — distinct closure and funds events
- [[source-stripe-disputes-responding#Review the Category and Complaint]] — Dashboard inquiry handling
- [[source-stripe-disputes-visa-compliance]] — separately documented Visa compliance cases

## Raw Sources

- [[raw/stripe-api-disputes-close-2026-11-07|2026-11-07 Close a dispute API reference]]

---
title: "Stripe Issuing — Submit a dispute"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/dispute/submit"
raw_files:
  - "stripe-api-issuing-dispute-submit-2026-11-07.md"
tags: [stripe, issuing, disputes, evidence, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/disputes/{id}/submit` to send an existing Issuing Dispute to the card network. Stripe checks for all evidence fields required for the dispute reason at submission. See [Dispute reasons and evidence](https://docs.stripe.com/issuing/purchases/disputes.md#dispute-reasons-and-evidence) for the separate reason-specific guide and [[source-stripe-api-issuing-disputes-update]] for evidence updates before submission (raw lines 5–7 and 16–22).

## Request and result

Supply the required Issuing Dispute ID. The table lists optional metadata and supports clearing individual keys or the entire map with empty values. It does not list an `evidence` request field for this operation. Success returns the dispute with `status=submitted`. This state records submission and leaves adjudication to a later outcome (raw lines 49–59).

The `2026-10-28.endive` request example targets a Dispute ID and illustrates a non-live fraudulent dispute linked to an Issuing Transaction. The separate sample setup shows a PaymentIntent inquiry but does not show how it produces the Issuing Dispute ID. Treat that setup as an example rather than a general PaymentIntent prerequisite (raw lines 9–22 and 26–47).

## Related

- [[source-stripe-api-issuing-disputes]] — Issuing Disputes route and event map.
- [[source-stripe-api-issuing-disputes-create]] — create an unsubmitted Issuing Dispute.
- [[source-stripe-disputes-api]] — separate merchant-side payment disputes.
- [[stripe-issuing#Disputes]] — issuer dispute lifecycle.

## Raw Sources

- [[raw/stripe-api-issuing-dispute-submit-2026-11-07|Submit an Issuing Dispute, captured 2026-11-07]]

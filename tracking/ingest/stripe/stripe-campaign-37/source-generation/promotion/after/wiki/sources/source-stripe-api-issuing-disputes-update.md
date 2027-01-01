---
title: "Stripe Issuing — Update a dispute"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/disputes/update"
raw_files:
  - "stripe-api-issuing-disputes-update-2026-11-07.md"
tags: [stripe, issuing, disputes, evidence, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/disputes/{id}`. Supply a valid Issuing Dispute ID to receive the updated dispute. The update sets supplied parameters and leaves omitted parameters unchanged. An empty string unsets a property of the `evidence` object (raw lines 5–7, 16–27 and 54–70).

- [[source-stripe-issuing-purchases-disputes-how-to-submit]] — November 2026 Stripe guide — How to submit Issuing disputes.

## Amount, evidence and metadata

Optional `amount` uses the Card's currency and smallest unit. Use the [evidence field query](https://docs.stripe.com/api/issuing/disputes/update.md?query=evidence) for nested fields. To clear individual metadata keys or the entire map, post an empty value to the respective key or to `metadata` (raw lines 59–66).

The `2026-10-28.endive` request example adds `not_received` evidence and sends an empty explanation. Its non-live, `unsubmitted` response still shows the explanation as an empty string. The capture does not establish how every unset field is represented in a response. The example's PaymentIntent inquiry setup does not show how it obtains the Issuing Dispute ID (raw lines 9–27 and 31–52).

## Related

- [[source-stripe-api-issuing-dispute-submit]] — separate submission to the network.
- [[source-stripe-disputes-api]] — merchant-side `POST /v1/disputes/{id}`, with its own evidence and submit controls.
- [[source-stripe-api-issuing-disputes]] and [[stripe-issuing#Disputes]] — issuer dispute context.

## Raw Sources

- [[raw/stripe-api-issuing-disputes-update-2026-11-07|Update an Issuing Dispute, captured 2026-11-07]]

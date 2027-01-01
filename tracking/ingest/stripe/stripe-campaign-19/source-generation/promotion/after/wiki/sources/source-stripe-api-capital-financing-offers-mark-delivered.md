---
title: "Stripe API: Mark a Financing Offer Delivered"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capital/financing_offers/mark_delivered"
raw_files:
  - "stripe-api-capital-financing-offers-mark-delivered-2026-11-07.md"
tags: [stripe, capital, connect, financing, offers]
---

## Overview

The November 7, 2026 [[stripe]] reference documents `POST /v1/capital/financing_offers/{id}/mark_delivered`. The platform uses it to acknowledge that it has received a financing offer and delivered it to the intended merchant. The call requires the offer's string ID and returns a [[source-stripe-api-capital-connect-financing-object|Financing Offer object]] (raw lines 5–14 and 41–48).

> [!warning] Contradiction
> The custom integration guide’s cURL example omits the HTTP method and request data. This operation reference specifies POST with a required offer ID. See [[source-stripe-capital-api-integration#Platform program and offer delivery]].

- [[source-stripe-capital-marketing]] — Marketing your Capital program.

## Response example

The secret-key cURL example uses API version `2026-10-28.endive` and shows an offer with `status: delivered` and `livemode: true` (raw lines 9–39). For routes to approved financing proceeds, see [[stripe-payouts#Supported Bank Account Types|Stripe Payouts]].

## Raw Sources

- [[raw/stripe-api-capital-financing-offers-mark-delivered-2026-11-07|Mark a Financing Offer Delivered API, 2026-11-07]]

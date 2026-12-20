---
title: "Stripe Issuing Connect Cardholder review and validation controls"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/connect/cardholders-controls"
raw_files:
  - "stripe-issuing-connect-cardholders-controls-2026-11-07.md"
tags: [stripe, issuing, connect, cardholders, verification]
---

## Overview

The November 2026 [[stripe|Stripe]] guide describes Issuing and Connect screening of names, dates of birth and billing addresses. Street addresses and expanded disallowed-name rules apply to newly created or updated Cardholders after October 31, 2024. Stripe applies its updated flow when creating Cardholders in the Dashboard. See [[stripe-issuing#Cardholders and cards|Issuing Cardholders]] and [[source-stripe-api-issuing-cardholders-create#Overview|Cardholder Create]] (raw lines 9–15 and 76–78).

## Review and additional information

- A name or DOB update error can indicate an active Stripe review without any immediate action required. Stripe decides and updates `disabled_reason`. Wait for the review decision's update event before retrying (raw lines 17–24).
- If the error instead calls for additional details, inspect `requirements.past_due`, collect the requested details and send them through [[source-stripe-api-issuing-cardholders-update#Authorization and contact changes|Cardholder Update]]. Replaying the unchanged request leaves the documented requirement unmet (raw lines 26–33).

> [!warning] Contradiction
> The guide prints `cardholder.updated` for both the review decision and a late invalid-address finding, and links that label to the Cardholder `requirements.past_due` definition. The separately checked public v1 [[source-stripe-api-events-types|Event Types snapshot]] names the type `issuing_cardholder.updated` for the `issuing.cardholder` object (controls guide raw lines 24 and 60; Event Types raw lines 650–653).

## Name, address and authorization controls

Verify an invalid name with the customer and contact Stripe when a correct name is rejected. The guide uses the individual's name in place of a business name in the normal case. It describes possible sole proprietor and special-use exceptions subject to checking with Stripe (raw lines 35–49).

Billing requires a valid, verifiable physical street address. The guide allows a PO box for card shipping. An address that passes initial validation may later be invalidated and reported by the update event. In sandbox billing `line1`, the guide uses `123 Fake Street` to produce undeliverable and says all other values produce deliverable (raw lines 51–66).

A Cardholder's default `active` expresses platform enablement, while Stripe screening can still block attached-card authorizations. A Cardholder set to `inactive` declines attached-card authorizations with `cardholder_inactive`. See [[source-stripe-api-issuing-cardholders-object#Status, verification and decline reasons|Cardholder Object status]] (raw lines 68–74).

## Raw Sources

- [[raw/stripe-issuing-connect-cardholders-controls-2026-11-07|November 7, 2026 capture]]

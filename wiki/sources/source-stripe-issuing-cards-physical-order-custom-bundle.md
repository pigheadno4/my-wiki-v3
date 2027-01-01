---
title: "Stripe Issuing custom physical bundle ordering"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/physical/order-custom-bundle"
raw_files:
  - "stripe-issuing-cards-physical-order-custom-bundle-2026-11-07.md"
tags: [stripe, issuing, physical-cards, personalization]
---

## Overview

This November 2026 [[stripe|Stripe]] guide describes a four-phase custom physical bundle order that starts with the Account Executive and Stripe’s Physical Cards team. The bundle becomes available in the Issuing Dashboard after manufacturing and testing. It estimates an average of 12–14 weeks before issuance, depending on design readiness and complexity. The manufacturing phase alone is estimated at 8–10 weeks. Use the order-specific estimate in its own scope alongside the separately worded [[source-stripe-issuing-cards-physical#Custom cards|physical-card launch overview]] (raw lines 9–13 and 23–25).

## Order phases and responsibilities

1. **Intake, about one week.** Contact the Account Executive for introduction to the Physical Cards team. Provide company, primary contact, estimated order size and any initial design materials for Stripe review (raw lines 15–16).
2. **Design, about one to two weeks.** Return the design form and Illustrator artwork and join a design session. Stripe works with its printer, reviews network and bank requirements, and provides final proof and pricing. Approve both before manufacturing. Complex work can take longer and prototypes may add three weeks. Stripe can help update the Illustrator template (raw lines 17–22 and 30).
3. **Manufacturing, about eight to ten weeks.** Stripe and its printer manufacture and securely ship inventory to personalization. Stripe runs quality and transaction testing and notifies you when the bundle is available in the Dashboard (raw lines 23–25).
4. **Go live, about one to two days.** Create and name a Dashboard design, create a Cardholder and Card in the Dashboard or API, and select shipping speed. Stripe works with the personalization site to print cardholder details and ship (raw lines 26–28).

See [[stripe-issuing#Physical cards and personalization|physical cards and personalization]], [[raw/stripe-issuing-cards-physical-create-design-2026-11-07|downstream design guide selector]] and [[source-stripe-api-issuing-physical-bundles-object#Availability and fulfillment|Physical Bundle availability and fulfillment]]. The order phases describe coordination and Dashboard handoff; the API reference defines separate object states.

## Raw Sources

- [[raw/stripe-issuing-cards-physical-order-custom-bundle-2026-11-07|November 7, 2026 capture]]

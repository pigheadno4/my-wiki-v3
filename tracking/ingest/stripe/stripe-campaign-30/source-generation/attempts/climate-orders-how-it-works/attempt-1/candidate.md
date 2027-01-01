---
title: "November 2026 Climate Orders lifecycle"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/climate/orders/how-it-works"
raw_files:
  - "stripe-climate-orders-how-it-works-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, delivery]
---

## November 2026 Climate Orders lifecycle

The November 7, 2026 guide describes Frontier sourcing and vetting suppliers, contracting long-term offtakes, monitoring supplier milestones, and managing delivery and retirement. Durability over 1,000 years, a path below USD 100 per ton, and a path over 0.5 gigatons per year are examples of supplier selection criteria. The guide also lists additionality and independently verifiable outcomes among its criteria. These are criteria and targets (raw lines 9–45).

### Delay, failure and spot purchases

A project is delayed when it misses the original `expected_delivery_year` but expects delivery within two years. It fails if it cannot deliver within two years of that original year. The guide says Stripe sends an email and the relevant webhook at least 60 days in advance for an order delay or failure. With a delay, the buyer can wait or take a full refund. On an individual supplier failure, Frontier tries to find a similar supplier, possibly with differences in pathway, geography, or price. A buyer who declines that substitution can cancel for a full refund. These delay and failure routes exclude spot purchases, for which the guide says verified inventory is already delivered to Stripe and is retired to the buyer within 30 days of purchase. See the separately documented conditions at [[source-stripe-api-climate-order-cancel#Refund and notice conditions]] (lines 47–56, 67).

### Delivery, retirement and claims

Frontier retires verified units on an independent third-party registry and supplies a delivery certificate and supplier details at delivery. It retires on behalf of the buyer or beneficiary where possible, with retirement in Frontier's name if the buyer cannot be named on the registry. The guide describes using units for net-zero or carbon-neutrality claims only after delivery and cites separate emissions-reduction, residual emissions, and mitigation considerations in its footnotes. Its wording establishes no verification, actual retirement, or claim outcome for an individual order (lines 58–67, 78–80).

## Related Pages

- [[stripe]] and [[stripe-index#Climate Orders and products]] — provider and Climate Orders navigation.
- [[source-stripe-api-climate-order#Overview]] and [[source-stripe-api-climate-order-object#Status and delivery]] — API routes and object status.
- [[source-stripe-api-climate-order-cancel#Refund and notice conditions]] — separate refund and notice authorities.
- [[source-stripe-climate-orders-carbon-removal-inventory]] — inventory and portfolio terms.

## Raw Sources

- [[raw/stripe-climate-orders-how-it-works-2026-11-07|How Climate Orders work, 2026-11-07]]

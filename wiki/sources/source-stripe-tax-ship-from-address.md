---
title: "Stripe — Tax ship-from addresses"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/ship-from-address"
raw_files:
  - "stripe-tax-ship-from-address-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how the standalone Stripe Tax API selected a transaction’s tax origin when goods shipped from a location other than the head office. The selection depended on the head office, shipping origin and customer locations.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-tax-standalone-tax-api|standalone Tax API example]] used Naperville, Illinois as the origin for a Florida business shipping to Springfield, Illinois (L222–243). For a Florida head office, the ship-from guide would default to the head office because its US exceptions did not list Illinois (L79–88). The sourcing conflict remains unresolved.

## Key takeaways and detail locators

- The guide limited ship-from addresses to the standalone Tax API and excluded Payment Links, Checkout, Billing and Invoicing. It offered an email request for preview access with other integrations without establishing access or availability (L19–33, L107).
- When creating a tax calculation, merchants could supply `ship_from_details.address` with a two-letter ISO `country` code and, for US addresses, a required `postal_code`. An unrecognized address returned `shipping_address_invalid` (L37–69).
- The configured head office was the default origin when no ship-from address was supplied. Stripe Tax designated one origin per transaction, so the guide instructed merchants to split transactions containing products that required different origins (L15–17, L73–75, L106).
- When all three locations were in the US, Stripe Tax first used the ship-from address if all three were in Texas. Next, it used the ship-from address if the warehouse and customer shared a state different from the head office state and that state was Arizona, Missouri, Ohio, Tennessee, Utah or Virginia. Otherwise it used the head office (L79–88).
- When all parties were outside the US, the supplied ship-from address took priority. Under the EU Import One-Stop Shop (IOSS) scheme, businesses with an EU origin address shipping goods from outside the EU to EU customers had to supply the ship-from address for the correct IOSS rules to apply (L90–94).
- For mixed US and non-US locations, a US head office and US customer with a foreign shipping origin resulted in the head office being used. With a non-US head office and a US ship-from location in the same state as the customer, Stripe Tax used the **customer’s address as the origin** in Arizona, Missouri, Ohio, Tennessee, Utah and Virginia. All other mixed combinations used the ship-from address (L96–102).

> [!warning] Contradiction
> The concept describes ship-from support as a beta for Illinois-origin rules. The November guide documented standalone Tax API support, listed Texas and six other states for its US ship-from rules, and described a preview for other integrations. It did not identify Illinois as a ship-from sourcing exception (L21–33, L79–88, L107).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-ship-from-address-2026-11-07|tax/ship-from-address · 2026-11-07]]

---
title: "Stripe — Adds address collection precision for automatic tax"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-tax]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/automatic-tax-address-collection-precision"
raw_files:
  - "stripe-changelog-endive-2026-11-18-automatic-tax-address-collection-precision-2026-12-29.md"
---

## December 29, 2026 · Adds address collection precision for automatic tax

The November 18, 2026 Endive release lets integrators choose how much customer address information Checkout collects for automatic tax on Checkout Sessions with `ui_mode` set to `form`. Set `automatic_tax.address_collection_precision` at creation to `minimal` for the fields needed to calculate tax in the customer’s country or keep the default `full` for maximum accuracy.

- `full` collects a complete address where that improves accuracy, such as in the US. Stripe recommends it where tax rates vary below the postal-code level.
- Setting `billing_address_collection` to `required` forces full billing address collection and rules out `minimal`. Remove that setting or use `auto` to collect less information.
- The Checkout Session returns the selected value in `automatic_tax.address_collection_precision`.
- For `2026-11-18.endive`, upgrade to the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK instructions specify a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-automatic-tax-address-collection-precision-2026-12-29|Adds address collection precision for automatic tax, December 29]] · What’s new, lines 9–14. Impact, lines 18–22. Changes, lines 24–72. Upgrade, lines 74–162.

## Related

[[stripe]] · [[stripe-tax]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-automatic-tax-address-collection-precision-2026-12-29|December 29, 2026 · Adds address collection precision for automatic tax]]


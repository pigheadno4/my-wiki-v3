---
title: "Stripe — Renames the wire network value to fedwire for Financial Address credit simulations"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/wire-network-value-fedwire-rename-financial-address-credit-simulations"
raw_files:
  - "stripe-changelog-endive-2026-10-28-wire-network-value-fedwire-rename-financial-address-credit-simulations-2026-12-29.md"
---

## December 29, 2026 · Renames the wire network value to fedwire for Financial Address credit simulations

Stripe’s `2026-10-28.preview` release note directs sandbox integrations to replace `wire` with `fedwire` in the `network` request parameter when simulating a Financial Address credit for a US Fedwire transfer. The endpoint accepts both values for backward compatibility, but `wire` is deprecated.

To adopt the preview, upgrade to the corresponding SDK version or, if you use no SDK, send `Stripe-Version: 2026-10-28.preview` with API requests. Upgrade the API version for webhook endpoints and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-wire-network-value-fedwire-rename-financial-address-credit-simulations-2026-12-29|Renames the wire network value to fedwire for Financial Address credit simulations, December 29]] · What’s new and Impact (lines 7–15), Changes → REST API (lines 19–23), Upgrade → REST API (lines 61–68).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-wire-network-value-fedwire-rename-financial-address-credit-simulations-2026-12-29|December 29, 2026 · Renames the wire network value to fedwire for Financial Address credit simulations]]


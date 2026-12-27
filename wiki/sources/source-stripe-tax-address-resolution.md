---
title: "Stripe — Resolve tax addresses"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/address-resolution"
raw_files:
  - "stripe-tax-address-resolution-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 preview guide described how to check an address before calculating tax with `POST /v2/tax/operations/resolve_address`. The response indicated how precisely Stripe Tax could determine the rate and which address fields might improve that precision.

## Key takeaways and detail locators

- The guide invited users to request preview access by email. Its general prerequisites were Stripe Tax setup and configured tax settings. It separately allowed merchants to validate their own origin address before configuring tax settings. (L16–30, L200–234)
- The request body contained an `address` object. The response included `precision`, `precision_details.issues` and the address. Precision ranged from `address` through `street`, `postal_code`, `city`, `state` and `country` to `none`. (L32–80)
- `none` meant the address could not support a tax calculation. Any other precision was usable, although the rate could be approximate. Empty `issues` indicated the best rate Stripe Tax could determine for that location, even at street or country precision. An issue with code `required_for_improved_precision` identified a field that might improve accuracy. (L80–89, L103–134)
- For customer creation, the guide recommended resolving the address first and prompting the customer to supply or correct flagged fields before creating the customer. (L136–197)
- Only the US supported `address` precision. The guide listed `country`, `state`, `city`, `postal_code` and `line1` for that level. In the Florida examples, state and country alone yielded `none`, while adding a postal code yielded `postal_code` with issues for `city` and `line1`. (L74–76, L95–97, L238–281)
- Canada and India reached `state` precision with the country plus either a state or postal code. The Canadian country-only example returned `country` with both alternatives flagged. For countries with a single nationwide rate, the country code alone could provide the best precision. (L95–101, L283–320, L397–414)
- Spain’s examples distinguished the Canary Islands and Ceuta, where regional rates applied, from Malaga, where `country` precision with no issues was sufficient. Spain’s country-only example suggested collecting a state or postal code. (L322–376)

> [!warning] Contradiction
> The Spanish example with postal code `38003` and no state returned `state` precision with no issues (L324–339). The guide later said a postal code without a state always triggered a `state` issue and illustrated that outcome with `29001` (L378–395). The general rule for Spanish postal codes without a state remains unresolved.

- The API did not accept `line2`. Precision guarantees applied only to the Stripe Tax engine. Daily usage limits applied in both live mode and sandboxes, and the guide directed users who reached them to Stripe support. (L416–420)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-address-resolution-2026-11-07|tax/address-resolution · 2026-11-07]]

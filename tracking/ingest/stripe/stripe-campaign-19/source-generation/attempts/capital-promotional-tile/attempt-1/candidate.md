---
title: "Stripe — Capital Promotional Tile"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/promotional-tile"
raw_files:
  - "stripe-capital-promotional-tile-2026-11-07.md"
tags: [stripe, capital, connect, embedded-components, private-preview]
---

## Preview scope and Account Session

The November 7, 2026 [[stripe|Stripe]] guide describes the white-labeled [[stripe-capital|Capital]] promotional tile for connected accounts in the US, UK, France, Germany, Australia and Canada. The component uses beta server SDKs and preview Connect.js packages. The exact SDK floors and React option are in raw lines 22–58.

In the connected account's Account Session, enable `components[capital_financing_promotion]`. The curl fixture pins `2026-10-28.preview` with `embedded_connect_beta=v2`. Initialize Connect.js, create `capital-financing-promotion`, and use `setLayout` to choose `full` or the smaller `banner` layout. Stripe links to its privacy and Capital explanations by default and allows equivalent custom links (raw lines 24–26 and 60–89).

## Display conditions

An active offer shows its details and a **Start application** button. Active financing in progress causes the component to return null. The no-active-financing state can show generic eligibility information. To hide the tile without an eligible offer, the sample callback hides the wrapper for `productType: none` and shows it for `standard` or `refill`. Where multiple users share an account, Stripe suggests limiting the tile to owners or admins who can apply (raw lines 95–127).

## Activation and live review

The guide requires automatic offers and submission for review before activation. For live component use, Stripe and its financial partners must approve all customer-facing Capital content. Preview with a `delivered` sandbox test offer and submit screenshots or video. Approval is the stated live-enablement gate. The sandbox preview gives no live eligibility or funding evidence (raw lines 22–26 and 129–139).

## Related Pages

- [[stripe-capital#Integration modes]] — Capital component and integration routes.
- [[source-stripe-capital-embedded-component-integration]] — broader private-preview setup.
- [[source-stripe-api-account-sessions]] — generic Account Session API.
- [[source-stripe-api-capital-connect-financing-object]] — separate financing offer state.
- [[source-stripe-capital-marketing]] — customer-facing material approval.

## Raw Sources

- [[raw/stripe-capital-promotional-tile-2026-11-07|Stripe — Capital Promotional Tile, captured November 7, 2026]]

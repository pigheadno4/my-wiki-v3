---
title: "Stripe — Capital Promotional Tile"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/promotional-tile"
raw_files:
  - "stripe-capital-promotional-tile-2026-12-29.md"
  - "stripe-capital-promotional-tile-2026-11-07.md"
tags: [stripe, capital, connect, embedded-components, private-preview]
---

## December 29, 2026 · Capital promotional tile component

During active financing, Stripe’s promotional tile shows refill offer details and a **Start application** button when a refill is available. Otherwise, it returns null.

- For connected accounts in the US, UK, France, Germany, Australia and Canada, use the private-preview SDKs, enable `capital_financing_promotion` in the Account Session and select `banner` with `setLayout` for the smaller tile.
- Enable automatic offers and submit the integration for review before activating Capital. Preview a `delivered` sandbox offer and submit screenshots or video. Live use requires Stripe and its financial partners to approve all customer-facing Capital content.

On November 7, 2026, line 104 said active financing always returned null, although the optional callback already showed the wrapper for `refill` (lines 116–125). On December 29, 2026, line 104 explicitly distinguishes an available refill from no refill. The callback is unchanged (lines 116–125). The Account Session example advances from `2026-10-28.preview` to `2026-12-16.preview` and retains `embedded_connect_beta=v2` (both captures, line 71).

Evidence — [[raw/stripe-capital-promotional-tile-2026-12-29|Capital promotional tile component, December 29]] · December 29, 2026, lines 24–26, 30–58, 62–89, 99–127 and 133–139.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-capital-promotional-tile-2026-12-29|December 29, 2026 · Capital promotional tile component]]

- [[raw/stripe-capital-promotional-tile-2026-11-07|Stripe — Capital Promotional Tile, captured November 7, 2026]]

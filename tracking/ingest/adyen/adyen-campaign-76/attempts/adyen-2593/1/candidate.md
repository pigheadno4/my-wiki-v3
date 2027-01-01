---
title: "Adyen Uplift experiments"
type: source
date_ingested: 2026-10-22
original_format: webpage
canonical_url: "https://docs.adyen.com/uplift/uplift-experiments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/uplift/uplift-experiments/2026-12-27.md"
  - "adyen/docs/uplift/uplift-experiments/2026-09-15.md"
tags: [adyen, uplift, experiments, checkout, optimization, risk]
---

## Overview

The 2026-12-27 Adyen Uplift guide covers Customer Area experiments on real transactions in a live account. Merchants can test checkout changes or recommended settings. Risk profile comparisons follow separate Protect A/B testing instructions (lines 19–21, 43–61).

## Key takeaways

An Uplift-compatible online payments integration is required. All Customer Area users can see Experiments. Starting checkout tests requires Merchant admin or both Merchant manage Uplift optimize settings and Change payment methods. Recommendation-based optimization requires Merchant manage Uplift optimize settings. Risk tests require Risk admin and Protect premium (lines 29–33, 61).

Temporary checkout exclusion requires an activated, non-primary method and at least three active methods. Dynamic ordering requires Personalize eligibility, enabled dynamic ordering and, for Advanced flow, shopperConversionId (lines 32–33, 45–47, 95–96).

Dynamic ordering and eligible recommendation tests split selected traffic equally between current and alternative settings. Their creators can edit names and traffic percentages while running (lines 110–124, 130–149).

First results take about four hours. Adyen recommends waiting for statistical significance. Checkout and optimization tests stop automatically after 180 days with starting settings unchanged. Manual End keeps the current optimization setting. End & change setting applies the recommendation (lines 153–178).

> [!warning] Contradiction
> Conflict between the documented stopping rules. On 2026-09-15, lines 91, 124 and 149 said checkout payment-method, checkout dynamic-ordering and optimization experiments continued until the user stopped them. On 2026-12-27, lines 91, 124, 149 and 169 add an automatic stop after 180 days that leaves starting settings unchanged. Neither capture establishes that limit for risk tests (both lines 57–61). Manual checkout End and the optimization choice between End and End & change setting remain unchanged (2026-09-15 lines 169–176, 2026-12-27 lines 171–178). The September wiki summary overstated the rerun advice by saying it applied whenever a test stopped early. Both captures tie it specifically to stopping before statistical significance (2026-09-15 lines 165–167, 2026-12-27 lines 165–167). The September wiki's eligibility wording also needs qualification. Country, payment-method and feature requirements are examples that vary by recommendation, not universal prerequisites (2026-09-15 lines 51–53 and 132–133, 2026-12-27 lines 51–53 and 132–133).

## Related

- [[adyen]] · [[adyen-uplift]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen documentation snapshot describes how merchants start, evaluate, and stop Uplift checkout and optimization experiments, and routes risk A/B tests to separate Protect documentation. These are experiments on real transactions in a live Adyen account, not simulations or evidence that any merchant achieved uplift. See [[adyen]] and [[adyen-uplift]].

### Key takeaways · 2026-09-15

- The integration must support Adyen Uplift. All Customer Area users can see the Experiments page, but starting a checkout experiment requires Merchant admin or Merchant manage Uplift optimize settings together with Change payment methods; a recommendation-based optimization experiment requires Merchant manage Uplift optimize settings; a risk experiment requires Risk admin and Protect premium. [Requirements, raw lines 23–33; Risk experiments, lines 57–61]
- A checkout payment-method experiment tests temporarily excluding an already activated method for a selected country or region, with at least three active methods; primary methods such as credit or debit cards cannot be tested this way. Dynamic-ordering experiments require the Personalize requirements and, for Advanced flow, `shopperConversionId`; dynamic ordering must already be enabled. [Requirements, lines 32–33; Checkout experiments, lines 43–47; Dynamic ordering, lines 93–96]
- An optimization experiment is available only when an applicable recommendation offers it and its country, payment-method, feature, and other stated requirements are met. The selected transaction traffic is split evenly between current Variant A and recommended Variant B. Choosing a recommendation and creating a test does not itself adopt the recommended setting. [Optimization experiments, lines 49–55; Start, lines 126–149]
- Results for running and completed experiments can be compared in Customer Area; first results take about four hours, with later updates. Adyen recommends waiting for statistical significance before stopping. If stopped early, it recommends rerunning longer or with more traffic. These are evaluation guidance, not a measured outcome for an account. [Results, lines 151–161; Stop, lines 163–167]
- For optimization, **End** stops while retaining the current setting, whereas **End & change setting** acts on the recommendation and changes settings. Checkout uses **End**. The live-transaction exposure and setting-change choice are material operational boundaries. [Stop, lines 169–176]

### Detail locators · 2026-09-15

- Checkout payment-method creation, merchant-account/country choice, traffic percentage and ability to change traffic: raw lines 65–91.
- Dynamic ordering goals Conversion and Cost, equal variant allocation, example percentages and editing limits: raw lines 93–124.
- Recommendation-based optimization creation and merchant-account/traffic selection: raw lines 126–149.
- Customer Area results navigation and experiment-type tabs: raw lines 151–161. Risk experiment procedure is only linked from this page: raw lines 57–61.

### Related · 2026-09-15

- [[adyen-uplift]]
- [[adyen-risk-management]]

## Raw Sources

- [[raw/adyen/docs/uplift/uplift-experiments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/uplift/uplift-experiments/2026-09-15|Adyen Uplift experiments, 2026-09-15 snapshot]]

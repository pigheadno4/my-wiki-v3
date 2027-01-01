---
title: "Adyen Uplift"
type: concept
category: technology
tags: [adyen, uplift, partners, risk, tokenization, checkout]
---

## Definition

Adyen Uplift is a five-module set of recommendations, experiments, and automation spanning Protect, Tokenize, Authenticate, Optimize, and Personalize. The partner enablement guide distinguishes partner-built integration support, merchant configuration choices, and Adyen-side evaluation or routing. The modules have separate prerequisites and optional or premium features. [[source-adyen-docs-partners-uplift-enablement]]

## Evidence boundary

The captured enablement guide describes intended capabilities and vendor performance aims. It does not establish any merchant's entitlement or configuration, measured conversion or cost change, individual authentication or payment outcome, or bank settlement. Apply each module's exact source and account/flow conditions before making operational claims.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> The wiki identified conflicting stopping instructions between the two dated guides. September 15 said the checkout payment-method, checkout dynamic-ordering and recommendation-based optimization experiments kept running until stopped by the user. December 27 says those still running stop automatically after 180 days, leaving settings unchanged from the start. Neither capture extends this rule to risk tests. Both describe regular results updates for running experiments. The earlier wiki overstated the rerun advice. Both recommend more time or traffic when a user stops before statistical significance. The automatic expiry instruction gives no such advice. [[source-adyen-docs-uplift-uplift-experiments]]

For Optimize level 2 or 3 Enhanced Scheme Data on qualifying US domestic payments with the specified card schemes, September listed `additionalData.enhancedSchemeData`. December lists `enhancedSchemeData.levelTwoThree` for `/sessions` and `/payments`, with an explicit exception for Checkout API v71 `/sessions`, where the older field applies. The earlier wiki generalized the `browserInfo`, `checkoutAttemptId` and `paymentMethod` instructions beyond Advanced Web Drop-in and Web Components. Personalize expressly includes Advanced Web API-only for `shopperConversionId`. [[source-adyen-docs-uplift-uplift-requirements]]

## Sources

- [[source-adyen-docs-uplift-uplift-experiments]] — 2026-12-27 · The 2026-12-27 Adyen Uplift guide covers running and ending live checkout and recommendation-based optimization experiments in the Customer Area and directs risk profile tests to Protect.


- [[source-adyen-docs-uplift]] — 2022-modified, 2026-09-15-captured Uplift overview of role-gated dashboards, integration-dependent recommendations and five modules; expected effects and regional variation are not measured merchant outcomes.


- [[source-adyen-docs-uplift-uplift-requirements]] — 2026-12-27 · The 2026-12-27 Adyen Uplift guide covers Web Drop-in, Web Components and Web API-only integration requirements and module-specific payment-request data.


- [[source-adyen-docs-partners-uplift-enablement]] — 2026-09-15 partner guide to Uplift prerequisites and module-specific implementation, merchant decisions, version floors, and outcome limits.

## Related

- [[adyen-partners]]
- [[adyen-risk-management]]
- [[adyen-tokenization]]

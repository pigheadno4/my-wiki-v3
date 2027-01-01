---
title: "Adyen Oracle Opera Integration"
type: concept
category: technology
tags: [adyen, oracle-opera, hospitality, opi, terminals, tokenization]
---

## Definition

Adyen's Oracle Opera hospitality integration connects OPI-compatible Opera workstations to Adyen payment terminals through Oracle Payment Interface 6.2. The 2021-modified guide captured 2026-09-15 describes on-premise, hosted and cloud setups, plus a separate merchant-account-enabled route for ecommerce OPI tokens. It does not define an exact Opera-version matrix or establish a merchant's live enablement. [[source-adyen-docs-plugins-oracle-opera]]

## Payment and token boundary

Opera check-in preauthorization places a temporary hold. Top-up increases it and Authorization Release returns the held amount. Sales Completion and direct Sale/Purchase are charge paths. Void reverses the original Sale/Purchase or Sales Completion only within the same settlement day. The wiki summary of the September 15 guide described interruption too broadly. Both captures say OPI reverses a transaction if the connection between the Oracle Hospitality POS system and OPI ends before financial completion. A transaction timeout independently triggers reversal. [[source-adyen-docs-plugins-oracle-opera]]

**Ecommerce OPI tokens.** Wait for Support to activate retrieval settings on the merchant account, then use the route for the Checkout version. September did not specify a version. December limits the earlier `/payments` instructions with `additionalData.opi.includeTransToken=true` and `shopperReference=not_provided` to v70 or earlier. That route returns a transaction token without an issuer ID. From v71 the guide documents an `opi` object and offers transaction tokens and issuer IDs through `/payments` or `/storedPaymentMethods`. Token timing depends on the endpoint. Store the returned token in the Oracle database. The earlier shopper-reference value is specific to this integration. [[source-adyen-docs-plugins-oracle-opera]]

## Scope and evidence boundary

This concept is for Oracle Opera hospitality/PMS and OPI. It does not import capabilities from a different Oracle retail product. A feature list, compatible-workstation statement or sample response does not verify terminal availability, token-migration safety, payment authorization, capture, refund or financial settlement for a particular guest.

## Sources

- [[source-adyen-docs-plugins-oracle-opera]] — 2026-12-27 · The 2026-12-27 Oracle Opera guide covers Adyen’s OPI 6.2 hospitality terminal integration and version-specific Checkout API routes for ecommerce OPI tokens.

## Related

- [[adyen]]
- [[adyen-terminal-api]]
- [[adyen-tokenization]]

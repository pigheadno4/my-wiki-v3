---
title: "Adyen Payments"
type: concept
category: technology
tags: [adyen, payments, online-payments, point-of-sale, omnichannel]
---

## Definition

Adyen's top-level Payments documentation page is a channel and product directory across online, in-person and omnichannel payments. It links to payment methods, risk, tokenization, reporting, Uplift and an account/integration/go-live checklist. The 2026-09-15 snapshot describes shared-platform and “one integration” positioning; it does not specify a single merchant architecture or guarantee feature availability. [[source-adyen-docs-payments]]

## Evidence boundary

This landing page is navigation. Online website/mobile integrations, POS terminals and Unified Commerce shopper-data views have separate sources and prerequisites. The page does not establish a merchant's method, region or account eligibility, deployed checkout or terminal configuration, customer-identity matching, authorization, capture, settlement or payout.

## December 27, 2026 guide revisions

**US Debit.** The December 27 routing guide advises you to stop sending the optional `type.processingType` field ahead of its future deprecation. It gives no date. Check the returned `networkProcessingMode` for capture requirements. [[source-adyen-docs-industries-markets-us-debit]]

## Sources

- [[source-adyen-docs-industries-markets-us-debit]] — 2026-12-27 · This guide covers US Debit with Adyen Intelligent Payment Routing for online and in-person payments in the United States.

- [[source-adyen-api-explorer-document-collector-latest-overview]] — 2026-09-15-captured Document Collector API v1 overview for merchant upload of PDF cross-border invoices for INR transactions, with authentication and test/live server routes; upload and payment outcomes are outside the overview.


- [[source-adyen-docs-release-notes]] — 2022-modified, 2026-09-15-captured directory routing to six Adyen release-note areas; it contains no release-specific facts or child-page behavior.


- [[source-adyen-docs-index]] — 2026-09-14 Adyen Docs home navigation across online, POS, Platforms/Classic and Intelligent Money Movement plus developer resources; child guides own eligibility, mechanics and execution evidence.


- [[source-adyen-docs-adyen-glossary]] — 2025-modified, 2026-09-15-captured payment and Adyen terminology reference across participants, lifecycle, account/platform, POS and security; definitions are not route-specific product rules.


- [[source-adyen-docs-set-up-adyen-payments]] — 2024-modified, 2026-09-15-captured test-account, integration-choice, conditional live-application/contract and separate live-configuration route; test access or checklist use is not live approval or payment proof.


- [[source-adyen-docs-payments]] — 2026-09-15 top-level Adyen Payments landing page routing online, POS and omnichannel channels plus methods, risk, tokenization, reporting, Uplift and setup checklist.

## Related

- [[adyen-online-payments]] — website and mobile route.
- [[adyen-payment-terminals]] — in-person device route.
- [[adyen-unified-commerce]] — cross-channel customer/payment-data proposition.
- [[adyen]] — provider profile.

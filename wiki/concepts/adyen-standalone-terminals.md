---
title: "Adyen standalone terminals"
type: concept
category: technology
tags: [adyen, point-of-sale, standalone-terminals, in-person-payments]
---

## Adyen standalone terminals

Standalone means the operator initiates the transaction on the terminal without using a POS app. A terminal integrated with a POS system can also be configured for standalone use. On September 15, 2026 the overview described fallback to a standalone terminal with cellular connectivity or offline payments when the POS app could not communicate with integrated terminals. December describes enabling standalone use on an integrated terminal when the POS app temporarily cannot initiate payment. Follow the standalone setup instructions to enable this mode. Staff can start payments once the terminal applies the configuration. Changes may take time to apply. Neither guide establishes automatic failover or removal of the earlier connectivity conditions. Verify the built-in printer requirement. [[source-adyen-docs-point-of-sale-standalone]] [[source-adyen-docs-point-of-sale-standalone-standalone-build-set-up-standalone]] [[source-adyen-docs-point-of-sale-standalone-standalone-use]]

**Standalone fallback.** Staff can initiate payments directly on an enabled integrated terminal. A matching offline PIN prompts a request for card approval. PIN matching alone does not establish approval or guarantee subsequent issuer authorization. [[source-adyen-docs-point-of-sale-standalone-standalone-fallback]]

> [!warning] Default currency and MOTO setup
> The October 14 wiki summary treated the default currency format as settled. Both setup captures describe `standalone.currencyCode` as a three-digit ISO 4217 code but show `EUR` in the test PATCH example. The wiki cannot resolve the format from those examples. [[source-adyen-docs-point-of-sale-standalone-standalone-build-set-up-standalone]]
>
> December still requires MOTO enablement despite omitting it from the list of features to request through Support. The omission does not establish automatic access or a change of responsibility. [[source-adyen-docs-point-of-sale-standalone-standalone-use]]

## Scope and operating boundary

The 2026-09-15 source limits standalone use to terminals with a built-in printer because a customer must be able to receive a printed receipt. The listed models are S1F2, S1F2L, V210, V240m Plus (Brazil), V400c Plus and V400m; current model, region and merchant eligibility require separate confirmation. The overview lists payment, refund, tipping, cancellation, accessibility, surcharge, totals and receipt routes, but excludes shopper recognition and tax-free shopping and requires manual reconciliation with sales and returns. Feature procedures and account setup belong to the linked guides. This snapshot is neither security certification nor proof of a successful payment.

## Related

- [[adyen-terminal-api]] — integrated POS-app-to-terminal messages
- [[source-adyen-docs-point-of-sale-what-we-support-solutions]] — broader solution comparison

## Sources

- [[source-adyen-docs-point-of-sale-standalone-standalone-fallback]] — 2026-12-27 · Adyen’s December 27, 2026 guide covers standalone fallback on integrated payment terminals when a connection failure prevents the POS app from starting payments.

- [[source-adyen-docs-point-of-sale-standalone-standalone-build]] — 2026-09-15 Adyen standalone-build navigation hub for test checklist, go-live checklist, and terminal setup required for both test and live integrations.


- [[source-adyen-docs-point-of-sale-standalone-standalone-build-go-live-standalone]] — 2026-09-15 standalone go-live checklist for live account/finance setup, separate live terminals and configuration, optional store pre-assignment, and receipt/boarding/connectivity steps.


- [[source-adyen-docs-point-of-sale-standalone-standalone-build-standalone-checklist]] — Adyen dated test-to-live standalone checklist (fetched 2026-09-15) for account structure, printer-equipped test devices, boarding, test transactions/reconciliation and separate live application/contract.


- [[source-adyen-docs-point-of-sale-standalone-standalone-use]] — 2026-12-27 · Adyen’s 2026-12-27 standalone terminal guide covers operator and shopper payment steps, including shopper-initiated BLIK and MB WAY, and terminal refund procedures.


- [[source-adyen-docs-point-of-sale-standalone-standalone-build-set-up-standalone]] — 2026-12-27 · Adyen’s 2026-12-27 standalone terminal setup guide covers Customer Area and Management API configuration for test devices and separate setup at go-live.


- [[source-adyen-docs-point-of-sale-standalone]] — 2026-12-27 · Adyen’s 2026-12-27 standalone terminal overview covers direct payment initiation and standalone fallback on POS-integrated terminals.

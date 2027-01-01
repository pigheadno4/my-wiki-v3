---
title: "Adyen FSA and HSA Payments"
type: concept
category: technology
tags: [adyen, fsa-hsa]
---

## Definition

US Flexible Spending Account (FSA) and Health Savings Account (HSA) card acceptance starts with the business’s eligibility. In the December 27 guide, Direct Medical Services on a healthcare-only merchant category code (MCC) need no SIG-IS registration. Qualifying 90% Rule businesses register. Only the Inventory Information Approval System (IIAS) route needs the additional FSA/HSA integration. Check the certification rules for the business before relying on card eligibility. [[source-adyen-docs-payment-methods-cards-enhanced-scheme-data-fsa-hsa-sig-is-setup]]

- **Online Checkout.** For eligible Everyday Health Products purchased with US-issued Visa or Mastercard FSA/HSA cards, use IIAS to identify eligible purchases and send healthcare amounts for issuer auto-substantiation. [[source-adyen-docs-payment-methods-cards-enhanced-scheme-data-fsa-hsa]]
- **In person.** Use Terminal API card acquisition and identify eligible products in the POS app with IIAS. Collect any outstanding balance separately. If the terminal cannot reach Adyen’s backend, it blocks the FSA/HSA payment without saving it for later. Store and Forward and offline EMV are unavailable for these payments. Standard offline behavior still applies to payments without healthcare fields. [[source-adyen-docs-point-of-sale-alternative-payment-methods-fsa-hsa-payments]]

## Sources

- [[source-adyen-docs-payment-methods-cards-enhanced-scheme-data-fsa-hsa]] — 2026-12-27 · Adyen’s online Checkout guide covers IIAS auto-substantiation for Everyday Health Products purchased with US-issued Visa and Mastercard FSA/HSA cards.
- [[source-adyen-docs-payment-methods-cards-enhanced-scheme-data-fsa-hsa-sig-is-setup]] — 2026-12-27 · Adyen’s guide covers SIG-IS 90% Rule registration and IIAS certification for US online and in-person FSA/HSA card payments.
- [[source-adyen-docs-point-of-sale-alternative-payment-methods-fsa-hsa-payments]] — 2026-12-27 · This guide covers US in-person FSA/HSA healthcare payments with IIAS through Adyen’s Terminal API.

## Related

- [[adyen]]

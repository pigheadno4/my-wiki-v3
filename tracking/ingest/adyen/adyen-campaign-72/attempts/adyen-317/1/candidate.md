---
title: "Adyen Japan Credit Card Security Guidelines 5.0 guide"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/industries/markets/japan/credit-card-security-guidelines-compliance-guide"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/industries/markets/japan/credit-card-security-guidelines-compliance-guide/2026-12-27.md"
  - "adyen/docs/industries/markets/japan/credit-card-security-guidelines-compliance-guide/2026-09-15.md"
tags: [adyen, japan, credit-card-security, 3d-secure, sca]
---

## Overview

Adyen’s December 27 guide interprets Japan’s Credit Card Security Guidelines 5.0. It gives April 1, 2025 as the effective date for strong customer authentication (SCA) on in-scope online credit card payments over Japan acquiring connections, including foreign-issued cards. Merchants must implement 3D Secure 2 (3DS2). The guide disclaims legal advice (lines 19–35).

## Key takeaways

Check exclusions first. They cover prepaid and debit cards, devices without 3DS support, MOTO, recurring payments under the same agreement with the same card, separate business-to-business or employee purchasing environments, Google Pay and Apple Pay (lines 97–108).

Subscription and UnscheduledCardOnFile require SCA initially and on later payments only when agreement terms change. CardOnFile treatment depends on transaction value, risk, token history and Adyen tokenization. The guide leaves overlapping rules unresolved (lines 54–95).

With Adyen 3DS2, the default Authentication Engine triggers 3DS2 for in-scope payments. Set the default Dynamic 3D Secure rule to Prefer Not and avoid blocking authentication with authenticationData.attemptAuthentication set to never on Checkout API v69+ or executeThreeD set to false on v68 or earlier. Per-request preferences override default handling and may cause non-compliance. Merchants using third-party authentication must ensure covered payments receive 3DS2 and send authentication data to Adyen (lines 48–50, 110–141).

For in-person payments, the guide rules out PIN bypass and signature verification and says Adyen integrations need no merchant action (lines 37–44).

> [!warning] Contradiction
> Conflict within both captures remains unresolved. On 2026-09-15 and 2026-12-27, lines 69–77 allow preference-based SCA decisions for qualifying low-risk later CardOnFile payments and pre-April 2025 tokens, yet require SCA for positive-value one-off payments, previously unauthenticated tokens and high-risk transactions. Line 73 also calls older tokens out of scope, while lines 108 and 126 say Adyen will not trigger 3DS for out-of-scope transactions under default handling. Neither capture explains precedence where these conditions overlap. The plugin list changed from Shopware 5 and 6 on 2026-09-15 (line 122) to Shopware 6 on 2026-12-27 (line 122). The omission does not establish withdrawal of Shopware 5 support or a change in compliance status. Both captures retain the same Japan-acquiring scope, in-person guidance, recurring rules, exclusions including MOTO, and routing instructions (2026-09-15 lines 19–50, 52–114, 124–141 and 2026-12-27 lines 19–50, 52–114, 124–141).

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-02-21-last-modified, 2026-09-15-captured Adyen guide interprets **Japan Credit Card Security Guidelines 5.0** for online credit cards processed over **Japan acquiring connections**, citing an **April 1, 2025** effective date. It describes 3D Secure 2 routing, out-of-scope and recurring-transaction conditions, and separate in-person cardholder-verification changes. The page explicitly says it is not legal advice and supplements domestic authority, scheme and EMVCo material. Treat all scope and compliance statements as dated provider guidance; see [[adyen-3d-secure]] and [[adyen]].

### Key takeaways · 2026-09-15

- **Scope and actor:** The guide frames in-scope online credit-card transactions over Japan acquiring connections as requiring 3D Secure 2, including cards issued outside Japan. Its broad “all online” language is qualified by the page's out-of-scope list and risk-based CardOnFile conditions. This is not a universal requirement for every card type, market or payment channel, nor evidence that a particular merchant or transaction complied.
- **In-person path differs:** It says PIN bypass and signature cease to be valid verification routes for applicable in-person integrations, while asserting Adyen in-person integrations need no merchant action. That assertion belongs to this historical provider snapshot; it does not certify a merchant's terminal configuration or current compliance.
- **Recurring and out-of-scope distinctions:** The guide distinguishes initial Ecommerce CardOnFile/Subscription/UnscheduledCardOnFile use from later ContAuth transactions. Later Subscription/UnscheduledCardOnFile SCA is shown as required on changed shopper-agreement terms; CardOnFile risk decisions depend on zero-value versus nonzero, prior authenticated token, Adyen tokenization, token date and risk. Its out-of-scope list includes prepaid/debit, MOTO, certain recurring, separate B2B/employee environments, unsupported-3DS devices and Google Pay/Apple Pay. These classifications are source claims requiring current and transaction-specific verification, not blanket exemptions.
- **Routing controls and responsibility:** With Adyen 3DS2 integration, the guide says the Authentication Engine applies 3DS2 to in-scope transactions. For default handling it asks for Dynamic 3D Secure **Prefer Not** and avoidance of request flags that block 3DS: `authenticationData.attemptAuthentication: never` on Checkout API v69+ or `executeThreeD: false` on v68 or earlier. It also permits Dynamic rules or per-request preferences but warns that the latter override default routing and may cause non-compliance. When Adyen 3DS2 is not implemented, this dated guide makes the merchant responsible for ensuring the relevant in-scope online credit-card payments over Japan acquiring connections are authenticated with 3DS2 and for sending third-party authentication data in the payment request; its out-of-scope qualifications still apply. Authentication routing alone does not establish successful authentication, financial authorization, liability shift, PCI DSS status or legal compliance.

### Detail locators · 2026-09-15

- Lines 15–25: Japan-acquiring effective date, provider non-legal-advice boundary and supplemental authorities.
- `## Credit Card Security Guidelines 5.0`, lines 27–44: online credit-card/3DS2 framing and in-person PIN/signature claims.
- `## In-scope transactions`, lines 46–95: Authentication Engine and initial/later recurring/risk-based conditions.
- `## Out-of-scope transactions`, lines 97–108: enumerated exclusions and Adyen routing claim.
- `## Implement 3D Secure 2 with Adyen`, lines 110–141: Adyen versus third-party authentication responsibility, integration routes, default/Dynamic/API preference controls and versioned flags.

### Related · 2026-09-15

- [[adyen-3d-secure]] — 3DS2 integration and regional regulation route.
- [[adyen-psd2-sca-and-3d-secure]] — separate PSD2 regulatory scope.
- [[adyen-pci-dss-compliance]] — separate PCI DSS obligations; this guide does not establish PCI compliance.
- [[source-adyen-docs-online-payments-3d-secure-for-regulation-compliance]] — regional rule overview.

## Raw Sources

- [[raw/adyen/docs/industries/markets/japan/credit-card-security-guidelines-compliance-guide/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/industries/markets/japan/credit-card-security-guidelines-compliance-guide/2026-09-15|Japan Credit Card Security Guidelines guide, captured 2026-09-15]]

---
title: "Adyen · Revised EU Consumer Credit Directive (CCD2)"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/bnpl-eu-regulations"
raw_files:
  - "adyen/docs/payment-methods/bnpl-eu-regulations/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to prepare EU Buy Now, Pay Later (BNPL) advertising and checkout disclosures for the revised Consumer Credit Directive (CCD2). It distinguishes regulated BNPL partners’ duties from merchants’ communications responsibilities and explains when businesses offering their own deferred payments should review exemption limits. It gives provider, market and integration-specific instructions (lines 27–63, 67–94, 98–243).

## Key takeaways

Adyen presents its interpretation without guaranteeing completeness or accuracy and recommends independent legal advice in the relevant jurisdiction if in doubt. It gives November 20, 2026 as the EU deadline for full application and says CCD2 largely removes earlier short-term BNPL exemptions (lines 19–35). The Scalapay section reports that Italy, Spain and Portugal had yet to transpose CCD2 and that the existing framework would continue there until transposition (lines 166–172).

Regulated BNPL partners handle licensing, external creditworthiness checks, pre-contractual information including SECCI on partner-hosted pages or checkout frames before order completion, the statutory 14-day withdrawal right and hardship support before debt collection. Merchants share responsibility for consumer-facing communications. Improper promotion may expose them to legal liability (lines 35–45, 59–74).

If you use BNPL, review website content, banners, landing pages, promotional email and social ads. For general advertising, include a warning such as ‘Caution! Borrowing money costs money!’ with appropriate local wording. For a named method, follow the partner’s marketing guidelines. Some guidance was still in development, including PayPo’s (lines 49–57, 76–87, 179–185).

If your business offers deferrals or installments directly without a third-party BNPL partner, check the EU exemption limits. For ecommerce the guide gives 14 days for large companies and 50 days for SMEs. For in-person purchases it gives 50 days for both. Exceeding the applicable limit may bring the offering under regulation and require an independent lending license (lines 89–94).

Klarna’s hosted SDK widget handles messaging when you use its Widget checkout integration. Follow country-specific guidance for disclosures and wider marketing. Alma and Walley require no checkout changes in their respective provider sections, but wider marketing guidance still applies. In France, display Oney’s specified warning wherever Oney 3x, Oney 4x or another description or logo indicates a pay-later solution. Riverty requires a checkout logo change (lines 102–136, 146–148). PayPal’s disclaimer table distinguishes market and long-term installments from short-term interest-free BNPL (lines 152–164). Scalapay handles customer journey changes, including access to credit documents and presentation of financing options in France. You remain responsible for your own communications and presentation (lines 166–177).

Ratepay’s German 14-day open invoice offering requires no changes. Ratepay Direct Debit is outside CCD2’s scope. The guide announces discontinuation by November 20, 2026 for Ratepay’s Austrian 14-day open invoice offering and for Walley in Denmark. It does not confirm that either discontinuation occurred (lines 138–150).

For API-only checkout, make the required frontend changes according to each provider’s guidance. The `/paymentMethods` response supplies messages by country and method. Web Drop-in and Components support `disclaimerMessage` from 6.46.0. Upgrade to 6.51.0 or later for automatic display. Client-side configuration takes precedence (lines 189–195).

For automatic Drop-in display, upgrade to at least iOS 5.28.0, Android 5.23.0, React Native 2.16.0 or Flutter 1.16.0. With Components on those platforms, upgrade to the same respective minimum and display the disclaimer in your UI. Advanced uses `disclaimerMessage` from `/paymentMethods`. Sessions uses `paymentMethods` on `AdyenSession` for iOS, on `CheckoutSession` for Android, from `useAdyenCheckout()` inside `<AdyenCheckout>` for React Native, or on the `SessionCheckout` returned by `AdyenCheckout.session.create(...)` for Flutter (lines 197–206, 208–217, 219–228, 230–239).

For Hosted Checkout and Pay by Link, Adyen displays the messages on its hosted pages. For partners and plugins, update to a version supporting at least the applicable Drop-in or Components version (lines 241–243).

> [!info] Scope and limitations
> The guide gives November 20, 2026 as the EU deadline for full application of CCD2. Its Scalapay section says the new requirements would not apply from that date in Italy, Spain or Portugal because national transposition was pending. The capture does not establish a later effective date for those markets (lines 27, 166–172).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/bnpl-eu-regulations/2026-12-27|December 27, 2026 snapshot]]

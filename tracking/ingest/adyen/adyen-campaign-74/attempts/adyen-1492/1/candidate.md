---
title: "Adyen PayPal payment-method overview"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/paypal"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/paypal/2026-12-27.md"
  - "adyen/docs/payment-methods/paypal/2026-09-15.md"
tags: [adyen, paypal, venmo, wallets, online-payments]
---

## Overview

The December 27, 2026 Adyen overview distinguishes PayPal wallet checkout from capture. It recommends direct checkout for new Web integrations and requires redirects on iOS and Android. The PayPal Web Component supports express checkout (lines 23–31, 55–87).

## Key takeaways

When adding PayPal in the Customer Area, match the PayPal account’s capture flow. SALE defaults to immediate authorization and capture. For AUTH, select Enable authorisation & capture. Capture then follows the merchant account’s capture setting (lines 89–96).

Ask Adyen Support to switch flows. When switching to AUTH, also enable separate authorization and capture in PayPal. Neither switch permits refunds of payments authorized before the change. Switching from AUTH to SALE also prevents capturing those payments. New authorizations use the new flow (lines 98–107).

Web Drop-in and Components support PayPal and PayPal Credit from v3.7.0 and Pay Later from v5.12.0 in AU, FR, DE, IT, ES, UK and US with local currencies (lines 65–80).

Venmo is exclusive to PayPal in Web Drop-in and Components v5.42.0+, with US/USD support and no recurring payments. Its capture, refund and chargeback notes are specific to Venmo (lines 39–53).

Merchants in specific verticals and marketplaces must provide transaction context. Ask the PayPal account manager which additionalData.paypalRisk fields apply, if any (lines 109–113).

> [!info] Documentation changes
> On 2026-09-15, the PayPal table marked separate capture as supported, but the overview went from channel guidance directly to risk data without explaining capture selection or switching (lines 25–27, 82–93). Immediate capture after authorization appeared in the Venmo notes (lines 47–53). On 2026-12-27, the PayPal table and Venmo notes remain (lines 25–27, 47–53), and a new PayPal section identifies SALE as the immediate default and AUTH as capture according to the merchant account setting. The Customer Area and PayPal account must match. Changes require contacting Adyen Support, with separate authorization and capture also enabled in PayPal when moving to AUTH. Either switch prevents refunds of earlier authorizations, and AUTH to SALE also prevents their capture. New authorizations use the new flow (lines 89–107). Express checkout, channel and button requirements, and conditional risk reporting remain unchanged (2026-09-15 lines 29–45, 55–93 and 2026-12-27 lines 29–45, 55–87, 109–113). The added instructions do not establish when the underlying behavior took effect.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] payment-method overview describes PayPal wallet payments, a separate Venmo option within the PayPal Web Component/Drop-in, channel-specific direct versus redirect flows, conditional feature support, PayPal risk-data obligations, and links to channel guides. Its “International”/“Multiple” PayPal table labels and child links are broad overview metadata, not proof of a merchant's enabled countries, currencies, features, or completed payment. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The PayPal row calls it a **wallet**, labels the flow **Direct**, and marks recurring, refunds, several partial/multiple refund and capture variants, and chargebacks with checkmarks; several cells say “See note” without a clearly corresponding PayPal-specific note in this page. The channel section narrows the flow: **Web is direct**, while **iOS/Android require redirect**. Do not treat the overview checkmarks as unconstrained capture/refund entitlement or an actual transaction result. See raw lines 23–27 and 55–87.
- The PayPal Web Component can be configured for **express checkout**. For Web Drop-in/Components, the page dates PayPal and PayPal Credit Smart Payment Buttons to **v3.7.0+** and PayPal Pay Later to **v5.12.0+**, limited here to AU, FR, DE, IT, ES, UK, and US with local currencies. These are guide version/region claims, not current account or shopper availability. It recommends the latest Checkout API version without giving a minimum API version. See raw lines 29–31 and 55–87.
- **Venmo is a narrower, distinct option:** Web Drop-in/Web Component **v5.42.0+**, exclusively inside the PayPal Component; the page says that by default it is shown when merchant and shopper are both located in the US, and it can be disabled. This is a one-way display condition, not an exhaustive visibility rule. Its table says Direct (Web), US, USD, **no recurring**, and marks refunds/capture/chargebacks with notes. Multiple partial captures and partial refunds require additional Adyen configuration; payments are captured immediately after authorization by default; Venmo handles all chargebacks directly. Do not import the broader PayPal table's recurring or geography labels into Venmo. See raw lines 33–53.
- PayPal requires merchants in **specific verticals and marketplaces** to provide transaction-context risk data through `additionalData.paypalRisk`. The page directs merchants to ask their PayPal account manager which fields, if any, apply. This is conditional, not a universal field list or proof of PayPal account approval. See raw lines 89–93.
- The Web, iOS, Android, API-only, and Pay by Link entries are navigation to separate guides. This overview does not supply their requests, redirects/returns, billing-agreement consent, capture execution, or settlement procedure. See raw lines 95–125.

> [!warning] Contradiction
> This overview labels Web **Direct** and recommends that flow for new Web integrations (its raw lines 55–65), but the linked [[source-adyen-docs-payment-methods-paypal-api-only]] guide for an existing Advanced-flow **Web API-only** integration requires handling `action.type: redirect` and illustrates `RedirectShopper` (that guide's raw lines 23–30 and 621–635). The pages do not reconcile the labels. Do not apply the overview's Direct label to API-only Web or infer that every Web integration redirects.

### Detail locators · 2026-09-15

- PayPal capability matrix and ambiguous “See note” cells: raw lines 23–27.
- Express Web route, Venmo versions/default/notes: raw lines 29–53.
- Channel and Smart Payment Button version/region scopes: raw lines 55–87.
- Conditional `paypalRisk` and child-guide menu: raw lines 89–125.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-tokenization]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/paypal/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/paypal/2026-09-15|Adyen PayPal overview snapshot]]

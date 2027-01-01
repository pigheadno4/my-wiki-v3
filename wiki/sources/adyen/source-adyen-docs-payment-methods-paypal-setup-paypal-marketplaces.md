---
title: "Adyen setup PayPal for marketplaces"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/paypal/setup-paypal-marketplaces"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/paypal/setup-paypal-marketplaces/2026-12-27.md"
  - "adyen/docs/payment-methods/paypal/setup-paypal-marketplaces/2026-09-15.md"
tags: [adyen, paypal, marketplaces, platforms, setup]
---

## Overview

The 2026-12-27 guide covers online PayPal payments for marketplaces set up in Adyen for Platforms. It excludes Classic Platforms (lines 19–33). Marketplaces registered in Australia, New Zealand, the UK or the US have the same 15 listed settlement currencies as EU marketplaces plus MXN. The EU column excludes MXN (lines 35–54).

## Key takeaways

Create business and personal sandbox accounts under a PayPal developer account to simulate merchant and shopper. Check test payment status in the test Customer Area (lines 56–69, 102–108).

Use the referral URL from your Adyen contact to grant Adyen access to your PayPal marketplace account. After Adyen confirms test configuration, ask your PayPal account manager which paypalRisk fields to include alongside split payment data. The guide covers Web Drop-in and Web Components (lines 71–98).

Create and activate a live PayPal business account. Personal email is prohibited. A generic company address is strongly recommended. Repeat the referral and access steps for a live marketplace account so Adyen can configure PayPal in the live Customer Area (lines 110–128).

Implement your own logic to manage seller disputes. You may review and defend them. Respond within the days displayed or lose the dispute in the shopper’s favor (lines 137–141).

Refund through Adyen’s live Customer Area or API. PayPal portal refunds cause reconciliation discrepancies and leave the payment SettledExternally because Adyen receives no status update (lines 143–149).

> [!info] Documentation changes
> On 2026-09-15, lines 35–53 listed 15 settlement currencies for EU-registered marketplaces and described support for Australia, New Zealand, the UK and the US as coming soon. On 2026-12-27, lines 35–54 retain the EU list and show all 15 plus MXN for marketplaces registered in those four countries. The EU column explicitly excludes MXN. Neither capture establishes a rollout date or individual account eligibility.
>
> Both guides require an Adyen for Platforms marketplace, exclude Classic Platforms and retain separate test and live setup, referral permissions, split data and PayPal-specified risk fields (2026-09-15 lines 19–33, 55–127 and 2026-12-27 lines 19–33, 56–128). Both require refunds through Adyen’s live Customer Area or API and warn that PayPal portal refunds cause reconciliation discrepancies (2026-09-15 lines 142–146 and 2026-12-27 lines 143–147). The 2026-12-27 guide adds that a portal refund leaves the payment SettledExternally and that Adyen receives no status update for external refunds (line 149).
>
> The 2026-10-24 summary overstated the marketplace’s duty by saying it must map, review and defend disputes. Adyen cannot identify the seller when PayPal reports a dispute. The marketplace must implement its own dispute-management logic and may review and defend disputes for sellers. Neither guide requires defending every dispute. The displayed deadline applies to responding. Failure to respond in time loses the dispute in the shopper’s favor (2026-09-15 lines 136–140 and 2026-12-27 lines 137–141).
>
> The 2026-10-24 summary also omitted the prohibition on personal email for the live PayPal business account and incorrectly attributed the generic company email recommendation to receipt visibility. Both guides strongly recommend a generic company address to avoid having to configure a new business account if a personal address falls out of use. Separately, PayPal shows the business account email address on shopper receipts (2026-09-15 line 117 and 2026-12-27 line 118).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen guide describes how a **marketplace operator** sets up PayPal to let its marketplace users accept online PayPal payments. It requires a marketplace in the modern Adyen for Platforms integration and expressly excludes Classic Platforms. The page describes PayPal and Adyen account setup, permissions, integration, testing and live preparation; it does not document onboarding each seller, prove current regional eligibility or confirm a payment outcome. [[adyen]] [[adyen-platforms]]

### Key takeaways · 2026-09-15

- For testing, create a PayPal developer account and associated **business** and **personal** sandbox accounts to simulate merchant and shopper roles. The marketplace account is a separate PayPal account: coordinate with the Adyen contact for its details and referral URL, then use that URL to give Adyen permission to access it. Adyen configures PayPal in Customer Area after that access step; a configuration notification precedes the marketplace's payment integration. No account creation or permission grant was performed by this source ingest.
- The marketplace integration includes split-payment data and the `paypalRisk` fields specified by its PayPal account manager, with Web Drop-in or Web Components as linked implementation routes. The page does not specify a single universal risk-field set or prove that a split, capture or settlement occurred.
- The captured page lists EU-registered marketplace PayPal **settlement** currencies as AUD, CAD, CHF, CZK, DKK, EUR, GBP, HKD, JPY, NOK, NZD, PLN, SEK, SGD and USD. It labels settlement-currency support for Australia, New Zealand, UK and US marketplaces as "Coming soon"; that dated statement does not establish present support or exclusion. It does not state that any listed currency is available for every merchant or payment.
- Sandbox testing uses the business account as merchant and personal account as shopper; test payment status can be inspected in Adyen Customer Area. Live operation separately requires live PayPal business and marketplace accounts, a repeated marketplace referral/Adyen-access step, and Adyen configuration in **live** Customer Area. The source recommends a generic company email for the live business account because that address appears on PayPal shopper receipts. Sandbox status and live setup instructions are not live authorization, capture, settlement or payout proof.
- For disputes, PayPal tells Adyen of a disputed payment but Adyen does not know which marketplace seller it belongs to; the marketplace must map, review and defend disputes for sellers using its own business logic, with a limited response period. Refunds must go through Adyen's live Customer Area or API; the page explicitly warns that issuing them in the PayPal portal causes reconciliation discrepancies.

### Detail locators · 2026-09-15

- Four-stage setup outline, current Platforms prerequisite, Classic exclusion and dated EU/other-region settlement-currency scope: raw lines 19–53.
- Developer and sandbox account roles: raw lines 55–68. Marketplace account/referral/permission sequence: raw lines 70–78. Adyen configuration before integration, splits, risk fields, and Web implementation routes: raw lines 80–97.
- Sandbox testing/status and distinct live business/marketplace account setup: raw lines 99–127. Seller-dispute ownership and response limit: raw lines 129–140. Adyen-only refund route and PayPal-portal warning: raw lines 142–146.

### Related · 2026-09-15

- [[adyen-platforms]] — modern Platforms and marketplace context.
- [[adyen-online-payments]] — Web PayPal integration context.
- [[source-adyen-docs-payment-methods-paypal]] — wallet overview and channel routes; do not infer these setup steps establish payment-method enablement.

## Raw Sources

- [[raw/adyen/docs/payment-methods/paypal/setup-paypal-marketplaces/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/paypal/setup-paypal-marketplaces/2026-09-15|PayPal marketplace setup guide, captured 2026-09-15]]

---
title: "Adyen DANA overview"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/dana"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/dana/2026-12-27.md"
  - "adyen/docs/payment-methods/dana/2026-09-15.md"
tags: [adyen, dana, indonesia, wallets, online-payments]
---

## Overview

Adyen’s December 27, 2026 overview describes DANA as an Indonesian digital wallet for online payments. Users register with a mobile number and six-digit PIN and can fund their wallet by bank transfer or cash deposit at a participating store (lines 15–23).

## Key takeaways

After selecting DANA, shoppers log in on the DANA website with their mobile number, authenticate with their PIN and confirm the payment. DANA displays the result before redirecting them back to the merchant’s website or app. The return alone does not establish authorization or settlement (lines 27–33).

The redirect page times out after five minutes by default. The guide describes no explicit shopper cancellation or resulting payment status (line 35).

The ID/IDR redirect matrix marks recurring payments, refunds, partial refunds and multiple partial refunds as supported. It marks separate, partial and multiple partial captures and chargebacks as unsupported (lines 37–39). DANA does not appear for amounts below 300 IDR. Meeting the minimum alone does not guarantee availability (line 41).

Integration routes cover prebuilt Web, iOS, Android, React Native and Flutter interfaces, API-only custom interfaces for websites, iOS and Android, and Pay by Link (lines 43–85).

> [!info] Documentation changes
> On 2026-09-15, the integration list included Pay by Link and an In-person payments link (lines 81–91). On 2026-12-27, it ends with Pay by Link before See also (lines 81–89). The missing link does not establish that Adyen withdrew in-person DANA support. Both captures retain the same online integration choices (lines 43–85 in each), shopper journey, five-minute default redirect-page timeout, ID/IDR capability matrix and 300 IDR minimum (lines 23–41 in each). Neither overview resolves the country and currency discrepancy previously reported for the separate September API-only guide.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] overview describes DANA as an Indonesian digital wallet and summarizes its shopper redirect, country/currency matrix, amount floor and integration routes. See [[adyen-online-payments]]. It is a 2026-09-15 documentation snapshot, not evidence of current merchant enablement, a particular transaction result or settlement. See raw lines 15–91.

### Key takeaways · 2026-09-15

- The page says a shopper signs up for DANA with a mobile number and six-digit PIN and may fund the DANA account by bank transfer or cash deposit. In the described checkout journey the shopper selects DANA, is redirected to the DANA website, logs in with a mobile number, authenticates using the PIN, confirms, sees a result on DANA, and is redirected back to the merchant website/app. These are shopper/provider steps; this overview does not state that the redirect back alone proves final merchant-side authorization or settlement. See raw lines 23–33.
- The redirect page is valid for **five minutes by default** after the shopper is sent to DANA, then times out. This is the page lifetime, not a universal payment-finalization time or a retry guarantee. See raw line 35.
- The matrix labels DANA `Wallets` with `redirect` flow, country **ID** and currency **IDR**. It marks recurring, refunds, partial refunds and multiple partial refunds available; separate captures, partial captures, multiple partial captures and chargebacks unavailable in this snapshot. The recurring mark is a capability pointer, not a token/consent procedure; the refund marks are not evidence that a specific refund executed. See raw lines 37–39.

> [!warning] Contradiction
> This overview's country/currency matrix says **ID/IDR** (its raw line 39), but the linked [[source-adyen-docs-payment-methods-dana-api-only|DANA API-only guide]] says **IN/INR** in its `/paymentMethods` parameter table (that guide's raw lines 50–51) while its immediately following example uses **ID/IDR** (lines 65–70). The overview's 300-IDR minimum (raw line 41) aligns with the example, but does not resolve the table or establish discovery behavior. Treat country/currency values and merchant eligibility as unresolved across these 2026-09-15 snapshots; verify the intended request requirements before implementation.
- DANA must be at least **300 IDR**; below that amount, the page says the method does **not appear** as available. The condition is about method presentation, not proof that an amount at or above the floor guarantees eligibility, approval or payment success. See raw line 41.
- The page routes to Web, iOS, Android, React Native, Flutter and API-only implementations, plus Pay by Link and in-person references. These are navigation, not child SDK/API version requirements, redirect/callback/webhook mechanics or current support confirmation. See raw lines 43–91.

### Detail locators · 2026-09-15

- **Wallet context and shopper redirect/PIN journey:** raw lines 23–33.
- **Default redirect page expiry:** raw line 35.
- **Country/currency and capability matrix:** raw lines 37–39.
- **300-IDR method-display floor:** raw line 41.
- **Channel and integration-child routes:** raw lines 43–91.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-tokenization]]

### Related raw API references · 2026-09-15

- [[raw/adyen/docs/payment-methods/dana/web/2026-09-15|DANA Web chooser]] — linked channel route; child behavior separate.
- [[raw/adyen/docs/payment-methods/dana/ios/2026-09-15|DANA iOS chooser]] — linked channel route; child behavior separate.
- [[raw/adyen/docs/payment-methods/dana/android/2026-09-15|DANA Android chooser]] — linked channel route; child behavior separate.
- [[raw/adyen/docs/payment-methods/dana/api-only/2026-09-15|DANA API-only guide]] — linked merchant-built-UI route; request and outcome details separate.

## Raw Sources

- [[raw/adyen/docs/payment-methods/dana/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/dana/2026-09-15|DANA overview — captured 2026-09-15]]

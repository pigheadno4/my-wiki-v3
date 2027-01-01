---
title: "Adyen iDEAL | Wero API-only integration"
type: source
date_ingested: 2026-10-26
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/ideal/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/ideal/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/ideal/api-only/2026-09-15.md"
tags: [adyen, ideal, wero, api-only, online-payments, sepa-direct-debit]
---

## Overview

The December 27, 2026 guide covers adding iDEAL | Wero to an existing API-only Advanced flow with redirect handling and Customer Area setup. It retains the January 29–March 31, 2026 checkout name and logo change window. The example response still names the method iDEAL (lines 17–38, 353–364).

## Key takeaways

Request availability with countryCode NL, amount.currency EUR and amount.value. For /payments, use paymentMethod.type ideal and a returnUrl of at most 1024 characters. Redirect to action.url. On return, POST the URL-decoded details.redirectResult to /payments/details and present resultCode (lines 53–82, 366–414).

Recurring payments use SEPA Direct Debit. Creation examples already contain a stored ID. The recurring.token.created webhook supplies the ID for subsequent shopper-absent Subscription or UnscheduledCardOnFile payments. Received confirms receipt only. Track success through webhooks (lines 416–453, 807–840, 1186–1213, 2043–2048).

For a preferred bank, enable webhook bank details, save the BIC after an Authorised iDEAL | Wero webhook and display the bank. Send its BIC as paymentMethod.issuer unless the shopper chooses another bank. Partners may change (lines 2050–2109).

TEST is unreliable. Adyen recommends live penny tests after live Customer Area setup (lines 2111–2149).

> [!info] Documentation changes
> The 2026-09-15 SEPA subscription token creation example for Checkout v72 curl supplied sepa.ownerName and sepa.ibanNumber. Go v21.0.0 already supplied StoredPaymentMethodId with US and USD (lines 154–180, 352–387). On 2026-12-27, curl and the SDK creation examples use paymentMethod.storedPaymentMethodId, including Go with NL and EUR (lines 427–453, 482–494, 656–691, 718–726, 751–759, 786–800). Both guides instruct merchants to use standard tokenization parameters and obtain the subsequent-payment ID from recurring.token.created. The revised examples leave the origin of the creation request's ID unexplained and establish no new prerequisite for first-time storage (2026-09-15 lines 154, 504–535, 853–878 and 2026-12-27 lines 427, 807–838, 1186–1211). December adds availability SDK examples that omit amount.value or place value outside amount, while the table and curl retain amount.value (2026-09-15 lines 53–77 and 2026-12-27 lines 55–81, 107–113, 285–292, 310–317). December also labels additional examples Latest version and Earlier versions. Both curl blocks still use v68 and Subscription, as September's additional curl example did. The dedicated v72 unscheduled example still uses UnscheduledCardOnFile (2026-09-15 lines 853–878, 1196–1216 and 2026-12-27 lines 1186–1212, 1559–1581, 1928–1950).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 iDEAL | Wero page describes method-specific additions to an existing API-only Advanced-flow integration. It covers co-branding, availability lookup, redirect completion, SEPA Direct Debit-based recurring payments, a stored preferred-bank route, and TEST/live guidance. See [[adyen]], [[adyen-online-payments]], and [[adyen-tokenization]].

### Key takeaways · 2026-09-15

- The page says iDEAL is evolving into Wero and sets a **January 29–March 31, 2026** window for API-only merchants to change the displayed name to **iDEAL | Wero** and the logo to the co-branded logo. This is a dated instruction in the snapshot, not proof of current branding or completion. Its later sample `/paymentMethods` response still names the method `iDEAL` with type `ideal`; preserve that example/prose mismatch instead of assuming the response label has been updated.
- The page requires an existing API-only integration, redirect handling for `action.type: redirect`, and iDEAL | Wero added in Customer Area. To request its availability, it specifies `/paymentMethods` with `countryCode: NL`, `amount.currency: EUR`, and an amount value. These are the page's request conditions, not a complete account-eligibility guarantee.
- Its additional `/payments` parameters are `paymentMethod.type: ideal` and a `returnUrl` of at most 1024 characters. Redirect the shopper to `action.url`; after return, send URL-decoded `redirectResult` in `/payments/details` and use `resultCode` for shopper presentation. The `Authorised` details response is an example, not a guaranteed outcome. The page recommends SFSafariViewController or Chrome Custom Tabs over WebView for an in-app GET redirect and strongly recommends the device default browser for mobile integrations; those are recommendations with their stated scope.
- Recurring payments described here use **SEPA Direct Debit** tokens, not an iDEAL `ideal` token. The page says standard SEPA tokenization parameters need no extra SEPA-specific fields, then identifies `storedPaymentMethodId` in a `recurring.token.created` webhook. It restricts tokenised payments to shopper-not-present `Subscription` or `UnscheduledCardOnFile` scenarios. Subsequent requests use `sepadirectdebit`, the stored ID, shopper reference and `ContAuth`; a `Received` response only confirms receipt, with webhooks used to track payment success. The language samples vary in fields, amount/country, processing model and library version; follow the prose and relevant versioned API guide rather than treating all samples as one validated request.
- For a preferred bank, the page says to enable bank-account details on the webhook, store the BIC from an **Authorised** iDEAL | Wero webhook, display that bank, and send it as `paymentMethod.issuer` in a later `ideal` payment. Omit `issuer` if the shopper chooses another bank. Its BIC partner list may change, so the captured list is not current bank eligibility.
- The page calls the iDEAL | Wero TEST environment unreliable and recommends live penny tests. Live acceptance requires adding the method in live Customer Area; the live test path uses a live issuer account, shopper QR/bank selection and authorization, then Customer Area status checking. When TEST is available, `TESTNL2A` offers documented success, cancellation, expiration and failure simulations; expiration may yield `Pending` or `Received`, so it is not final success. The page's high-level four-step outline says to fulfill after the payment request, but the later redirect/details and webhook sections make that outline insufficient as payment-success evidence.

### Detail locators · 2026-09-15

- Dated co-branding, API-only prerequisites, four-step outline, and `/paymentMethods` NL/EUR request and response-name discrepancy: raw lines 15-91.
- `/payments` fields, redirect, mobile recommendations, `/payments/details`, and example result: raw lines 93-142.
- SEPA recurring overview, token-creation prose and examples, and token-created webhook: raw lines 143-504.
- Shopper-not-present restriction and subscription/unscheduled token-payment examples: raw lines 506-1399.
- Preferred-bank BIC webhook route, `issuer`, and changeable bank list: raw lines 1401-1460.
- Unreliable TEST environment, live gating, penny tests, and conditional `TESTNL2A` simulations: raw lines 1462-1500.

## Raw Sources

- [[raw/adyen/docs/payment-methods/ideal/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/ideal/api-only/2026-09-15|iDEAL | Wero API-only (2026-09-15 snapshot)]]

---
title: "Adyen SEPA Direct Debit Android Component"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/sepa-direct-debit/android-component"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/sepa-direct-debit/android-component/2026-12-27.md"
  - "adyen/docs/payment-methods/sepa-direct-debit/android-component/2026-09-15.md"
tags: [adyen, sepa-direct-debit, android, components, recurring]
---

## Overview

The 2026-12-27 guide adds SEPA Direct Debit to existing Android Components integrations. Both flows require Customer Area setup and use SepaComponent. Sessions requires Checkout API v68 or later and no extra SEPA parameters for ordinary session creation. Advanced requires handling direct actions (lines 17–43, 45–143, 1270–1380).

## Key takeaways

Advanced /payments requests using bank account details require paymentMethod.sepa.ownerName and an unencrypted paymentMethod.sepa.ibanNumber. Supply all five billing address fields for IBANs from the listed non-EEA SEPA countries and territories. Some initial payment and token creation examples omit required account fields. Those omissions do not establish optionality (lines 1384–1457, 1775–1846).

Adyen strongly recommends explicit shopper permission for recurring charges and transparency about schedules and amounts. Create tokens using standard /sessions or /payments parameters. The recurring.token.created webhook supplies storedPaymentMethodId. Subsequent Subscription and UnscheduledCardOnFile payments require an absent shopper and /payments. Use standard tokenization parameters without additional SEPA fields. Examples use storedPaymentMethodId in place of bank account details (lines 149–177, 504–537, 2276–2307, 2653–2680).

The guide provides three test accounts. Live acceptance requires a separate request in the live Customer Area (lines 1256–1268, 3026–3038).

> [!warning] Contradiction
> The 2026-09-15 Android Component Advanced flow capture section said SEPA Direct Debit authorizations did not expire and allowed capture at any time after authorization (lines 1253–1262). The corresponding 2026-12-27 section says authorizations expire after 60 days and directs merchants to capture before expiry (lines 1756–1765). The earlier open-ended guidance is historical. Neither snapshot establishes the operational effective date or how the change applies to existing authorizations.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 guide adds SEPA Direct Debit to an existing Android Components integration. It separates Sessions and Advanced server-side flows; its instructions and code examples are integration guidance, not proof that a debit has settled. See [[adyen]] and [[adyen-android-sdk]].

### Key takeaways · 2026-09-15

- Sessions flow requires an existing Android Components Sessions integration, Checkout API v68 or later, and SEPA Direct Debit added in Customer Area. A base `/sessions` request needs no SEPA-specific parameters. Import the `sepa` module (and `components-compose` for Compose), then create `SepaComponent`; the submit-button visibility setting is optional and defaults to visible. The Compose example requires a new unique key for each screen or payment session (raw lines 25-41, 43-141).
- Advanced flow requires an existing Android Components Advanced integration and handling of `action.type: direct` (raw lines 1093-1101). For `/payments`, the page marks `paymentMethod.sepa.ownerName` and `paymentMethod.sepa.ibanNumber` required and says not to encrypt the IBAN. It requires street, house number/name, postal code, city and country for an IBAN from its listed non-EEA SEPA countries or territories. Some language-specific initial-token examples omit the prose-required account fields, so those snippets do not establish that the fields are optional (raw lines 1205-1217, 1280-1616).
- The Advanced example labels a `resultCode: Received` response a successful payment; the example alone does not establish final debit or settlement (raw lines 1221-1250). Where automatic capture is not used, the merchant must configure delayed automatic capture or call `/payments/{paymentPspReference}/captures`. This page says SEPA authorizations do not expire and says to contact Support to enable multiple partial captures (raw lines 1253-1262).
- SEPA tokenization is documented for `Subscription` and `UnscheduledCardOnFile`. Adyen strongly recommends explicit shopper permission for future recurring charges and transparency about schedule and amount to reduce chargeback risk. Standard tokenization fields apply for initial `/sessions` or `/payments`; `recurring.token.created` supplies `storedPaymentMethodId`. Later token payments use `/payments` with that ID, `shopperReference`, `shopperInteraction: ContAuth`, and the applicable recurring model, only when the shopper is absent (raw lines 143-153, 157-177, 387-420, 1264-1280, 1623-1649, 1976-1996).
- The page provides three test account-name/IBAN fixtures and says test status is visible in test Customer Area. Accepting live SEPA Direct Debit requires a separate request in live Customer Area; TEST snippets or fixtures do not establish live enablement (raw lines 2313-2325).

### Detail locators · 2026-09-15

- Sessions setup, module/configuration, and Component examples: raw lines 25-141.
- Sessions recurring token and later subscription/UCOF examples: raw lines 143-1091.
- Advanced setup, account fields, conditional billing address, response and capture: raw lines 1093-1262.
- Advanced recurring token examples, webhook and later token payments: raw lines 1264-2311.
- Test fixtures and live request: raw lines 2313-2325.

## Raw Sources

- [[raw/adyen/docs/payment-methods/sepa-direct-debit/android-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/sepa-direct-debit/android-component/2026-09-15|SEPA Direct Debit Android Component (2026-09-15 snapshot)]]

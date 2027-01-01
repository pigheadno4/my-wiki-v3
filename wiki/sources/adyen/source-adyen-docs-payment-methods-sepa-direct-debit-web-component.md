---
title: "Adyen SEPA Direct Debit Web Component"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/sepa-direct-debit/web-component"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/sepa-direct-debit/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/sepa-direct-debit/web-component/2026-09-15.md"
tags: [adyen, sepa-direct-debit, web-components, sessions, advanced-flow, tokenization]
---

## Overview

The 2026-12-27 guide adds SEPA Direct Debit to existing Sessions or Advanced Web Components integrations. Both require Customer Area setup and use the SepaDirectDebit Component. Sessions requires Checkout API v68 or later and needs no extra SEPA parameters for ordinary session creation or Component configuration (lines 17–77, 1204–1240).

## Key takeaways

Advanced requires handling the direct action. The /payments table requires the account holder’s name and unencrypted IBAN, plus a billing address for listed non-EEA SEPA IBANs. Several SDK examples omit both bank fields. The curl example lacks a continuation after -X POST. The example result Received does not establish authorization or settlement (lines 1211, 1244–1280, 1309–1317, 1450–1460, 1606–1614).

Both flows strongly recommend explicit shopper permission for recurring payments. Advanced token examples omit a storage flag despite instructions to use standard tokenization parameters. When a token is created, recurring.token.created supplies storedPaymentMethodId. Subsequent token payments use /payments only for shopper-absent Subscription or UnscheduledCardOnFile transactions (lines 81–113, 438–471, 817–844, 1629–1666, 2016–2041, 2136–2167, 2513–2540).

Test data and the separate live Customer Area request appear at lines 1190–1202 and 2886–2898.

> [!warning] Contradiction
> The 2026-09-15 Advanced Web Component capture section said SEPA Direct Debit authorizations never expired and allowed capture any time after authorization (lines 1006–1015). The 2026-12-27 equivalent says authorizations expire after 60 days and merchants must capture before expiry (lines 1616–1625). The earlier unlimited capture instruction is historical. Neither capture establishes when the change took effect or how it applies to existing authorizations.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured Adyen guide adds SEPA Direct Debit to an existing Web Components integration, separately for Sessions and Advanced server-side flows. It is a method-specific add-on, not a complete integration, proof of current merchant eligibility, mandate validity or successful collection. See [[adyen]], [[adyen-online-payments]], [[adyen-tokenization]] and the method overview [[source-adyen-docs-payment-methods-sepa-direct-debit]] for mandate, pre-debit notification, chargeback and refund conditions.

### Key takeaways · 2026-09-15

- Sessions requires an existing Web Components Sessions integration, Checkout API v68 or later, and the payment method added in Customer Area. The ordinary `/sessions` payment needs no additional SEPA-specific request or Component configuration parameters. Import `SepaDirectDebit` from `@adyen/adyen-web` and mount that Component. The no-additional-fields statement applies to the ordinary Sessions payment, not to optional token creation.
- Advanced requires an existing Web Components Advanced integration, setup in Customer Area, and handling for the guide's additional `action.type: direct` action. Its `/payments` request lists `paymentMethod.sepa.ownerName` and `paymentMethod.sepa.ibanNumber` as required; the guide says not to encrypt the IBAN value. Billing-address fields are required when the IBAN belongs to the listed non-EEA SEPA countries or territories. The example uses Checkout API v72 and shows `resultCode: Received`; that example is not evidence of final authorization, capture, settlement or cleared funds. Its curl command omits a line continuation after `-X POST`, so the following `-d` is not in the same shell command as printed.
- If automatic capture is not used, the guide calls for delayed automatic or manual capture; it says SEPA authorizations do not expire and multiple partial captures need Support enablement. These are capture instructions after authorization, not a substitute for a SEPA mandate or debit notification.
- Both flows describe tokenization for Subscription and UnscheduledCardOnFile. Adyen strongly recommends asking explicit shopper permission for future recurring payments; this is advice in this guide, distinct from the mandate acceptance required by the method overview. The Advanced examples headed as creating a SEPA token do not show `storePaymentMethod` or `storePaymentMethodMode`, despite nearby prose calling for standard tokenization parameters; those examples alone do not establish token creation. When a token is created, `recurring.token.created` delivers `storedPaymentMethodId`. Later shopper-absent payments use `/payments` with the stored method, shopper reference, `shopperInteraction: ContAuth` and the matching recurring model; the Sessions flow also uses `/payments` for these later payments. Do not infer payment success merely from sending the sample request.
- The guide provides test names and IBANs and points to the test Customer Area payment list. For live acceptance it directs merchants to submit a request for SEPA Direct Debit in the live Customer Area. The snapshot and examples do not establish account approval or live readiness.

### Detail locators · 2026-09-15

- Sessions prerequisites, ordinary no-extra-parameter/configuration statements and Component import/mount: pinned raw lines 25–75.
- Sessions tokenization scope, permission advice, `/sessions` v71 sample and later webhook `/payments` route: pinned raw lines 77–111 and 286–319; UnscheduledCardOnFile sample: lines 599–627.
- Advanced prerequisites, direct action, payment fields, conditional billing address, unencrypted IBAN instruction and v72 sample `Received` response: pinned raw lines 920–1004; curl line-continuation omission: lines 974–994, especially 979–980.
- Advanced capture choices, no-expiry statement and multiple-partial-capture enablement: pinned raw lines 1006–1015. Advanced token prose and examples without a storage flag: lines 1017–1027 and 1029–1374; conditional token webhook and shopper-absent reuse: lines 1376–1407; unscheduled sample: lines 1687–1715.
- Test data and live request: pinned raw lines 906–918 and 1994–2006. Method-overview mandate, active acceptance and pre-debit-notice conditions: [[source-adyen-docs-payment-methods-sepa-direct-debit]].

### Related · 2026-09-15

- [[adyen-online-payments]] — main provider integration concept
- [[adyen-tokenization]] — recurring-token concept
- [[source-adyen-docs-payment-methods-sepa-direct-debit]] — method-level mandate, notification and funds-risk authority

## Raw Sources

- [[raw/adyen/docs/payment-methods/sepa-direct-debit/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/sepa-direct-debit/web-component/2026-09-15|SEPA Direct Debit Web Component, 2026-09-15]]

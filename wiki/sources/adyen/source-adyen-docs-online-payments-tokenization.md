---
title: "Adyen Tokenization"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/tokenization"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/online-payments/tokenization/2026-12-27.md"
  - "adyen/docs/online-payments/tokenization/2026-09-15.md"
tags: [adyen, tokenization, recurring-payments, stored-payment-methods, pci-dss]
---

## Overview

The 2026-12-27 guide describes Tokenize as an Adyen Uplift module. With shopper consent, Adyen stores payment details in the Adyen Vault. Merchants use a token representing those details for later payments, which can reduce PCI DSS scope (lines 26–35).

## Key takeaways

Sessions creates a secure session for Adyen’s client-side components and is described as qualifying for SAQ A. Advanced requires the merchant to manage data flow and state (lines 37–43).

Both flows support token creation for all three recurring payment types. Returning shoppers can use saved details for one-click payments, but merchants cannot use an Adyen-stored token for one-click payments with Apple Pay, Google Pay or Samsung Pay. Merchants initiate subscriptions at regular intervals and non-fixed schedule payments at irregular intervals. Advanced supports both. Merchants using Sessions must also call /payments to make token payments when the shopper is absent (lines 49–60). Check recurring support by payment method (lines 62–66).

Merchants must store each token with a reference unique to the shopper. Both are limited to one merchant account by default. Companies with multiple merchant accounts can ask Adyen Support to enable Token Groups for sharing (lines 68–72).

Adyen recommends tokens for merchants without full PCI DSS compliance. Collecting raw card data requires full compliance (lines 74–80).

> [!info] Documentation changes
> On 2026-09-15, line 49 described returning shoppers using saved details for one-click checkout without naming wallet exceptions. On 2026-12-27, line 49 explicitly prohibits using a token stored with Adyen for one-click payments with Apple Pay, Google Pay or Samsung Pay. The general one-click support shown for both flows in both captures (2026-09-15 and 2026-12-27, lines 55–58) remains subject to that payment-method restriction in December. Both captures retain the Sessions requirement to use /payments to make token payments when the shopper is absent and the same payment-method support guidance (2026-09-15 and 2026-12-27, lines 53–66). September’s silence does not establish prior wallet support or when the restriction took effect.

## Related

- [[adyen]] · [[adyen-tokenization]] · [[recurring-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide introduces tokenization for recurring payments. The 2026-09-15 snapshot calls Tokenize an Adyen Uplift module. With shopper consent, Adyen stores payment details in the Adyen Vault and the merchant later pays with a token representing those details. The page presents tokenization as a way to reduce exposure to sensitive payment data and PCI DSS scope; it does not establish current product packaging, merchant eligibility, enablement, or successful payment execution.

### Key takeaways · 2026-09-15

- Adyen documents two server-side implementation routes. Sessions creates a secure session for client-side components and is described as qualifying for SAQ A; Advanced gives the merchant more checkout control but requires the merchant to manage data flow and state.
- The documented recurring types are shopper-present one-click payments, regular merchant-initiated subscriptions, and automatic top-ups or other non-fixed schedule contracts. With Sessions, shopper-not-present token payments such as subscriptions still require a separate `/payments` call.
- Every stored token must be associated with a shopper reference that is unique to that shopper. Shopper references and tokens are merchant-account-scoped by default; sharing them across merchant accounts requires the separately enabled Token Groups feature.
- The guide says collecting raw card data requires full PCI DSS compliance. Using tokens can reduce PCI scope, but the snapshot is not a substitute for a merchant's current compliance assessment.
- The page routes readers to payment-method-specific recurring support and to separate guides for network tokens, Account Updater, forwarding stored details, creating tokens, and making token payments. Those linked pages were not read for this entry and provide navigation rather than evidence for their detailed behavior.

### Material qualifications · 2026-09-15

- Shopper consent is a condition for saving payment details.
- Creating a token and making a later payment are distinct actions; Sessions alone is not documented as executing shopper-not-present subscription or unscheduled payments.
- Token Groups is not the default scope and requires Support to enable it.
- This is a 2026-09-15 documentation snapshot. Product packaging, supported payment methods, account eligibility, compliance status, and runtime outcomes require current, merchant-specific verification.

### Detail locators · 2026-09-15

- Definition, shopper consent, Vault storage, token use, the snapshot's Adyen Uplift module classification, and PCI-scope purpose: opening paragraphs, raw lines 26-35.
- Sessions and Advanced server-side flow boundaries: `## Implementation options`, raw lines 37-43.
- One-click, subscription, and non-fixed schedule types plus the Sessions `/payments` qualification: `## Recurring payment types`, raw lines 45-60.
- Payment-method support navigation: `## Supported payment methods`, raw lines 62-66.
- Unique shopper reference, default merchant-account scope, and Token Groups enablement: `## Shopper reference management`, raw lines 68-72.
- Encryption and raw-card PCI DSS boundary: `## Security and compliance`, raw lines 74-80.
- Network tokenization, Account Updater, and Forward navigation: `## Enhance your tokenization implementation`, raw lines 82-106.
- Create-token and make-token-payment navigation: `## Next steps`, raw lines 108-120.

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-tokenization]]
- Cross-cutting concept: [[recurring-payments]]

## Raw Sources

- [[raw/adyen/docs/online-payments/tokenization/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/tokenization/2026-09-15|Adyen Tokenization documentation snapshot]] - complete collected guide covering definition, implementation routes, recurring types, shopper-reference scope, security boundaries, enhancement navigation, and next steps

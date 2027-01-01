---
title: "Adyen Online Payments Surcharge"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/surcharge"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/surcharge/2026-12-27.md"
  - "adyen/docs/online-payments/surcharge/2026-09-15.md"
tags: [adyen, online-payments, surcharge, cards, compliance]
---

## Overview

Adyen’s December 27, 2026 guide covers API-only online card surcharges using raw, encrypted or stored card details. It lists Canada, Europe, Great Britain, New Zealand and the United States. Australia’s main card networks no longer permit card surcharges. Merchants need an API key, the Checkout webservice role and Standard webhooks. The API tokenise payment details role is required only when sending storedPaymentMethodId to retrieve card details (lines 27–36).

## Key takeaways

Merchants must validate compliance and display signage identifying affected methods and costs. Adyen does not automate global enforcement. The guide excludes EEA-issued consumer cards used in the EEA and debit-card payments in the US (lines 38–44).

The merchant server requests card characteristics from POST /cardDetails to determine eligibility and calculate the surcharge. Raw card collection requires full PCI compliance. For stored-card one-click payments, reuse the selected token and card owner’s original shopperReference. Send the encrypted CVC unless skipCvcForOneClick is enabled. Never store the CVC (lines 48–105, 114–143, 389–445, 457–467).

Show the fee before payment. Send surcharge.value and include it in amount.value in POST /payments. The fee cannot exceed the disclosed amount or apply to authorization adjustments or overcaptures. When requesting capture or refund of a surcharged transaction, pass the full amount including the fee (lines 34, 447–475, 984).

> [!info] Documentation changes
> The 2026-09-15 guide described an API-only pilot for raw or encrypted cards and directed merchants to contact Adyen to participate (lines 25–30, 44–50). The 2026-12-27 guide lists Canada, Europe, Great Britain, New Zealand and the United States and says Australia’s main card networks no longer allow card surcharges. It adds shopper-selected stored-card one-click payments alongside raw and encrypted cards (lines 27–34, 48–105). The September pilot description is historical. December’s omission of that label establishes neither when restrictions ended nor whether a particular merchant account is enabled.
>
> The December flow adds a conditional credential role for token-based card lookup, requires the original shopper reference and specifies one-click payment fields and a conditional encrypted CVC. Storing the CVC is prohibited (2026-09-15 lines 54–67, 321–329, 2026-12-27 lines 30–31, 389–411, 457–467). September’s empty Reporting section now recommends adding Surcharge Amount to the Payment Accounting Report and Settlement Detail Report (2026-09-15 lines 379–383, 2026-12-27 lines 994–1003).
>
> Both guides retain merchant compliance checks, the EEA consumer-card and US debit-card exclusions, disclosure requirements, surcharge limits, payment arithmetic and optional surcharge additional data. Both require the full surcharge-inclusive amount when requesting capture or refund of a surcharged transaction (2026-09-15 lines 30–50, 319–329, 362–377, 2026-12-27 lines 34–56, 445–475, 977–992).

## Related

- [[adyen]] · [[adyen-surcharging]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide describes a pilot feature for adding a card-payment surcharge in an API-only online-payments integration. The documented flow has the merchant retrieve card characteristics through `/cardDetails`, decide whether a surcharge is permitted and calculate it, disclose it to the shopper, and submit it in the `/payments` request.

### Key takeaways · 2026-09-15

- The snapshot requires an API-only card integration using raw or encrypted card data, an API credential with the Checkout webservice role, and Standard webhooks. It labels the feature as a pilot with possible restrictions and directs merchants to contact Adyen to participate.
- The merchant server calls `/cardDetails`; the response can include card brand, funding source, consumer-versus-commercial status, and issuing country. The merchant implements the eligibility and calculation logic rather than relying on Adyen for global compliance enforcement.
- The surcharge must be shown to the shopper before payment. The `/payments` request carries the surcharge in `surcharge.value`, while `amount.value` is the original transaction amount plus the surcharge.
- For a capture or refund of a surcharged transaction, the guide says to pass the full amount including the surcharge. Receiving the surcharge amount in `/payments` additional data or the `AUTHORISATION` webhook is an optional Customer Area configuration.

### Material qualifications and warnings · 2026-09-15

- Surcharging remains subject to legal, regulatory, local, and card-scheme requirements. The snapshot says schemes require signage that identifies the payment methods subject to surcharges and related costs, such as the surcharge percentage. The page also gives jurisdiction-specific examples: no surcharge on an EEA-issued consumer card in the EEA, and no surcharge on US debit-card payments. These are statements in a 2026-09-15 documentation snapshot, not an exhaustive or current legal determination; the page recommends checking current scheme rules and consulting legal counsel.
- Adyen does not provide automated global compliance enforcement for this feature. Merchant logic and configuration must account for the applicable payment method and jurisdiction.
- The guide says surcharges cannot be applied to authorization adjustments or overcaptures, and the surcharge cannot exceed the amount disclosed at purchase.
- Collecting raw card data requires full PCI compliance. The guide's request and SDK examples are version-qualified examples, not proof of current account eligibility, production enablement, API behavior, transaction success, or a compliant surcharge decision.

### Detail locators · 2026-09-15

- API-only integration, credential, webhook, pilot, adjustment/overcapture, disclosure-cap, compliance setup, and legal-advisor and latest-scheme-rule recommendations: `## Requirements`, raw lines 21-32.
- Scheme-signage disclosure of affected payment methods and related costs, EEA consumer-card and US debit-card examples, local-law boundary, and non-automated enforcement: `## Compliance`, raw lines 34-40.
- Five-step server and checkout sequence: `## How it works`, raw lines 42-50.
- Raw-versus-encrypted card-number inputs, full-PCI warning, request examples, and example SDK versions: `## Get card details`, raw lines 52-285.
- Card attributes used by merchant eligibility and calculation logic: `/cardDetails` response table and following instruction, raw lines 287-319.
- Payment request arithmetic and versioned example payload: `## Make a payment including the surcharge`, raw lines 321-360.
- Payment response fields, capture/refund amount handling, and optional surcharge additional data: raw lines 362-377.
- Test-card instruction and related compliance/in-person routes: `## Test and go live` and `## See also`, raw lines 381-389.

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-surcharging]]
- Online-payments architecture: [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/online-payments/surcharge/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/surcharge/2026-09-15|Adyen online-payments surcharge documentation snapshot]] - complete collected guide covering the pilot prerequisites, merchant decision flow, compliance boundaries, payment request, and capture/refund handling

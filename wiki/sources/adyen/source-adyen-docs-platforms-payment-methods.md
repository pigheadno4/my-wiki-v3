---
title: "Payment methods for Adyen for Platforms | Adyen Docs"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/payment-methods/2026-12-27.md"
  - "adyen/docs/platforms/payment-methods/2026-09-15.md"
tags: [adyen, platforms, payment-methods, ecommerce, point-of-sale]
---

## Overview

The December 27, 2026 Adyen for Platforms guide lists payment method types by ecommerce and point-of-sale channel. The platform must configure the methods its users can accept during onboarding, separately for each store. Users onboarded by invitation already have defaults configured. The platform can request additional methods through its Customer Area or the Management API, subject to each method’s restrictions (lines 19–29, 56, 68). A listing or request does not establish store activation or successful payment.

## Key takeaways

BLIK (blik) supports both channels. MB WAY (mbway) is ecommerce only. The platform cannot add MB WAY POS (mbway_pos) through the Management API but can retrieve it through that API once active in the Customer Area. PayTo (payto) is ecommerce only in AUD (lines 40, 55–56, 67).

Apple Pay and Google Pay require additional ecommerce parameters but no POS configuration. Cartes Bancaires requires a store in France and additional parameters. SEPA Direct Debit requires approval through an Adyen contact and is available only through the Management API (lines 37, 41, 47, 68).

The marked ecommerce entries exclude aggregated acquiring accounts for payment facilitators. The platform must create business lines and stores in its merchant account for users who want those methods (lines 39, 48, 51–53, 58, 71, 73, 80).

> [!warning] Contradiction
> Conflict in documented BLIK support. On 2026-09-15, line 40 marked blik for ecommerce only. On 2026-12-27, line 40 marks both ecommerce and POS. The September table listed only ecommerce mbway and went from Pay Now POS directly to SEPA Direct Debit (lines 55–56, 64–66). December retains ecommerce mbway, adds POS-only mbway_pos and lists ecommerce-only payto in AUD (lines 55–57, 65–68). The platform cannot add MB WAY POS through the Management API and can retrieve it through that API once active in the Customer Area (December line 56). These changes establish neither a launch date nor store activation. The column changed from payment method variant to payment method type (both line 29), while the December Cartes Bancaires note still uses variant (line 41). This does not establish an API migration. The 2026-10-18 wiki overview at line 14 incorrectly attributed additional requests to invited users. Both captures at lines 19–23 address the platform as requester. Invited users already have defaults, and configuration remains per store. The approval and Management API-only restrictions for SEPA Direct Debit remain in effect in the guide (September line 66, December line 68).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms page is a dated catalog of payment methods and variants that the platform documentation lists for ecommerce and/or point of sale. It says payment methods are configured per store: onboarding sets the methods users can accept, while users onboarded by invitation already have default methods and can request additional ones through Customer Area or Management API. A table entry indicates documented support for a channel, not current country/currency eligibility, merchant approval, store configuration, method activation, or a successful payment. [[adyen]] [[adyen-platforms]] [[adyen-payment-method-variants]]

### Key takeaways · 2026-09-15

- The pinned 2026-09-15 table lists method names, variants, ecommerce/POS indicators and method-specific notes. The indicators differ by variant and channel: for example, Pay Now (`paynow`) is listed for ecommerce and Pay Now POS (`paynow_pos`) for POS, both with SGD; WeChat Pay has separate `wechatpay` and `wechatpay_pos` rows. Use the exact raw row when checking a method rather than assuming a name is enabled on both channels.
- Notes qualify individual entries with additional Management API parameters, shopper-interaction settings, specified currencies, store geography, or approval through an Adyen contact. Examples include Cartes Bancaires only for a France-located store; Pay by Bank (Europe) with EUR/GBP and approval; ACH Direct Debit and SEPA Direct Debit requiring approval; and SEPA Direct Debit available only through Management API. These examples do not replace each method's own setup or regional requirements.
- A footnote on marked ecommerce methods says they do not support aggregated acquiring accounts for payment facilitators. For users who want to accept such a method, the page calls for business lines and stores in the merchant account. This is a conditional structural prerequisite, not evidence that any particular platform uses a payment-facilitator model or that the user's method is active.
- The page links onward to Management API and Customer Area request/manage guides. It does not itself state API credential roles, account-holder capability checks, request rate/quantity limits, activation timing or response status semantics; consult those operational guides and account state for a specific request.

### Detail locators · 2026-09-15

- Per-store onboarding/default/request routes: pinned raw lines 15–23 (introduction).
- Full method/variant and ecommerce/POS support table, including method-specific parameters, countries, currencies and approval: pinned raw lines 25–76 (`## Supported payment methods`).
- Payment-facilitator aggregated-acquiring restriction and business-line/store consequence for footnoted methods: pinned raw line 78.
- Management API and Customer Area management routes: pinned raw lines 80–88 (`## Next steps`).

### Related · 2026-09-15

- [[adyen-platforms]] — provider platform/store context.
- [[adyen-payment-method-variants]] — variant-code concept; a variant alone does not prove setup eligibility.
- [[source-adyen-docs-platforms-payment-methods-api]] — separate Management API request/manage guide for operational details.

## Raw Sources

- [[raw/adyen/docs/platforms/payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/payment-methods/2026-09-15|Adyen for Platforms payment-method catalog — 2026-09-15 snapshot]]

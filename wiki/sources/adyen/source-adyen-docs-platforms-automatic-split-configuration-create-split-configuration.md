---
title: "Adyen for Platforms automatic split-configuration creation"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/automatic-split-configuration/create-split-configuration"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/platforms/automatic-split-configuration/create-split-configuration/2026-12-27.md"
  - "adyen/docs/platforms/automatic-split-configuration/create-split-configuration/2026-09-15.md"
tags: [adyen, platforms, automatic-splits, balance-accounts, management-api]
---

## Overview

The 2026-12-27 Adyen for Platforms guide describes creating a conditional split profile and linking it to one or more stores, selecting a user balance account for each association. After successful store creation or update, Adyen evaluates transactions and applies the highest-priority matching rule. Without split instructions in either the profile or the Checkout or Terminal API payment request, Adyen books funds and fees to the platform’s liable balance account (lines 21–26, 42–48, 3075–3087).

## Key takeaways

The platform model, Support enablement and channel-specific roles are prerequisites. Create the first rule with the profile in Customer Area or through the Management API. The introduction gives an Onboarding on invite exception to the later API-only store-linking instructions (lines 25–38, 48–50, 3077–3085).

Rules cover sales channel, payment method or variant, funding source and currency. The API also lists card usage and region. Its table requires splitLogic.commission, yet the standalone DCC request and response omit it. Acceptance of a DCC-only rule remains unresolved (lines 68–80, 116–146, 1520–1539, 1552–1571).

Transaction fee instructions must use one aggregation level. Refund and chargeback fees have separate allocation fields. Stores processing multiple partial captures must not use deductAccordingToSplitRatio for refund allocation (lines 164–180, 616–621). Conversion remainders concern online payments. In-person DCC markup splitting remains a pilot, and surcharges have regional restrictions (lines 154–156, 1500–1510, 1577–1584).

> [!warning] Contradiction
> Conflict persists in both captures. The introductions allow Customer Area linking for users onboarded through Onboarding on invite, while the requirements and linking sections prescribe the Management API only (2026-09-15 lines 24, 35, 2377–2385 and 2026-12-27 lines 26, 37, 3077–3085). Both rule tables mark splitLogic.commission as required, yet both standalone DCC creation requests and illustrated responses omit it. Neither capture establishes whether the API accepts a DCC-only rule (2026-09-15 lines 144, 1402–1421, 1434–1453 and 2026-12-27 lines 145, 1520–1539, 1552–1571).
>
> On 2026-09-15, line 36 explicitly described card region as a pilot available to some platforms through the Management API. The 2026-12-27 requirements omit that limitation at lines 34–38, while the optional cardRegion field and its ANY default remain at lines 127–132, previously lines 126–131. The omission establishes neither general availability nor Customer Area support.
>
> The 2026-10-16 summary overstated the 2026-09-15 evidence by extending the original payment’s split ratio to refund and chargeback fees. Both tables describe proportional allocation of the refund or disputed amount and separate account selection for fees. Each cost allocation requires its corresponding amount instruction. When the associated store processes multiple partial captures, both guides prohibit setting splitLogic.refund to deductAccordingToSplitRatio. This restriction governs allocation between balance accounts. Neither guide establishes which refund amounts may be issued (2026-09-15 lines 576–581 and 2026-12-27 lines 616–621).
>
> December separates newer and earlier SDK examples for profile creation and store updates (2026-09-15 lines 1880–1925, 2393–2411 and 2026-12-27 lines 2037–2084, 2578–2625, 3093–3113, 3354–3374). Both captures describe a platform commission of USD 0.10 plus 1% but send 5 minor units and 50 basis points in the composite curl request. December’s newer Java example also sends 5 and 50, while its earlier Java example and illustrated response use 10 and 100 (2026-09-15 lines 1867–1876, 1902–1905, 1941–1943, 2355–2358 and 2026-12-27 lines 2024–2033, 2061–2064, 2110–2112, 2602–2605, 2641–2643, 3055–3058). These test examples establish no change in commission policy or live behavior.

## Related

- [[adyen]] · [[adyen-automatic-split-configuration]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms guide describes creating a **split-configuration profile**, defining at least one conditional rule for transaction funds and fees, then **linking the profile to a user's store** with a selected user balance account. The profile can be shared by multiple stores, each association naming that store's user balance account. Once the store is successfully created or updated, Adyen evaluates its transactions and applies the rule with the **highest-priority matching condition**; this page links to a separate rule-hierarchy explanation rather than specifying the full priority algorithm. Without split instructions in either a profile or the Checkout/Terminal API payment request, Adyen says funds and fees are booked to the **platform liable balance account**. The page is configuration guidance and examples, not proof of an authorized payment, actual split booking, merchant-of-record allocation, settlement or payout.

### Key takeaways · 2026-09-15

- **Enablement, roles and association:** the guide requires an Adyen for Platforms **platform-model** integration and Support enablement of split-configuration profiles. API creation/management requires Management API credential role `Management API—SplitConfiguration read and write`; Customer Area creation/management requires Support to enable `Manage new split configuration settings` for an admin who can grant it onward. Create a profile in Customer Area or Management API, but the general store-link step uses Management API `POST /stores` or `PATCH /stores/{storeId}` with `splitConfigurationId` and `balanceAccountId`. The introduction gives an **Onboarding on invite** exception for Customer Area store linking, while later requirements and linking instructions say Management API only; do not erase this source qualification.
- **Rule selection:** the first rule is created with the profile. Customer Area conditions include shopper interaction/channel, method or variant, card funding source and currency. The Management API `POST /merchants/{merchantId}/splitConfigurations` body contains `description` and `rules`; its table marks currency, payment method, funding source, shopper interaction, split logic and platform commission as required. Optional card usage/region conditions are listed, but **card region is pilot-only** and API-defined if available. `ANY` broadens a condition; the exact priority among matching rules belongs to the separately linked hierarchy page.
- **Funds, commission and fees:** a rule's platform commission goes to the liable balance account and can be fixed (minor units), variable (percentage), or both. An optional additional commission goes to its specified balance account. Fee booking can target liable or user balance accounts. The fee-type table allows **one aggregation level at a time**: `paymentFee` alone, paired `acquiringFees` and `adyenFees`, or the four detailed interchange/scheme/Adyen commission/markup fields. The raw prose misspells `acquiringFees` as `aquiringFees` in combination lines while examples use `acquiringFees`; use the current API schema for executable requests.
- **Later lifecycle and currency:** optional refund/chargeback amounts and their fees may be assigned to liable/user balance accounts or follow the original payment split ratio. **Do not use `deductAccordingToSplitRatio` for refunds if the store processes multiple partial captures.** A `remainder` instruction books leftover value after currency conversion for **online** payments. DCC markup splitting is **in-person and pilot-only**; after Adyen's share, `dcc.accountHolderPercentage` is in basis points for the user balance account, with the rest for the liable balance account. Tip/surcharge booking is in-person; the page says surcharge configuration is available for payments initiated in Australia/New Zealand, with Canada/Europe/US pilots.
- **Example and environment limits:** fixed amounts use minor units and percentage inputs use basis points in the composite example. The many curl/SDK snippets are **test-environment examples across differing library versions**, not a current SDK baseline or proof of a successful configuration. The composite example's narrative commission and curl values differ, and a fee response value differs from its request; use the verified Management API contract and returned configuration for implementation. No Checkout/Terminal request-versus-profile precedence beyond the stated no-instructions fallback is established here.

> [!warning] Contradiction
> This September 2026 guide explicitly instructs `currency: ANY` for a rule covering any currency (raw line 121). The November 2026 Management API creation reference instead describes a three-character ISO currency code in its request and response tables, while its own examples also use `ANY`. The captured documents do not resolve present API acceptance of `ANY`; retain the dated guidance and schema/example conflict rather than treating either as a validated request contract. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-splitconfigurations]]

### Detail locators · 2026-09-15

- Raw lines 15–43: profile purpose, no-instruction liable fallback, create/link sequence, platform/role/Support prerequisites and invitation exception.
- Raw lines 45–107: Customer Area first-rule creation, channel/method/funding/currency conditions and commission/fee/chargeback/tip choices.
- Raw lines 109–157: Management API creation endpoint, required/optional rule fields, pilot card-region condition and optional booking categories.
- Raw lines 161–180 and 181–566: fee aggregation restrictions, test SDK examples and returned profile/rule/logic IDs; inspect request/response discrepancies before reuse.
- Raw lines 570–993: refund/chargeback allocations and multi-partial-capture restriction, with type-specific examples.
- Raw lines 997–1453: online conversion remainder and pilot in-person DCC markup.
- Raw lines 1457–1853: regional/pilot surcharge qualification and tip/surcharge booking.
- Raw lines 1855–2373: composite catch-all example, minor-unit/basis-point statement and versioned snippet inconsistencies.
- Raw lines 2375–2649: store create/update association, selected balance account, highest-priority-rule statement and illustrative test store response.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-platforms]] — platform/user balance-account and payment-flow context.

## Raw Sources

- [[raw/adyen/docs/platforms/automatic-split-configuration/create-split-configuration/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/automatic-split-configuration/create-split-configuration/2026-09-15|Automatic split configuration creation, fetched 2026-09-15]]

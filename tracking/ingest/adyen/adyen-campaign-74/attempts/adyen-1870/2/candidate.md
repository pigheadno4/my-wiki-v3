---
title: "Manage split configuration profiles through the Management API"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/automatic-split-configuration/manage-split-configurations/api"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/automatic-split-configuration/manage-split-configurations/api/2026-12-27.md"
  - "adyen/docs/platforms/automatic-split-configuration/manage-split-configurations/api/2026-09-15.md"
tags: [adyen, platforms, automatic-splits, management-api]
---

## Overview

The 2026-12-27 Adyen for Platforms guide covers merchant-account split configuration profiles through the Management API. It requires a platform-model integration, a credential with Management API—SplitConfiguration read and write, and the relevant resource IDs for updates. GET retrieves all profiles or one profile with its rules and instructions (lines 21–40, 425–427, 705).

## Key takeaways

POST to an existing profile adds a rule and returns the updated profile with its new ruleId. Required fields include currency, paymentMethod, fundingSource, shopperInteraction and splitLogic with commission. Card usage and region default to ANY (lines 774–806, 3544).

PATCH the rule with all conditions because omissions reset to defaults. PATCH its split logic with all existing instructions because undefined split types book to the platform’s liable balance account. Adyen reevaluates profiles at capture, so new matching rules and condition or logic changes can affect earlier authorizations captured afterward (lines 3614–3651, 4081–4112).

Fee groupings are mutually exclusive. Refund and chargeback cost allocations require their respective amount instructions. Stores processing multiple partial captures must not use deductAccordingToSplitRatio for refunds (lines 822–840, 1276–1281).

DCC is for in-person payments only. Splitting its markup remains a pilot unavailable to some platforms. In-person surcharge configuration covers payments initiated in Australia and New Zealand, with pilots in Canada, Europe and the United States (lines 810–816, 2158–2170, 2235–2244).

Only the Management API can update the profile description. DELETE can remove a rule if another remains or delete the whole profile separately (lines 4684–4688, 5087–5091, 5371–5373).

> [!warning] Contradiction
> Conflict between the examples and written instructions persists across both captures. The 2026-10-30 summary incorrectly suggested that several 2026-09-15 add-rule SDK examples omitted the liable-account remainder instruction. Java, PHP, C#, JavaScript, Go, Python, Ruby and TypeScript all retained remainder set to addToLiableAccount while omitting cardUsageType, cardRegion and dcc (2026-09-15 lines 2258–2287, 2293–2639, specifically 2319, 2368, 2421, 2457, 2508, 2545, 2582 and 2626). The response contains both a consumer rule and a commercial rule matching the curl request’s card conditions. Its first rule alone does not establish that the new rule changed to consumer (2026-09-15 lines 2642–2700). On 2026-12-27 the latest JavaScript example includes the card fields and DCC, while the earlier JavaScript example still omits them and retains the remainder instruction. The response still contains both rules (lines 2681–2709, 2906–2957, 3343–3374, 3544–3602).
>
> The 2026-09-15 requirements explicitly identified card region as a pilot unavailable to some platforms (lines 28–35). The 2026-12-27 requirements omit that warning while retaining the same cardRegion choices and ANY default (lines 28–36, 787–792, compared with 2026-09-15 lines 522–527). The omission establishes neither general availability nor a rollout date. Both captures retain the in-person DCC markup pilot and the geographic limits on in-person surcharges (2026-09-15 lines 545–551, 1776–1788, 1853–1862 and 2026-12-27 lines 810–816, 2158–2170, 2235–2244).
>
> Both guides retain the platform and credential prerequisites, capture-time reevaluation, the rule-condition PATCH default resets, the split-logic PATCH liable-account consequence and the last-rule restriction (2026-09-15 lines 32–35, 2712–2722, 2749, 2982–2986, 3011, 3517 and 2026-12-27 lines 34–36, 3614–3624, 3651, 4083–4087, 4112, 5089). Both split-logic response examples contain a commission variablePercentage absent from the curl request. This discrepancy does not establish that omitted fields are preserved (2026-09-15 lines 3020–3040, 3230–3261 and 2026-12-27 lines 4123–4142, 4639–4670).

## Related

- [[adyen]] · [[adyen-automatic-split-configuration]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms guide describes Management API operations for viewing, editing, and deleting merchant-account split configuration profiles. A profile has a `splitConfigurationId`, contains rules identified by `ruleId`, and each rule's instructions can be addressed by `splitLogicId`. The page covers list/get, adding and removing rules, editing rule conditions or split logic, changing a profile description, and deleting a profile. [[adyen]] [[adyen-automatic-split-configuration]]

### Key takeaways · 2026-09-15

- The guide requires an Adyen for Platforms platform-model integration, a Management API credential with **Management API—SplitConfiguration read and write**, and the relevant profile, rule, or split-logic IDs for updates. Its card-region condition is a pilot, not available to every platform. See raw lines 26–35.
- Profile list and detail retrieval use `GET /merchants/{merchantId}/splitConfigurations` and `GET /merchants/{merchantId}/splitConfigurations/{splitConfigurationId}`. Adding a rule uses `POST` on the profile path; the response returns the updated profile and the new `ruleId`. See raw lines 37–39, 292–294, 509–540, 2642–2710.
- A rule selects by currency, payment method, card usage type, card region, funding source, and shopper interaction; its split logic addresses commission and, where configured, fee booking, refund/chargeback allocation, remainder, in-person DCC markup, tips, and surcharges. The fee types have mutually exclusive groupings; `refundCostAllocation` requires `refund`, and `chargebackCostAllocation` requires `chargeback`. A store with multiple partial captures must not use `deductAccordingToSplitRatio` for refund logic. DCC allocation is an in-person pilot; surcharges are limited to Australia/New Zealand, with pilots elsewhere. See raw lines 515–575, 966–977, 1776–1788, 1853–1862.
- Condition updates use `PATCH /merchants/{merchantId}/splitConfigurations/{splitConfigurationId}/rules/{ruleId}`. Send all conditions: omitted conditions reset to defaults. Split-logic updates use `PATCH` on that rule's `/splitLogic/{splitLogicId}`; send all existing instructions because undefined split types book to the platform liable balance account. These changes and added rules affect transactions authorized before the update but captured afterward because the profile is re-evaluated at capture. See raw lines 2712–2722, 2749, 2980–3013.
- The profile description has its own `PATCH` operation. A profile must retain at least one rule, so the only rule cannot be deleted; deleting the whole profile is a separate `DELETE` operation. See raw lines 3275–3279, 3515–3519, 3665–3669.

> [!warning] Source example inconsistencies
> The fee table names the API field `acquiringFees` but spells it `aquiringFees` in prose/list entries (raw lines 563–575). The add-rule curl request includes `cardUsageType: commercial`, `cardRegion: domestic`, `dcc`, and `remainder: addToLiableAccount`; several SDK examples omit these and the response's first rule says `cardUsageType: consumer` (raw lines 2257–2287, 2313–2639, 2646–2709). The condition-update curl request uses USD/card fields while several SDK examples use EUR and omit card fields (raw lines 2755–2769, 2842–2893). The split-logic update prose says all existing instructions must be sent, yet the curl includes `dcc` and the JavaScript/Python examples omit it; its response also retains a `variablePercentage` omitted from the request (raw lines 3011–3040, 3113–3183, 3230–3273). Treat these examples as illustrative, not equivalent payloads or proof of exact update behavior.

### Detail locators · 2026-09-15

- List and profile-detail endpoints, with test-environment examples and responses: raw lines 37–507.
- Add-rule required-field table, optional split instructions, fee groupings, and create-profile illustrations: raw lines 509–2250. The DCC illustration omits `commission` although the add-rule field table marks `splitLogic.commission` required; compare raw lines 539–540 with 1795–1849.
- Add-rule request and returned IDs/profile: raw lines 2251–2714.
- Condition, split-logic, and description PATCH requests/responses: raw lines 2716–3513.
- Rule and profile deletion endpoints/examples: raw lines 3515–3854.

### Related · 2026-09-15

- [[adyen-automatic-split-configuration]] — automatic split selection and capture-time behavior.
- [[source-adyen-docs-platforms-automatic-split-configuration-manage-split-configurations]] — management overview.
- [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]] — creation and store association.

## Raw Sources

- [[raw/adyen/docs/platforms/automatic-split-configuration/manage-split-configurations/api/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/automatic-split-configuration/manage-split-configurations/api/2026-09-15|Full pinned Management API guide]]

---
title: "Adyen for Platforms automatic split configuration"
type: concept
category: technology
tags: [adyen, platforms, automatic-splits, balance-accounts]
---

## Definition

Adyen for Platforms can apply split logic automatically to transactions processed through a user's store when a split-configuration profile is linked to that store. The profile contains one or more conditional rules specifying booking to the platform liable balance account and the user's balance account. This configuration route is distinct from supplying transaction-specific split instructions. [[source-adyen-docs-platforms-automatic-split-configuration]]

## Selection and limits

> [!warning] Contradiction
> The 2026-11-07 Management API description-PATCH response schema says `rules[].currency` must be a three-character ISO currency code, while its `200` example uses `ANY`. This response example does not settle accepted or returned currency values; the PATCH request itself changes only the profile description. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-splitconfigurations-splitconfigurationid]]


All conditions must match. For automatic selection, the documented priority is currency, payment method or variant, card usage type, card region, funding source, then shopper interaction. Specificity breaks ties within a priority. Adyen recommends an all-ANY rule because when there are no applicable payment-request split instructions and no rule matches, transactions default to the liable account. [[source-adyen-docs-platforms-automatic-split-configuration]]

> [!warning] Contradiction
> **Rule hierarchy.** In both the September 15 and December 27 overviews, scenario 3 attributes a funding-source difference to payment-method specificity. Scenario 7 selects a commercial-card rule over a more currency-specific rule despite currency ranking first. These examples leave the actual tie-breaking outcome uncertain. [[source-adyen-docs-platforms-automatic-split-configuration]]

Payment and refund split instructions override the profile for their respective requests. Chargeback logic supplied in the payment or capture request overrides the profile for chargebacks. [[source-adyen-docs-platforms-automatic-split-configuration]] [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]]

> [!warning] Contradiction
> **Profile selection at capture.** September described a check against the then-current profile, including intervening updates. December retains this general language but limits profile use at capture to cases where neither authorization nor capture included split instructions. Checking the profile does not establish that it was applied. When the matching automatic split applies, Adyen recalculates it if the captured amount differs from the authorized amount. [[source-adyen-docs-platforms-automatic-split-configuration]] [[source-adyen-docs-platforms-automatic-split-configuration-manage-split-configurations-api]]

**Refunds and chargebacks.** The December pilot allows the refund or disputed amount to be allocated in full to either account or according to the captured split ratio. Fees use separate account-allocation instructions. The ratio is unsupported for refunds and chargebacks of partial captures. When the store processes multiple partial captures, do not set `splitLogic.refund` to `deductAccordingToSplitRatio`. [[source-adyen-docs-platforms-automatic-split-configuration]] [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]]

**Availability.** The September overview labeled card usage type a pilot and the creation guide labeled card region a pilot. The December omissions do not establish general availability. [[source-adyen-docs-platforms-automatic-split-configuration]] [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]]

> [!warning] Contradiction
> **Creating and linking profiles.** In both September and December the introductions allow Customer Area linking for users onboarded through Onboarding on invite, while the requirements and linking sections prescribe the Management API alone. The rule tables require `splitLogic.commission`, yet the standalone dynamic currency conversion (DCC) examples omit it. Those examples do not establish that a DCC-only rule will validate. [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]]

The December management guide limits DCC markup splitting to in-person payments and still describes it as a pilot. A profile needs at least one remaining rule after a rule deletion. Deleting the whole profile is a separate operation. [[source-adyen-docs-platforms-automatic-split-configuration-manage-split-configurations-api]]

## Evidence boundary

These September 15 and December 27 guides describe configuration and booking rules. They do not prove that a profile is enabled or linked on an account, that a transaction was split, or that capture, settlement or payout completed. They do not establish the legal seller or merchant of record.

## December 27, 2026 guide revisions

**Pilot scope.** The December 27 guide covers a pilot unavailable to some platforms. At authorization, payment request split instructions take precedence over the store profile. Capture instructions take precedence. For explicit authorization splits, reuse them only if the amount stays the same. If the capture amount differs, both channel guides require fresh split instructions at capture. Omission books all funds to your liable balance account. See the December 27 [[source-adyen-docs-platforms-online-payments-split-transactions-split-payments-at-capture]] (line 49) and [[source-adyen-docs-platforms-in-person-payments-split-transactions-split-payments-at-capture]] (line 48). If neither request supplies instructions and an automatic rule applies, Adyen recalculates the split amounts for the changed capture amount. [[source-adyen-docs-platforms-automatic-split-configuration]] (December 27, line 262). For balance platform defaults on refunds and chargebacks, contact Adyen Support for enablement. [[source-adyen-docs-platforms-how-adyen-applies-split-instructions]]

## Sources

- [[source-adyen-docs-platforms-how-adyen-applies-split-instructions]] — 2026-12-27 · This Adyen for Platforms pilot guide explains how Adyen prioritizes split instructions for authorizations, captures, refunds and chargebacks.

- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-splitconfigurations-splitconfigurationid-rules-ruleid-splitlogic-splitlogicid]] — 2026-11-07-captured Management API v3 TEST PATCH of one merchant split-configuration rule's split logic, including required commission, fee fallback and DCC pilot boundary.

> [!warning] Contradiction
> Its 200 response rule-currency table calls for a three-character ISO currency code (raw line 86), while the 200 example uses `ANY` (raw line 226); the capture does not settle whether `ANY` is accepted as a rule currency. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-splitconfigurations-splitconfigurationid-rules-ruleid-splitlogic-splitlogicid]]


- [[source-adyen-api-explorer-management-latest-delete-merchants-merchantid-splitconfigurations-splitconfigurationid-rules-ruleid]] — 2026-11-07-captured Management API v3 Test reference for deleting one merchant split-configuration rule by merchant, configuration and rule IDs, with `200` configuration-shaped or `204` no-content success; no transaction outcome is established.


- [[source-adyen-api-explorer-management-latest-delete-merchants-merchantid-splitconfigurations-splitconfigurationid]] — 2026-11-07-captured Management API v3 TEST reference for deletion of a merchant's split-configuration profile; 200 schema or 204 no-content success.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-splitconfigurations]] — 2026-11-07-captured Management API v3 TEST profile-creation reference for merchant-scoped automatic splits; separate store association is needed, and `200`/`204` is not payment or booking proof.

> [!warning] Contradiction
> The [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-splitconfigurations|2026-11-07 API reference]] requires a three-character ISO code in its `currency` request and response tables but uses `ANY` in both examples. The [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration|2026-09-15 creation guide]] explicitly instructs `ANY` for any currency. These dated sources do not resolve current API acceptance.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-splitconfigurations-splitconfigurationid-rules-ruleid]] — 2026-11-07-captured Management API v3 TEST PATCH for one merchant split-configuration rule's conditions; the `200` readback includes the full configuration, while a `204` has no content and neither proves a transaction was split.

> [!warning] Contradiction
> This PATCH reference's request/response currency tables require a three-character ISO code, while its illustrative `200` response includes `"currency": "ANY"`. The sample does not establish that `ANY` is accepted in the request. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-splitconfigurations-splitconfigurationid-rules-ruleid]]


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-splitconfigurations-splitconfigurationid]] — 2026-11-07-captured Management API v3 TEST description-only PATCH for a merchant split profile; 200 may return rules but does not edit them through this request.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-splitconfigurations-splitconfigurationid]] — 2026-11-07-captured Management API `latest` v3 TEST read of a merchant split-configuration profile and its rules; profile readback does not prove store association or financial execution.

> [!warning] Contradiction
> This GET response schema requires a three-character ISO `rules[].currency` value, but its illustrative `200` response uses `ANY`. The capture does not settle acceptance or meaning for that value. [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-splitconfigurations-splitconfigurationid]]


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-splitconfigurations]] — 2026-11-07-captured Management API v3 TEST merchant profile list with optional `data`, rule conditions and split logic; it does not expose per-store association IDs or prove a financial outcome.

> [!warning] Contradiction
> The list response table requires a three-character ISO rule `currency`, but its `200` example uses `ANY`; the snapshot does not settle acceptance of that value. [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-splitconfigurations]]


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-splitconfigurations-splitconfigurationid]] — 2026-11-07-captured Management API v3 TEST rule creation within a merchant's existing split configuration; condition and split-logic schema, 200/204 response boundary, and an ISO-currency-versus-`ANY` example conflict.

> [!warning] Contradiction
> This create-rule reference's currency tables require a three-character ISO currency code, while its 200 example contains `"currency": "ANY"`. The snapshot does not settle request acceptance of `ANY`. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-splitconfigurations-splitconfigurationid]]


- [[source-adyen-docs-platforms-automatic-split-configuration-manage-split-configurations-api]] — 2026-12-27 · Adyen for Platforms Management API guide to viewing, updating and deleting merchant-account automatic split configuration profiles.


- [[source-adyen-docs-platforms-automatic-split-configuration-manage-split-configurations]] — 2026-09-15 management hub for Customer Area/API profile-rule edits, API-only description/card-region changes and capture-time reevaluation with request override.


- [[source-adyen-docs-platforms-automatic-split-configuration]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide explains automatic split configuration for transactions processed through users’ stores and how Adyen selects applicable split instructions.
- [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers creating automatic split configuration profiles and linking them to users’ stores and balance accounts.

- [[source-adyen-docs-platforms-automatic-split-configuration-manage-split-configurations-customer-area]] — 2026-09-15 Customer Area profile/rule management guide for role-gated edits and deletion, Management API-only fields, at-least-one-rule limit, and capture-time effect on earlier authorizations.

## Related

- [[adyen-platforms]] — parent platform context.

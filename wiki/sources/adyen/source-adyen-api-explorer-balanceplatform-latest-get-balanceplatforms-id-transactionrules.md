---
title: "Adyen Balance Platform API v2: GET /balancePlatforms/{id}/transactionRules"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/get/balancePlatforms/(id)/transactionRules"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/get/balancePlatforms/(id)/transactionRules/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/get/balancePlatforms/(id)/transactionRules/2026-11-02.md"
tags: [adyen, balance-platform, issuing, transaction-rules, api]
---

## Overview

The 2026-12-27 Balance Platform API v2 reference documents GET /balancePlatforms/{id}/transactionRules. The caller supplies the required string balance platform ID to list associated rules. Only the TEST server is shown. No query parameters, pagination or request body are documented (lines 5–27).

## Key takeaways

The 200 response marks transactionRules optional. Each listed rule requires description, entityKey, interval, reference, ruleRestrictions and type. Both entityKey children are optional. interval.type is required. Rolling and sliding intervals require duration, capped at 90 days or equivalent (lines 27–41, 45–47, 76).

Rule types are blockList, maxUsage, limitUsage, velocity and bypass. For velocity and maxUsage, aggregationLevel must be at or below entityKey and defaults to paymentInstrument (lines 28, 76).

requestType defaults to authorization and outcomeType to hardBlock. enforceSCA permits authentication or authorization only. scoreBased excludes bankTransfer and requires a score from −100 to 100. Adyen declines when the total exceeds 100 (lines 42, 46, 73).

startDate and endDate bound evaluation. Omitting startDate at creation makes it default to the activation date. Supplying it creates the rule with active status. Without endDate, evaluation continues until inactive (lines 30, 74–75).

A successful listing establishes no transaction outcome. Error schemas and generic examples appear at lines 79–245.

> [!warning] Contradiction
> Conflict between the 2026-11-02 and 2026-12-27 response descriptions at line 42 of each capture. November restricted enforceSCA to authentication. December also allows authorization. Both describe a 3D Secure identity check for the user and decline on authentication failure or timeout. December adds limitUsage to November’s four rule types and replaces their individual descriptions with a guide reference (2026-11-02 line 76 and 2026-12-27 line 76). November explicitly required the target rule ID in overridesRule and empty ruleRestrictions for bypass, an exception to the general requirement for one or more conditions (2026-11-02 lines 43, 47, 76). December retains the optional overridesRule field and general condition wording but omits that exception (2026-12-27 lines 43, 47, 76). The omission does not establish a change in enforcement. The 2026-11-02 wiki overstated the evidence by categorically excluding rule execution by the GET. Both captures document retrieval and provide no evidence of actual rule execution or payment outcome (2026-11-02 lines 5–27, 74–76 and 2026-12-27 lines 5–27, 74–76). The TEST endpoint, required platform ID, response requirement markers, defaults, evaluation dates, error schemas and generic examples remain unchanged (2026-11-02 and 2026-12-27 lines 5–41, 42–75, 79–245). Neither capture identifies a rule creation date or establishes when the documented changes took effect.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02-captured Balance Platform API v2 reference describes `GET /balancePlatforms/{id}/transactionRules`: it returns a list of transaction rules associated with the balance platform named by the required path `id`. The only server shown is the TEST base `https://balanceplatform-api-test.adyen.com/bcl/v2`. The `latest` documentation route does not establish live deployment, current access or a platform's eligibility. See [[adyen]], [[adyen-issuing]] and [[adyen-platforms]].

### Key takeaways · 2026-11-02

- The 200 response table marks the `transactionRules` array optional. Within a listed rule object it marks `description`, `entityKey`, `interval`, `reference`, `ruleRestrictions` and `type` required, while `id`, `status` and many other fields are marked optional. This is a response schema, not a GET request body. The page lists no query parameters, pagination contract or request-body fields.
- A rule's `entityKey` identifies its scope by `entityType` and `entityReference`; those child fields are individually marked optional. The listed resource types are balance platform, payment-instrument group, account holder, balance account and payment instrument. `requestType` defaults to `authorization` when omitted and also lists `authentication`, `tokenization` and `bankTransfer`; do not read the list as card authorization alone.
- Rule types are `blockList`, `maxUsage`, `velocity` and `bypass`. The table describes `aggregationLevel` for velocity/maxUsage and its payment-instrument default; `bypass` calls for `overridesRule` and empty `ruleRestrictions`. `interval.type` is marked required within `interval`; rolling/sliding duration is conditionally required and capped at 90 days or equivalent. `outcomeType` defaults to `hardBlock`; `scoreBased` requires a score from -100 to 100 and is disallowed for bank transfers, while `enforceSCA` is limited to authentication.
- The response schema describes `startDate`, `endDate` and active/inactive `status`, including creation-time wording. These describe rule evaluation state; this GET does not create, activate, delete or execute a rule. A 200 list response is no proof that a specific rule applied, an authentication or authorization succeeded, or funds moved. The page documents 400, 401, 403, 422 and 500 responses; its generic 422 and 500 JSON examples concern payment-instrument operations and do not establish this list endpoint's specific failure conditions.

### Detail locators · 2026-11-02

- Endpoint, TEST server, required path `id` and 200 optional list parent: pinned raw lines 5–27.
- Rule identity, hierarchy, interval/defaults, outcomes, restrictions, lifecycle fields and types: `## Responses > ### 200 Success`, lines 28–76. The condition rows are response fields, not GET inputs.
- Error response schemas: `## Responses`, lines 79–176. Generic error examples, including payment-instrument-specific 422/500 text: `## Response examples`, lines 178–244.

### Related · 2026-11-02

- [[adyen-issuing]] — issuing transaction-rule context and source routes.
- [[source-adyen-api-explorer-balanceplatform-latest-post-transactionrules]] — separate 2026-09-15 create-rule contract.
- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — separate lifecycle guide with recorded conflicts.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/get/balancePlatforms/(id)/transactionRules/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/get/balancePlatforms/(id)/transactionRules/2026-11-02|Balance Platform GET transaction-rules snapshot]]

---
title: "Adyen Balance Platform API v2: GET /balanceAccounts/{id}/transactionRules"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/get/balanceAccounts/(id)/transactionRules"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(id)/transactionRules/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(id)/transactionRules/2026-11-02.md"
tags: [adyen, balance-platform, balance-accounts, transaction-rules, api]
---

## Overview

The December 27, 2026 Balance Platform API v2 reference documents GET /balanceAccounts/{id}/transactionRules. The caller supplies the required string balance-account ID to retrieve associated rules. Only the TEST server is shown. A successful read establishes neither rule execution nor a payment or transfer outcome (lines 5–27).

## Key takeaways

The 200 response marks transactionRules optional. Each listed rule requires description, entityKey, interval, reference, ruleRestrictions and type. Both entityKey children are optional. The rule’s own id and status are optional (lines 27–35, 45–47, 75–76).

Required interval.type determines the reset model. Rolling and sliding intervals require duration, capped at 90 days or equivalent. The table defaults timeZone to UTC but describes fixed resets in CET (lines 35–41).

The optional requestType defaults to authorization. The optional outcomeType defaults to hardBlock. Only authentication and authorization allow enforceSCA. Failed or timed-out 3D Secure authentication leads to decline. Bank transfers exclude scoreBased (lines 42, 46, 73).

Rule types include limitUsage. The table describes aggregationLevel for velocity and maxUsage only. It defaults to paymentInstrument and must be at or below entityKey in the hierarchy (lines 28, 76). Restriction operations and conditional prerequisites appear at lines 47–72. Error schemas and generic examples appear at lines 79–245.

> [!warning] Contradiction
> Conflict between the 2026-11-02 and 2026-12-27 descriptions of enforceSCA. The November wiki’s authentication-only wording accurately reflected 2026-11-02 line 42 but is too narrow for 2026-12-27 line 42, which also allows authorization. Both captures retain authorization as the requestType default and hardBlock as the outcomeType default (lines 42 and 46 in each). On 2026-11-02 line 76 the reference listed blockList, maxUsage, velocity and bypass and explicitly required overridesRule and empty ruleRestrictions for bypass, an exception to the general wording at line 47. On 2026-12-27 line 76 it adds limitUsage and replaces the individual descriptions with a pointer to further guidance. December lines 43 and 47 still mark overridesRule optional and describe one or more conditions in required ruleRestrictions. The December GET reference alone cannot resolve the bypass exception or establish that it was withdrawn. The operation, field requirement markers, remaining response descriptions and generic error examples are unchanged (both dates, lines 5–41, 43–75 and 79–245).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02-captured Balance Platform API v2 reference describes `GET /balanceAccounts/{id}/transactionRules`: it returns a list of transaction rules associated with the balance account named by the required path `id`. The only server shown is the TEST base `https://balanceplatform-api-test.adyen.com/bcl/v2`. The `latest` documentation route does not establish live deployment, current access or an account's eligibility. See [[adyen]], [[adyen-platforms]], [[adyen-issuing]] and [[adyen-business-accounts]] for product context.

### Key takeaways · 2026-11-02

- The path `id` identifies the balance account, not a transaction rule. The 200 response table marks the `transactionRules` array optional. Within a listed rule object it marks `description`, `entityKey`, `interval`, `reference`, `ruleRestrictions` and `type` required; the rule's own `id`, `status` and many other fields are marked optional. These are response fields, not GET inputs. The page lists no query parameters, pagination contract or request body.
- A rule's `entityKey` describes the resource scope with `entityType` and `entityReference`, although those child fields are individually optional in the table. Listed types include balance platform, payment-instrument group, account holder, balance account and payment instrument. `requestType` defaults to `authorization` when omitted and also lists `authentication`, `tokenization` and `bankTransfer`; association with a balance account does not make every listed rule a bank-transfer rule.
- The rule types are `blockList`, `maxUsage`, `velocity` and `bypass`. The response-field descriptions give a payment-instrument default for `aggregationLevel` on velocity/maxUsage, a conditionally required rolling/sliding `duration` capped at 90 days or equivalent, and `overridesRule` plus empty restrictions for bypass. `outcomeType` defaults to `hardBlock`; `scoreBased` requires a score from -100 to 100 and is disallowed for bank transfers, while `enforceSCA` is limited to authentication. Consult the raw table for the complete conditions and operations.
- The table describes `startDate`, `endDate` and active/inactive `status`, including creation-time wording. This GET does not create, activate, delete or execute a rule. A 200 list response does not establish that a rule applied to a transaction, a transfer was approved, or funds moved. The page documents 400, 401, 403, 422 and 500 responses; its generic 422 and 500 JSON samples concern payment-instrument operations and do not define this list endpoint's specific failure conditions.

### Detail locators · 2026-11-02

- Endpoint, TEST server, required balance-account path `id` and optional 200 list parent: pinned raw lines 5–27.
- Rule identity/scope, intervals, defaults, conditions, outcomes and status fields: `## Responses > ### 200 Success`, lines 28–76. Conditional descriptions there are response-field semantics, not GET input requirements.
- Error response schemas: `## Responses`, lines 79–176. Generic error examples, including unrelated payment-instrument 422/500 text: `## Response examples`, lines 178–244.

### Related · 2026-11-02

- [[adyen-platforms]] — balance-platform resource context.
- [[adyen-issuing]] and [[adyen-business-accounts]] — separate product contexts for transaction rules.
- [[source-adyen-api-explorer-balanceplatform-latest-post-transactionrules]] — separate 2026-09-15 rule-creation contract.
- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — separate Issuing rule lifecycle guide.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(id)/transactionRules/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/get/balanceAccounts/(id)/transactionRules/2026-11-02|Balance-account transaction-rules GET snapshot]]

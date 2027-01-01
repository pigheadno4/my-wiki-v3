---
title: "Adyen Issuing: Create and manage transaction rules"
type: source
date_ingested: 2026-10-19
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/authorisation/transaction-rules/create-and-manage"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/authorisation/transaction-rules/create-and-manage/2026-12-27.md"
  - "adyen/docs/issuing/authorisation/transaction-rules/create-and-manage/2026-09-15.md"
tags: [adyen, issuing, transaction-rules, authorisation]
---

## Overview

The 2026-12-27 Adyen Issuing guide covers transaction rules in Customer Area and the Balance Platform Configuration API. It requires Configuration API access with the Bank Manage TransactionRules role, transfer and transaction webhook subscriptions, and familiarity with rule behavior (lines 29–41).

## Key takeaways

Customer Area supports per-transaction, fixed-interval, moving-interval and lifetime maximum-usage rules. Reaching the lifetime amount or count limit suspends the card. Transactions exceeding it are declined. Testing uses previous platform transactions (lines 55–92).

The guide says any of up to five conditions triggers the outcome (line 88). The earlier wiki entry records conflicting companion guidance requiring all conditions within a rule to match. Neither capture resolves this conflict. Verify how conditions combine before relying on a multi-condition rule.

POST /transactionRules creates a rule. A combined scoreBased total of at least 100 triggers authorization and tokenization declines or an authentication challenge. The table lists limitUsage for brandVariants, matchingTransactions and totalAmount (lines 94–113, 960–979). Country-block requests omit the required requestType and outcomeType. The sample response establishes no permission to omit them (lines 104–108, 127–153, 547–573, 925–958).

View rules by ID or entity. POST an entity-specific override with overridesRule and replacement restrictions, or specify bypass with empty restrictions to skip the named rule. The skip examples mix bank transfers and card authorizations, and the SDK requests omit type and overridesRule. PATCH /transactionRules/{id} updates or activates or deactivates a rule (lines 981–1024, 1503–1857, 1860–1866, 2447–2449, 2864–2868, 3091).

> [!warning] Contradiction
> Conflict affects both the lifetime limit and the scoreBased threshold. On 2026-09-15, Customer Area described card deactivation after exceeding a lifetime limit, while the API described declining a transaction when limits were met (lines 70, 107–109). On 2026-12-27, Customer Area specifies card suspension when the lifetime amount or count reaches the limit and declines for transactions exceeding it (line 72). The December API table replaces individual type descriptions with a list adding limitUsage (line 109). The combinations table adds limitUsage for brandVariants, matchingTransactions and totalAmount without changing those rows’ operations or intervals (2026-09-15 lines 547, 552, 557 and 2026-12-27 lines 969, 974, 979). These additions do not establish that limitUsage suspends a card.
> 
> The 2026-09-15 scoreBased description said a total exceeding 100 caused a decline (line 103). The 2026-12-27 description includes exactly 100 and distinguishes authorization and tokenization declines from authentication challenges (line 105).
> 
> Prerequisites, the five-condition maximum, any-condition wording and historical testing remain unchanged (2026-09-15 lines 27–35, 86–90 and 2026-12-27 lines 29–37, 88–92). The earlier wiki entry recorded conflicting companion guidance requiring all conditions within a rule to match. Neither capture resolves that discrepancy.
> 
> Both captures discuss external payouts despite listing Issuing request types. Both show a balanceAccount bankTransfer skip request followed by a paymentInstrument authorization response (2026-09-15 lines 19, 106, 668–723 and 2026-12-27 lines 21, 108, 1503–1539, 1839–1857). The country-block creation requests still omit requestType and outcomeType despite the required-field markings (2026-09-15 lines 102–106, 125–151 and 2026-12-27 lines 104–108, 127–153, 547–573). December adds SDK skip requests that omit type and overridesRule despite the explicit instructions (lines 1511–1514, 1542–1837). Both captures report the same modification timestamp (line 11 in each), so the documentation changes establish no operational effective date.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Issuing guide (last modified 2025-01-07; captured 2026-09-15) describes creating and managing transaction rules in Customer Area or via the Balance Platform Configuration API. It covers rule conditions and outcomes, listing rules, entity-specific overrides or bypasses, updates, and activation status. [[adyen]] [[adyen-issuing]]

### Key takeaways · 2026-09-15

- The stated setup requires Configuration API access with the **Bank Manage TransactionRules** role, subscriptions to transfer and transaction webhooks, and familiarity with transaction-rule behavior. The page's integration type is Adyen Issuing. See raw lines 27–35.
- In Customer Area, rule details include an entity type/key, aggregation level where relevant, and rule type. The page says at most five conditions per rule and that meeting any specified condition applies the outcome (this raw line 86). The companion [[source-adyen-docs-issuing-authorisation-transaction-rules]] instead says all conditions within one rule must match (its raw lines 123 and 180–182). This condition-joining conflict is unresolved in these captured pages; verify the applicable behavior before relying on a multi-condition rule. Review can test a rule against previous platform transactions; this is a historical test, not proof of live authorization. See this raw lines 53–90.
- The API creation table describes `entityKey`, `interval`, `requestType`, `type`, `ruleRestrictions`, `outcomeType`, and other fields; it lists `hardBlock`, `scoreBased`, and `enforceSCA` outcomes and `authorization`, `authentication`, or `tokenization` request types. The allowed restriction/type/operation/interval combinations are tabulated at raw lines 538–557. The sample POST and response illustrate a country block for one payment instrument and a returned rule ID, not an executed payment. See raw lines 92–113 and 503–535.
- Rules can be viewed in Customer Area or fetched by rule ID or by balance account, account holder, balance platform, payment instrument, or payment instrument group. Entity-specific POST rules can override a higher-ranked rule through `overridesRule`; a `bypass` rule with empty restrictions skips that rule for the entity. PATCH updates a rule by ID; PATCH status `inactive` stops its application and `active` resumes it. See raw lines 559–602, 668–679, 726–751, and 997–1226.
- **Source boundary/conflicts:** The opening describes suspicious payout requests and every external payout, while the same page is labeled Issuing and its rule parameters and primary example describe card authorization, authentication, tokenization, and a payment instrument. The skip example also switches between a balance-account/bank-transfer request and a payment-instrument/authorization response. Treat these as inconsistent examples rather than a unified payout/card rule guarantee. The Customer Area maximum-usage description says the card is deactivated after its lifetime threshold; the API `maxUsage` description says a transaction is declined when limits are met. Check the exact context in raw lines 19, 27–35, 70, 106–109, 668–723.

### Detail locators · 2026-09-15

- Customer Area creation and testing: raw lines 37–90.
- API request field table and sample, including dates/status: raw lines 92–535.
- Valid rule restriction combinations: raw lines 538–557.
- Listing, override, skip, update, deactivate and activate: raw lines 559–1226.

### Related · 2026-09-15

- [[adyen-issuing]] — main concept.
- [[adyen-index]] — provider index.

## Raw Sources

- [[raw/adyen/docs/issuing/authorisation/transaction-rules/create-and-manage/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/authorisation/transaction-rules/create-and-manage/2026-09-15|Create and manage rules, captured 2026-09-15]]

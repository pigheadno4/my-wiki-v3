---
title: "Adyen Business Accounts: Use transfer limits"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/use-transfer-limits"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/use-transfer-limits/2026-12-27.md"
  - "adyen/docs/business-accounts/use-transfer-limits/2026-09-15.md"
tags: [adyen, business-accounts, transfer-limits, balance-accounts]
---

## Overview

Platforms configure limits on users’ outgoing external-bank transfers. Exceeding an applicable active limit causes failure. The guide attributes to EU regulations a duty to offer outgoing instant-transfer limits. Users choose whether to use them (2026-12-27, lines 19–26, 35–40).

## Key takeaways

Platform limits apply by default. Account-level configuration requires an Adyen business account link and user SCA. The overview says account limits override any platform defaults (lines 30–33).

Start defaults to request time. Without an end date, validity continues until override. Statuses are pendingSCA, scheduled, active and inactive (lines 42–56).

Limits combine per-transfer or daily scope with instant-priority or all transfers. Only one scheduled or pendingSCA limit is allowed per combination. Delete it before scheduling another or wait for activation. In the latter case, its successor overrides it upon becoming active. The example mistakenly compares TRLI_1 with itself (lines 62–89).

The September account-guide comparison narrows overrides to matching scope and transferType and records a broader restriction of one future limit. December leaves both discrepancies unresolved.

Authorized amounts count regardless of capture. Cancellation, refund or expiry of an authorization restores the amount. The guide leaves the mapping to outgoing transfers unexplained (lines 91–97). Platform operators can inspect limit declines through Transfer webhooks or Customer Area under Balances > Transfers (lines 99–110).

> [!info] Documentation changes
> On 2026-09-15, lines 93–95 described releasing the amount or count when an authorization expired or was canceled. On 2026-12-27, lines 93–95 explicitly include refunded authorizations and describe restoring the amount. Both count authorized amounts regardless of capture. The revised wording does not establish that count restoration ended or when refund handling began. The configuration rules, active-limit check, scheduling example and decline reporting remain unchanged (2026-09-15, lines 26–89 and 99–110, and 2026-12-27, lines 26–89 and 99–110). Neither capture explains how authorization releases correspond to outgoing transfer outcomes.

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen Business Accounts guide describes configured amount limits on outgoing external-bank transfers from users' balance accounts. A limit may be configured at balance-platform level as a default or at an individual balance-account level when that balance account is linked to an Adyen business account. A configured limit, its status, and an API response do not prove account opening, transfer execution or beneficiary bank receipt. The guide attributes an EU requirement to offer users a choice to configure limits on outgoing instant transfers; this dated statement is not a current legal determination.

### Key takeaways · 2026-09-15

- The balance-platform limit is described as the default for all balance accounts. A balance-account limit is specific to one account, requires linkage to an Adyen business account and user SCA when configured for that user. The overview says it overrides **any** platform default; the detailed account guide narrows precedence to the same `scope` and `transferType`, leaving other applicable platform limits. Consult that guide and effective-limit readback before assuming all defaults disappear.
- `scope` selects per-transfer versus daily total; `transferType` selects instant-priority only versus all transfers. After creation, the limit becomes `active` at its start, is checked on an outgoing request to an external bank account, and causes failure if the amount exceeds it. It becomes `inactive` after its end. With no start date it defaults to request time; with no end date it remains valid until overridden.
- Limit statuses are `pendingSCA`, `scheduled`, `active` and `inactive`. This overview allows only one scheduled or pendingSCA limit for each `scope`/`transferType` combination at a time, while describing multiple limits with different combinations; after a limit becomes active, a new scheduled limit with the same combination can override it when active. The detailed balance-account guide's `startsAt` row instead says, without that qualification, “You cannot schedule more than one limit in the future” (its raw line 134). The concurrent-future-limit rule therefore remains unresolved across these pages. The overview example also mistakenly compares TRLI_1 with itself where it evidently contrasts TRLI_1 and TRLI_2.
- For declines, the page routes to Transfer webhooks or Customer Area. It names `transactionRulesResult`, `reason: declinedByTransactionRule`, the limit reference and a description containing `transferLimitId`. Its calculation section instead speaks of balance-account **authorizations**, capture and release when an authorization expires or is canceled. That wording is not reconciled with the outgoing-transfer amount check; do not infer a complete transfer counter or bank settlement model from it.

### Detail locators · 2026-09-15

- Raw lines 15–26: purpose, validity/scope/type framing and dated EU statement. `## How it works` (28–40): platform/account hierarchy, Business Account linkage, SCA and active-period failure check.
- `## Transfer limit validity`, `## Transfer limit status`, and `## Transfer limit conditions` (42–89): date defaults, four statuses, scope/type combinations, one pending/scheduled rule, later override and example typo.
- `## Transfer limit calculation` (91–97): authorized amounts, uncaptured authorizations and release wording. `## Get updates when a limit is triggered` (99–110): webhook fields and Customer Area decline path. `## Next steps` (112–126): child configuration and effective-limit guides.

### Related · 2026-09-15

- [[adyen-business-accounts]] — product and resource context.
- [[adyen]] — provider context.
- [[source-adyen-docs-business-accounts-use-transfer-limits-balance-accounts]] — detailed account-level precedence, SCA and effective-limit readback.
- [[source-adyen-docs-business-accounts-view-available-limits]] — available-limit lookup.

## Raw Sources

- [[raw/adyen/docs/business-accounts/use-transfer-limits/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/use-transfer-limits/2026-09-15|Use transfer limits (captured 2026-09-15)]]

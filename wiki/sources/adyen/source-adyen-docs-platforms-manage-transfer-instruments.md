---
title: "Adyen Platforms manage transfer instruments"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/manage-transfer-instruments"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md"
  - "adyen/docs/platforms/manage-transfer-instruments/2026-09-15.md"
tags: [adyen, platforms, transfer-instruments, payouts, bank-accounts]
---

## Overview

The December 27, 2026 Adyen for Platforms guide distinguishes account holders’ external bank accounts from company payout accounts connected to the platform’s liable account. The Legal Entity Management API manages both. The Customer Area supports viewing users’ instruments and managing company payout accounts (lines 21–47, 617–627, 1133–1137).

## Key takeaways

The API requires a Legal Entity Management web service user with Manage LegalEntities via API and Balance Platform BCL Legal Entity role. Customer Area roles include Manage account holders & legal entities and, for payout account management, Merchant manage bank accounts (lines 30–38).

POST /transferInstruments requires type bankAccount, the contracting bank account owner’s legalEntityId and location-specific bank details. For sole proprietorships, use the individual owner’s legal entity ID. Use the returned instrument ID to create a sweep or as the target of a manual transfer. The example shows sendToTransferInstrument requested but pending and disallowed (lines 53–59, 381–412).

GET and PATCH /transferInstruments/{id} use the instrument ID. Supply only changed fields for PATCH. The bank account update preserves the ID. Check create and update responses for verification problems (lines 410, 418–422, 633, 932–953). Even for a successful PATCH, inspect the `problems` array for bank verification issues. The guide does not identify which individual bank field changes would revoke verification (lines 633, 951).

Company payout accounts become usable when verified and valid. For rotation, add the replacement, redirect affected schedules or on-demand payouts, confirm the replacement receives funds, then delete the old instrument (lines 1150–1162).

Deletion is irreversible. Future scheduled or on-demand payouts using the deleted ID fail (lines 955–961, 1131).

> [!info] Documentation changes
> On 2026-09-15, the guide described API retrieval of users’ transfer instruments and limited Customer Area management to company payout accounts (lines 376–384, 529–548, 990–992). On 2026-12-27, it adds a Customer Area procedure for viewing account holders’ instruments one balance platform at a time, including instrument IDs and account numbers or IBANs (lines 617–627). The restriction on managing users’ instruments remains (line 1137). The September management restriction does not establish that viewing was unavailable then. Both captures retain the same access requirements, ownership rules, pending and disallowed capability example, use of the returned ID to create a sweep or as a manual transfer target, ID preservation on bank account updates and irreversible deletion consequences. Both specify replacement and receipt checks for company payout account rotation (2026-09-15 lines 28–36, 51–57, 343–374, 834–836, 986, 1005–1017 and 2026-12-27 lines 30–38, 53–59, 381–412, 951–953, 1131, 1150–1162). SDK examples also changed. September’s .NET v32.0.1 create example constructs the service directly, while December’s .NET v34.0.0 to latest example uses dependency injection and awaits the asynchronous call (2026-09-15 lines 156–192 and 2026-12-27 lines 165–216). These examples establish neither a mandatory migration nor a production rollout date.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms guide (last modified 2023-03-28; captured 2026-09-15) defines a transfer instrument as an API resource representing an external bank account. It covers Legal Entity Management API create/view/update/delete for users' bank accounts and platform payout accounts, plus Customer Area management of the platform's own payout accounts. A user's bank account belongs to an account holder's legal entity; the platform payout account is its own company's bank account linked to the liable account. These are distinct from an account holder, legal entity, balance account and actual fund transfer. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Ownership and identifiers:** A create request uses bankAccount type and the legalEntityId of the entity with the contractual relationship to the platform that owns the bank account; for sole proprietorships, the guide names the individual owner's legal entity. Bank details depend on bank location. The response supplies a separate transfer-instrument id that a sweep or manual transfer may target. Do not substitute the legal-entity, account-holder, balance-account or liable-account ID for that target.
- **Access and state:** The stated prerequisite is Adyen for Platforms with a Legal Entity Management web service user holding Manage LegalEntities via API and Balance Platform BCL Legal Entity role. Customer Area lists Manage account holders & legal entities and, to manage payout accounts, Merchant manage bank accounts. The create example has sendToTransferInstrument requested true, allowed false and verificationStatus pending; problems can report bank-verification issues. The Customer Area payout account is usable when its status is valid after verification. Creating or viewing an instrument does not establish enabled payout capability or bank receipt.
- **Updates and deletion:** PATCH modifies supplied fields and, in the guide's bank-account update example, retains the transfer-instrument ID, so schedules and requests aimed at that ID remain associated with it. DELETE cannot be undone; future scheduled or on-demand payouts referencing the deleted ID fail. The guide's payout-account rotation sequence is add a new instrument, update schedules or requests, verify receipt, then delete the old one. This is a documented sequence, not evidence that any payout occurred.
- **Company payout accounts:** The platform's payout accounts connect to its liable account for settlement to company bank accounts. The Customer Area path Balances > Payout accounts manages only these platform accounts, not users' transfer instruments; the page mentions adding accounts in additional currencies. It does not establish country/currency eligibility or a particular platform's settlement result.
- Dated examples show test hosts and mixed Legal Entity Management API versions (create curl v3; later operations v4). Check the relevant API Explorer and current account configuration before implementing; these examples do not prove current availability or authorization.

### Detail locators · 2026-09-15

- Definition, two account types, scope and role prerequisites: pinned raw lines 15-40.
- Create fields, owner legalEntityId, location-dependent bank details, response id and pending capability, verification problems: pinned raw lines 47-57 and 343-374.
- GET details and PATCH behavior: pinned raw lines 376-548 and 815-836.
- Irreversible deletion and future payout references: pinned raw lines 838-986.
- Liable-account company payout accounts, Customer Area scope, valid status and rotation sequence: pinned raw lines 988-1017.

### Related · 2026-09-15

- [[adyen-platforms]] — platform-integration concept and reciprocal source route.
- [[source-adyen-docs-platforms-manage-account-holders]] — separate platform user and legal-entity identity.

## Raw Sources

- [[raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/manage-transfer-instruments/2026-09-15|Adyen Manage transfer instruments, captured 2026-09-15]]

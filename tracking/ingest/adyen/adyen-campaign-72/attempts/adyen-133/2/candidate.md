---
title: "Adyen Capital grant request and disbursement updates"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/make-grant-request"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/make-grant-request/2026-12-27.md"
  - "adyen/docs/capital/make-grant-request/2026-09-15.md"
tags: [adyen, capital, platforms, grants, disbursement, webhooks]
---

## Overview

The 2026-12-27 Adyen Capital guide places grant configuration after the user selects a capital offer and before the user accepts the Terms of Service for each business loan or merchant cash advance. Adyen determines the terms type at configuration and pays out after acceptance and approval. Active grant renewal has separate instructions (lines 21, 43, 113–117).

## Key takeaways

The platform needs a Capital-enabled Adyen for Platforms integration, a Balance Platform API key with Capital Configuration and Capital Grant Initiation roles, Capital and Transfer webhook subscriptions, and compliance preparations. The user needs getGrantOffers and receiveGrants. Only one disbursement per grant is allowed (lines 29–39).

POST /grants requires grantAccountId from Adyen and grantOfferId from the selected static offer, including one created from a dynamic offer. Omitting counterparty.balanceAccountId defaults to the account holder’s primary balance account. Without counterparty.transferInstrumentId, funds stay in the balance account. The transfer instrument must belong to the account holder’s legal entity (lines 47–54).

Wait for the asynchronous webhook result. Both the response and configured-grant example show Requested with zero balances. Grant updates can report required actions. SignTermsOfService is available only to platforms in the merchant cash advance pilot. Transfer receipt, authorization and booking are distinct from the transaction webhook reporting payout (lines 88–111, 125–165, 407).

> [!warning] Contradiction
> Conflict between the 2026-09-15 and 2026-12-27 instructions. On 2026-09-15 the user signed before configuration and a successful request prompted Adyen to initiate a transfer (lines 19, 36–37). On 2026-12-27 the user can accept only after configuration for each business loan or merchant cash advance, and payout follows acceptance and approval (lines 21, 37–39, 113–117). December expands balancePlatform.grants.updated to cover status and required-action changes. The SignTermsOfService action is available only to platforms in the merchant cash advance pilot. The renamed paid-in-full example retains the Repaid status (2026-09-15 lines 117–121, 434–466 and 2026-12-27 lines 125–129, 442–474). December adds the static offer ID sources and clarifies that funds remain in the balance account without a transfer instrument ID (2026-09-15 lines 49–52 and 2026-12-27 lines 51–54). The supported-country requirement appears on 2026-09-15 at line 34 and is absent from the 2026-12-27 limitations at line 36. That omission establishes no expansion of eligibility. Integration, credential, capability and webhook prerequisites, compliance preparations, one disbursement per grant, the primary balance account default, asynchronous processing and separate transfer and payout events remain (2026-09-15 lines 27–36, 49, 109–123 and 2026-12-27 lines 29–37, 51, 111, 125–131).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital guide describes submitting a grant request after a user selects an offer and signs the Terms of Service, then observing configuration and funds-transfer updates. A successful request prompts Adyen to initiate a transfer; the `Requested` response and the guide's sample webhooks are not proof that a particular grant was funded or that a bank received money. Renewal of an active grant is routed to a separate guide.

### Key takeaways · 2026-09-15

- Prerequisites are an Adyen for Platforms integration supporting Capital, Balance Platform Capital Configuration and Grant Initiation API roles, user `getGrantOffers` and `receiveGrants` capabilities, subscribed Capital and Transfer webhooks, operation in a supported Capital country/region, Capital compliance steps, a user-selected grant offer, and signed Terms of Service. The page states **one disbursement per grant** at this snapshot; it does not itself enumerate supported countries or establish a user's current eligibility.
- POST `/grants` uses required `grantAccountId` (obtained from Adyen) and `grantOfferId` (selected by the user). The guide describes `counterparty.balanceAccountId` for the receiving account holder's balance account; if omitted, it says the account holder's `primaryBalanceAccount` is used. It separately describes `counterparty.transferInstrumentId` for a transfer instrument belonging to that account holder's legal entity. Do not conflate a balance-account settlement with external bank receipt or infer a universal combination of optional recipient fields from the example.
- The example API response carries grant/counterparty IDs, a `Requested` status and zero balances. POST `/grants` is processed **asynchronously**: the response alone does not establish final configuration or payout; wait for actual webhook results.
- The guide maps `balancePlatform.grants.created` to grant configuration; transfer-created and transfer-updated events to received, authorised and booked transfer stages; `balancePlatform.transaction.created` to the described payout to a balance account or payment instrument; and a later `balancePlatform.grants.updated` to repayment/reconfiguration/write-off updates. Keep these event subjects and stages distinct. Its configured-grant sample still has `Requested` status and zero balances, so neither that sample nor a booked-transfer example alone proves funds reached the user.
- The webhook JSON blocks are **test illustrations**, not one coherent transaction trace. The incoming transfer examples show a positive 2025 amount, while the “Grant paid out” transaction example has a negative amount, 2023 booking/creation dates and a 2025 value date. Those differences prevent treating the snippets as an actual matched payout or a universal sign/date convention. Verify a real case with its own grant, transfer and transaction records; this page provides no bank-receipt proof.

### Detail locators · 2026-09-15

- Opening and `## Requirements`: offer/ToS order, roles, capabilities, webhooks, country gate and one-disbursement limit.
- `## 1. Configure a grant`: POST recipient and required grant/offer IDs, test request/response and asynchronous `Requested` boundary.
- `## 2. Get updates`: grant, transfer and transaction webhook event map and reception/acceptance requirement.
- Five tab examples under `## 2`: configured grant, transfer received/authorised/booked, payout transaction and repaid grant; compare their subjects, signs and dates before joining.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept.
- [[source-adyen-docs-capital-terms-of-service]] — separately documented acceptance prerequisite.
- [[source-adyen-docs-capital-grant-lifecycle-and-status]] — grant-status reference.
- [[adyen-platforms]] — platform and balance-account context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/make-grant-request/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/make-grant-request/2026-09-15|Adyen Capital disburse-a-grant guide (fetched 2026-09-15)]]

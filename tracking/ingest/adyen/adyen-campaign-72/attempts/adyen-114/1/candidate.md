---
title: "Adyen Capital account structure and resources"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/account-structure-resources"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/account-structure-resources/2026-12-27.md"
  - "adyen/docs/capital/account-structure-resources/2026-09-15.md"
tags: [adyen, capital, platforms, account-structure, grants]
---

## Overview

The December 27 guide limits Adyen Capital to merchant accounts with an Adyen for Platforms integration connected to a balance platform. The Capital API calls each business loan or merchant cash advance a grant. It represents the funds Adyen pays out and the repayment or fulfillment conditions (lines 25 and 44).

## Key takeaways

The platform can onboard users, request capabilities, view available offers, and pay out and manage loans and advances. It must create a legal entity, verified bank transfer instrument, supporting document, account holder and balance account for each user. The account holder must link to the main legal entity and balance account. The balance account holds user funds. The verified bank account can receive Capital funds (lines 27–40).

Adyen creates one grant account per currency to track what it still expects to receive across active grants. It holds no funds (lines 57–63).

At payout, Adyen creates one reference per grant. It tracks total, principal and fee. Principal means the loan principal or advance amount. The reference stays Active until full loan repayment or full advance fulfillment, then closes as Repaid. For advances, the total represents purchased sales Adyen has yet to receive. The user does not owe that total as repayment (lines 67–73).

> [!warning] Contradiction
> Conflict with applying the earlier repayment description to every grant. On 2026-09-15, lines 30–32, 44 and 67–71 described grant offers, payouts and management, with the user repaying the grant until the reference closed as Repaid. On 2026-12-27, lines 30–32 and 44 identify capital offers and distinguish business loans from merchant cash advances under the API term grant. Lines 69–71 clarify that principal can mean the advance amount, Repaid means full fulfillment for advances, and the advance total represents purchased sales still to be received, not a sum the user must repay. The negative EUR 11,000 example still moves toward zero. Both captures retain the integration and user resource requirements (lines 25–40), a grant account that holds no funds and tracks one currency (lines 57–63), and one reference per paid-out grant (line 67). December describes the aggregate as active grants where September said outstanding grants (line 57 in each). The wording does not establish a change in calculation or a product launch date.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Capital account-structure page was last modified 2026-01-02 and captured 2026-09-15. It maps ordinary Adyen for Platforms user resources to Capital-specific grant-account and grant-reference resources. The page describes accounting and resource roles for offering financing; the existence of a resource or example balance does not prove a user's eligibility, grant payout, legal ownership beyond the stated relationships, or completed repayment.

### Key takeaways · 2026-09-15

- The page says Capital is currently available only to merchant accounts with an Adyen for Platforms integration connected to a balance platform. Its foundational user resources are a legal entity containing organization details for verification, a verified-bank-account transfer instrument for grant payouts, supporting documents for legal-entity or instrument checks, an account holder linked to the user's main legal entity and balance account to specify capabilities, and the user's balance account where funds are held and financial activities pass. These roles are different from the platform's liable balance account and from a Capital grant account.
- Adyen creates a **grant account** in the balance platform to track its total outstanding grant receivables. The page explicitly says this account **does not hold funds**. Each grant account has one currency; multiple grant currencies require multiple grant accounts. Its `CG...` identifier and EUR 55,000 illustration for five EUR 10,000 grants with EUR 1,000 fees each describe a sample receivable total, not cash held or a live outstanding amount.
- Adyen creates a **grant reference** with a one-to-one relationship to a grant when that grant is paid out. The reference tracks total, principal and fee balances for that grant, has `Active` status until fully repaid, and then `Repaid`. Its `GR...` identifier and the example negative EUR 11,000 balance for EUR 10,000 principal plus EUR 1,000 fee, decreasing toward zero, illustrate this reference's sign convention. Do not equate its signed balance with the non-funds grant-account example or infer actual debt settlement from the illustration.
- Resource creation and verification are prerequisites to an integration, not proof of eligibility or grant execution. This page describes a verified transfer instrument as a grant payout destination; the broader Capital overview also describes possible balance-account funding. Do not treat this source alone as an exclusive destination rule. Follow the offer, capability, terms, grant-request and payout evidence for a particular user and environment.
- The grant-reference lifecycle is a resource description. It does not specify the timing or evidence needed to confirm a live disbursement, bank receipt, repayment booking, or final contractual discharge; those require transaction and grant-lifecycle records.

### Detail locators · 2026-09-15

- `## Adyen for Platforms structure`: balance platform prerequisite and legal entity, transfer instrument, supporting document, account holder, balance account roles.
- `## Capital structure` / `### Grant account`: non-funds receivable account, per-currency rule, CG identifier and illustrative total.
- `### Grant reference`: one-to-one per paid-out grant, outstanding total/principal/fee, Active-to-Repaid states, GR identifier and negative-balance example.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital product concept.
- [[adyen-platforms]] — parent platform context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/account-structure-resources/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/account-structure-resources/2026-09-15|Adyen Capital account structure (last modified 2026-01-02; captured 2026-09-15)]]

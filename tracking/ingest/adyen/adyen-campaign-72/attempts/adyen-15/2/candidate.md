---
title: "Adyen manage account structure"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/account/manage-account-structure"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/manage-account-structure/2026-12-27.md"
  - "adyen/docs/account/manage-account-structure/2026-09-15.md"
tags: [adyen, account-structure, merchant-account, account-groups, customer-area]
---

## Overview

Adyen’s Customer Area guide covers online payments integrations. Merchant account request and closure procedures depend on account creation date. The guide directs in-person, platform and marketplace integrations to separate resources (lines 27–41, 131–136).

## Key takeaways

Either Merchant admin or Merchant additional merchant accounts can request a merchant account in test or live. For accounts created before November 2026, the request form offers no option to select an existing legal entity or create a new one. For merchant accounts created from November 2026, start at company level, enter a unique reference and default settlement currency, then select an existing entity or create one. New entities require additional country-specific information. Adyen may request corrections. Live activation follows screening. Test activation is automatic (lines 34–49, 51–129).

Closure requires Merchant admin. For merchant accounts created from November 2026, contact Support in either environment. For earlier accounts, request closure at merchant level. Processing and charges stop on the first day of the selected month. The stated six months of access from the last transaction conflicts with both examples. Reports, chargeback defense and refunds remain available during that period. Permanent closure ends access (lines 35, 131–159).

Group creation and editing require company access and Manage Merchant Account Groups. Grant user access separately. Company payment lists cover accessible merchant accounts, merchant lists only the selected account. Merchant admins can inspect changes and their authors under Settings > Audit trail (lines 35, 161–225).

> [!warning] Contradiction
> Conflict between the 2026-09-15 requirement for both company-account request roles (lines 26–31) and the 2026-12-27 requirement for either Merchant admin or Merchant additional merchant accounts (lines 34–35). The earlier form specified a desired account code, channel and payment methods, and allowed renaming only before processing any transactions (2026-09-15, lines 33–48). December distinguishes accounts created before November 2026, which lack a legal entity choice, from merchant accounts created from November 2026, which use a unique reference, default settlement currency and existing or new legal entity. It distinguishes live screening from automatic test activation (2026-12-27, lines 37–129). Omission of the renaming restriction does not establish permission to rename an account after processing transactions. The earlier Merchant admin Customer Area closure procedure now applies to merchant accounts created before November 2026. For merchant accounts created from November 2026, Merchant admins must contact Support in test or live (2026-09-15, lines 50–63, 2026-12-27, lines 35, 131–145). Both captures give conflicting access dates for the Customer Area procedure. Six months from January 1 or June 30 does not match August 1 or December 1 respectively (2026-09-15, lines 65–77, 2026-12-27, lines 147–159). Group permissions, separate access grants and account views remain consistent (2026-09-15, lines 79–144, 2026-12-27, lines 35, 161–216). December adds explicit online payments scope and Merchant admin audit trail instructions (2026-09-15, lines 19–26, 146–149, 2026-12-27, lines 25–35, 218–225).

## Related

- [[adyen]] · [[adyen-account-structure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Customer Area guide explains how to request a new merchant account, request closure of a merchant account, create or edit account groups, and switch between company and merchant account views. It is a 2024-last-modified page captured 2026-09-15. The interface steps and stated lifecycle do not establish that any specific request was approved or a real account changed. See [[adyen]] and [[adyen-account-structure]].

### Key takeaways · 2026-09-15

- **Request merchant account:** At company-account scope, the user needs both `Merchant admin` and `Merchant additional merchant accounts` user roles. The form asks for a desired account code, ecommerce or POS channel, and initial payment methods before **Submit**. The page says the merchant-account name can later be changed only if no transactions have been processed through it. Submission is a request, not proof of approval or a ready account; payment methods may be added later through a separate guide.
- **Request closure:** A `Merchant admin` user switches to the target merchant account, chooses a requested inactivation month and reason, and selects **Request Closure**. The page says the account becomes inactive on the first day of that month, at which point it no longer processes transactions and Adyen stops charging for it. This is consequential and time-dependent; the button itself is not evidence that closure has completed.
- **After inactivation:** The guide states that access to an inactive account lasts six months **from its last transaction date**, rather than from inactivation. However, its examples conflict with that rule: a January 1 last transaction leads to an August 1 access end date (seven months), while a June 30 last transaction leads to December 1 (about five months). Do not derive a guaranteed cutoff from either example; confirm the specific account's access end date with Adyen. During the remaining access period users can view/download reports, defend chargebacks and process refunds. After permanent closure, these actions and account access are no longer available.
- **Account groups:** Creating or changing group membership requires the `Manage Merchant Account Groups` user role and company-account access. A user selects merchant accounts and creates a group, or uses **Move to group**, **Remove from group**, or **Create a group from selection**. The page then points to separately granting users access to the new group; creating a group does not itself prove that any user has been granted access.
- **View scope:** The Customer Area account switcher selects company or merchant level. Company-level payment lists show payments for merchant accounts the user can access, while merchant-level lists show only the selected merchant account. This access-filtered UI view is not a legal-entity, merchant-of-record, or payout-ownership determination.

### Detail locators · 2026-09-15

- Lines 15–24: page's four management routes.
- `## Request a new merchant account`, lines 26–48: both company-account roles, form fields, name-change limit, and request submission.
- `## Delete a merchant account`, lines 50–77: closure role, request, timed inactivation, transaction stop, last-transaction-based access window, and permanent loss of access.
- `## Create an account group`, lines 79–101: group access purpose, role/company prerequisite, group creation, separate user grant.
- `## Edit an account group`, lines 103–127: role/company prerequisite and membership actions.
- `## Switching between accounts`, lines 129–144: access-filtered company versus merchant views.

### Related · 2026-09-15

- [[adyen-account-structure]] — account hierarchy and reciprocal management source route.
- [[source-adyen-docs-account-account-structure]] — company, merchant, group and optional POS store hierarchy.
- [[adyen-api-access]] — distinct API-credential account scope; this page's roles are Customer Area user roles.

## Raw Sources

- [[raw/adyen/docs/account/manage-account-structure/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/manage-account-structure/2026-09-15|Manage account structure, captured 2026-09-15]]

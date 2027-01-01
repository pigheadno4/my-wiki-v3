---
title: "Adyen Capital disbursement configuration management"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/manage-disbursements"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/manage-disbursements/2026-12-27.md"
  - "adyen/docs/capital/manage-disbursements/2026-09-15.md"
tags: [adyen, capital, grants, disbursements, repayment]
---

## Overview

The 2026-12-27 Adyen Capital guide covers inspecting grant disbursements, changing daily deductions and retrieving manual transfer details after the platform configures a grant and Adyen pays it out. Only one disbursement per grant is allowed (lines 21–39).

## Key takeaways

The platform needs an Adyen for Platforms integration supporting Capital, setup with Adyen, compliance with Capital guidelines and a Balance Platform API key with Capital Configuration and Capital Grant Initiation roles. The user needs getGrantOffers and receiveGrants, must select a capital offer and sign the Terms of Service (lines 29–39).

GET /grants/{grantId}/disbursements lists records. The example distinguishes the disbursement id from grantId, accountHolderId and balanceAccountId (lines 41–81).

PATCH /grants/{grantId}/disbursements/{disbursementId} changes the percentage of the user's daily net captured volume that Adyen withholds. Both path IDs are required. The example supplies repayment.basisPoints, although the table leaves repayment unmarked (lines 113–139).

Manual transfers are limited to the US and supported European markets including the UK for business loans, and the UK alone for merchant cash advances. GET the same individual disbursement path to share the dedicated collection account with the user. Adyen recommends the user's verified bank account as the origin but accepts transfers from any bank account subject to financial-crime checks (lines 194–243).

> [!info] Documentation changes
> On 2026-09-15, the guide described the platform as having disbursed a grant, required a supported region and grouped unscheduled repayments under Europe, the UK and the US (lines 27–38). On 2026-12-27, the platform configures the grant and Adyen pays it out. The revised guide limits manual transfers for business loans to the US and supported European markets including the UK, and for merchant cash advances to the UK alone (lines 29–39, 196–200). The missing general region requirement does not establish broader Capital eligibility. December adds the verified-origin recommendation and conditional acceptance of transfers from any bank account (line 202). September's incoming net volume becomes daily net captured volume withheld by Adyen, with the same PATCH path and repayment.basisPoints example (2026-09-15 lines 112–138, 2026-12-27 lines 113–139). Both retain one disbursement per grant, the two GET routes and the UnscheduledRepayment collection type (2026-09-15 lines 33, 40–44, 193–236, 2026-12-27 lines 34, 41–45, 194–243).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Capital guide describes retrieving an existing grant's disbursement records, changing a particular disbursement's scheduled-repayment percentage, and retrieving bank-account details assigned for unscheduled repayment. It assumes a grant has already been disbursed; this page does not create a grant or disbursement. Its example GET/PATCH responses and TEST API URLs are documentation, not evidence of a particular user's funding, a booked repayment, an updated live configuration, a bank payout or final debt balance. See [[adyen]], [[adyen-capital]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Prerequisites and limit:** The guide requires a Platforms integration with Capital enabled, Balance Platform API credential with Capital Configuration and Grant Initiation roles, user account-holder getGrantOffers and receiveGrants capabilities, a supported region, prior offer selection/Terms signature and at least one disbursed grant. It says currently only one disbursement per grant is allowed, while multiple disbursements are future work. Unscheduled repayments are available only for users operating in Europe, the UK and the US in this snapshot. These stated prerequisites do not prove any real user has them.
- **Read disbursement record:** GET /grants/{grantId}/disbursements uses the grant ID and returns disbursement records containing a distinct disbursement ID, account-holder ID, receiving balance-account ID, minor-unit amount, fee, balances, repayment basis points and fundsCollections. Keep the grant, disbursement, account holder and receiving balance account identifiers distinct. The illustrative response has negative principal/fee balances; it is a sample, not a live user debt calculation.
- **Change repayment percentage:** PATCH /grants/{grantId}/disbursements/{disbursementId} changes the repayment configuration's basis points for the percentage of incoming net volume deducted toward the grant. The guide lists grantId and disbursementId as path parameters; the repayment request object is shown without a required marker in this page's table, although the example supplies it. Changing this setting affects future repayment configuration, not the original disbursement amount or a new bank transfer. Verify the accepted response and later state for a real user; the example does not prove a configuration was changed.
- **Unscheduled-repayment account:** GET the specific grant/disbursement to inspect fundsCollections, where UnscheduledRepayment carries account identification such as an IBAN that can be shared with the user. This is an account for paying **back** a grant, not proof of where grant proceeds were paid or that an unscheduled repayment was sent or booked. Its availability is region-qualified above.

### Detail locators · 2026-09-15

- Page purpose, prerequisites, one-disbursement limit and region condition: pinned raw lines 15–38.
- Grant-level disbursement GET, identifiers and sample amount/balances: pinned raw lines 40–110.
- Per-disbursement repayment-configuration PATCH, request table and illustrative response: pinned raw lines 112–191.
- Specific-disbursement GET and unscheduled fundsCollections bank details: pinned raw lines 193–236.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept and reciprocal source route.
- [[adyen-platforms]] — parent Platforms integration.

## Raw Sources

- [[raw/adyen/docs/capital/manage-disbursements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/manage-disbursements/2026-09-15|Adyen manage-disbursements guide, captured 2026-09-15]]

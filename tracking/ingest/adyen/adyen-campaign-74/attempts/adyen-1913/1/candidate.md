---
title: "Adyen for Platforms Giving donation campaigns"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/donations"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/donations/2026-12-27.md"
  - "adyen/docs/platforms/donations/2026-09-15.md"
tags: [adyen, platforms, giving, donations, campaigns]
---

## Overview

Adyen for Platforms lets a platform manage account-holder donation campaigns in the Customer Area or through the Management API, which also supports user self-service. Online and in-person donations use the purchase payment method in a separate transaction. Adyen says it covers all fees and settles the full donation directly to the nonprofit’s bank account (2026-12-27, lines 23–31).

## Key takeaways

Campaigns require a nonprofit, account holders, channels, at least one store per channel and donation options. A platform acting for users can include up to 400 account holders. Each store can join only one active campaign at a time (lines 35–41).

New campaigns are inactive and can be edited or deleted. Starting requires a separate action. Active campaigns remain editable, have no expiry date and cannot restart once ended. Changes apply immediately online. Terminal timing follows the separate configuration guidance (lines 45–47).

Shopper eligibility depends on region, currency and payment method. Nonprofit selection depends on account-holder legal entity country and industry. Unapproved nonprofits require onboarding. Currencies vary by nonprofit, and Singapore fundraising requires a local nonprofit (lines 31, 51–76).

Payment method support varies by channel and flow (lines 78–100). Terminals require software 1.109 or later, with some requirements starting at 1.110. One-step combined round-up and fixed amounts require at least 1.124. SFO1 one-step requires at least 1.125 (lines 104–119).

> [!info] Documentation changes
> On 2026-09-15, line 47 said terminals picked up campaign edits and status changes at their next maintenance call, usually overnight. On 2026-12-27, line 47 refers to the usual terminal configuration process without specifying a schedule. Both captures retain immediate online updates. The revised wording establishes neither an overnight guarantee nor a change in actual terminal timing. The 2026-09-15 guide named the Customer Area Nonprofit library and API lookup (line 51). The 2026-12-27 guide adds the Giving > Nonprofit library menu path and retains API lookup (line 51). Both captures retain the separate donation and settlement model, campaign limits, lifecycle, eligibility and terminal requirements (2026-09-15 and 2026-12-27, lines 23–45, 53–100 and 104–122).

## Related

- [[adyen]] · [[adyen-giving]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms Giving overview describes how a platform can offer its users online or point-of-sale donation campaigns for their shoppers. A shopper's donation uses the purchase payment method but is a separate transaction; Adyen says it settles the full donation directly to the nonprofit's bank account and covers its fees. The page explains account-holder campaigns, eligibility and terminal support, then routes to separate setup and channel implementation guides. It does not document an actual donation, settlement or bank receipt. See [[adyen]], [[adyen-platforms]] and [[adyen-giving]].

### Key takeaways · 2026-09-15

- **Actors and campaign scope:** The platform can manage campaigns for its users in Customer Area or use Management API calls to build user self-service. In this Platforms integration, campaigns are created for account holders. Creation needs a nonprofit, participating account holders, online and/or in-person channels, at least one store for each channel, and donation options such as fixed amounts or round-up. The page caps a campaign set up on behalf of users at 400 participating account holders, and a store can belong to only one active campaign at a time. Account holder, store, shopper and nonprofit have distinct roles; the donation is separate from the purchase.
- **Lifecycle and timing:** A new campaign is inactive; starting it is a separate action. Active campaigns can be edited, but ended campaigns cannot restart and campaigns have no expiry date. Online edits/status changes take effect right away, while in-person terminals take them on their next maintenance call, usually overnight. Do not equate a saved campaign with an active shopper prompt.
- **Eligibility:** Shoppers are asked only where the shopper's region, currency and payment method support Giving. The available pre-approved nonprofit list depends on an account holder's legal-entity country and industry; unapproved nonprofits need onboarding. Supported currencies also vary by nonprofit, and the page's dated method table distinguishes online from in-person one-step and two-step flows. Check the current combination rather than treating the tables as account-specific enablement. The captured region note restricts Singapore fundraising to local nonprofits.
- **Terminal versions and evidence:** The table lists Giving-capable models and feature combinations. It requires terminal software 1.109 or later generally, with some models/features needing 1.110 or later; combined round-up plus fixed amounts in a one-step flow needs 1.124 or later, and the SFO1 one-step row says 1.125 or later. These are dated documented support conditions, not proof that a device is updated or a campaign is running. Follow the separate online or in-person implementation guides and donation insights/reporting route for detailed processing and outcome checks.

### Detail locators · 2026-09-15

- Separate donation, full nonprofit settlement claim and platform/user management routes: pinned raw lines 15-31.
- Campaign inputs, 400-account-holder maximum, store exclusivity and irreversible end: pinned raw lines 33-47.
- Nonprofit compatibility/onboarding, supported regions/currencies and Singapore note: pinned raw lines 49-76.
- Payment-method/channel support table: pinned raw lines 78-100.
- Terminal model/feature/version matrix and next-step routes: pinned raw lines 102-142.

### Related · 2026-09-15

- [[adyen-giving]] — main Giving concept and reciprocal source route.
- [[adyen-platforms]] — platform/user context.
- [[source-adyen-docs-platforms-donations-create-manage-campaigns]] — campaign setup and lifecycle detail.
- [[source-adyen-docs-platforms-online-payments-donations-online]] — separate online implementation route.
- [[source-adyen-docs-point-of-sale-donate]] — related POS Giving route.

## Raw Sources

- [[raw/adyen/docs/platforms/donations/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/donations/2026-09-15|Adyen Giving donation campaigns, captured 2026-09-15]]

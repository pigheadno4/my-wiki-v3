---
title: "Create and manage Adyen Giving campaigns for platform account holders"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/donations/create-manage-campaigns"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/donations/create-manage-campaigns/2026-12-27.md"
  - "adyen/docs/platforms/donations/create-manage-campaigns/2026-09-15.md"
tags: [adyen, platforms, giving, donations, campaigns]
---

## Overview

The 2026-12-27 Adyen for Platforms guide covers Giving campaigns for account holders online, in person or across both channels. Platforms can use Customer Area or the Management API and build a self-service interface for users. Campaign status alone establishes no shopper donation or settlement (lines 21–23, 406–430, 689–693).

## Key takeaways

The platform model requires API-only online payments with Checkout API v67 or later, or Terminal API or Standalone with terminal software 1.109 or later. Some terminals or features require 1.110 or later. Check roles, nonprofit onboarding, payment method, region, currency and terminal model. Each campaign permits up to 400 account holders. Each store can participate in only one active campaign at a time (lines 31–44).

The platform selects account holders and a cause for the whole campaign, then stores by channel. A store must match the channel and at least one participating holder and cannot process payments for any omitted holder. Creation leaves the campaign inactive (lines 128–163, 272–287, 337–342).

Online checkout controls when shoppers see the offer. In-person purchases and donations remain separate transactions. Gift card payments suppress the prompt. Offline donations fail even if the purchase proceeds (lines 50–89).

Only inactive or active campaigns can be edited. Customer Area saves apply immediately online. Terminal and API edit timing remains unspecified. Activation and ending are irreversible. Only never-started campaigns can be permanently deleted (lines 418–421, 574–608, 668–713).

> [!warning] Contradiction
> Conflict within both captures affects terminal configuration. The interaction sequence places card presentation before the one-step donation prompt, while the API field description places it afterward (2026-09-15 lines 66–78 and 290, 2026-12-27 lines 68–80 and 292). Both describe one fixed amount alongside round-up on screen but permit one or two fixed amounts in the API configuration (2026-09-15 lines 104–112 and 287–289, 2026-12-27 lines 106–114 and 289–291). Both campaign list examples show 60000 ms despite field tables specifying 5–15 seconds and a 10-second default (2026-09-15 lines 294–295 and 516–517, 2026-12-27 lines 296–297 and 518–519). The examples do not establish a supported 60-second setting.
>
> The changed guidance concerns edits saved through Customer Area. On 2026-09-15 line 418, the guide said terminals picked up changes at their next maintenance call, usually overnight. On 2026-12-27 line 420, the guide refers to the usual terminal configuration process without specifying timing. Both retain immediate online updates for Customer Area saves and restrict editing to inactive or active campaigns. Neither API editing section specifies propagation timing (2026-09-15 lines 572–606, 2026-12-27 lines 574–608). The revision establishes no change in actual terminal speed.
>
> The earlier summary of the 2026-09-15 guide misleadingly grouped account-holder IDs and stores as settings configured per sales channel. Both API creation tables and examples place accountHolderIds at campaign level, with storeIds inside each configured online or inPerson object (2026-09-15 lines 270–285 and 308–323, 2026-12-27 lines 272–287 and 310–325). Customer Area likewise adds account holders before selecting the nonprofit, cause and channels, then selects stores separately by channel (2026-09-15 lines 126–148, 2026-12-27 lines 128–150). The earlier summary also understated store eligibility. Matching the channel and at least one included account holder is insufficient if the store processes payments for any omitted account holder. Both captures explicitly exclude such stores (2026-09-15 line 284, 2026-12-27 line 286).

## Related

- [[adyen]] · [[adyen-giving]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms guide describes how a platform sets up and manages Giving campaigns for its account holders in Customer Area or through the Management API, and how it may build its own UI for user self-service. A campaign links participating account holders and their channel-specific stores to an onboarded nonprofit cause, for online payments, in-person payments, or both. It covers campaign configuration and lifecycle; the linked online and in-person guides cover shopper payment and donation handling. See [[adyen-giving]] and [[adyen-platforms]]. A created or active campaign does not prove that any shopper donated or that funds settled.

### Key takeaways · 2026-09-15

- Scope is Adyen for Platforms with a platform model. The documented online route is API-only on Checkout API v67 or later; the in-person route is Terminal API or Standalone with terminal software v1.109 or later, with some terminals/features requiring v1.110 or later. Management API campaign requests need the “Management API - Campaign Management read and write” API-credential role; Customer Area viewing uses “Donation campaigns viewer” and creating, starting, editing or ending uses “Donation campaigns manager.” An onboarded or pre-approved nonprofit, supported region/currency/payment method and applicable terminal model are prerequisites. The campaign is capped at 400 account holders; a store can be in only one active campaign at a time.
- The platform selects an available nonprofit and cause for the account holders, then configures account-holder IDs and stores per sales channel. API creation uses the selected cause ID, campaign name and platform-required account-holder IDs; the channel objects identify eligible stores and donation type. Stores must match the channel and at least one included account holder. The pinned field tables specify required/conditional settings and minor-unit fixed amounts. Creation returns a campaign ID and initially `inactive` status; it does not activate the campaign.
- Online campaigns can offer fixed amounts or round-up; pre-checkout donation presentation requires the API-only integration and is implemented in the online payment flow, not as a campaign setting. In-person campaigns can offer fixed amounts, round-up or a combination, and choose one-step or two-step card presentation. Both in-person choices remain separate payment and donation transactions. The terminal does not prompt after gift-card payment, and a donation cannot complete offline even when the underlying payment proceeds offline.
- Management API listing is per account holder and may filter `inactive`, `active` or `ended` campaigns. Editing is allowed for inactive or active campaigns; adding an account holder requires compatibility with the nonprofit cause by legal-entity country and industry, and PATCH arrays must contain all entries to retain. Online edits take effect right away; in-person terminals receive them on their next maintenance call, usually overnight. Status cannot be patched directly.
- Activating `inactive` to `active` and ending `active` to `ended` are one-way transitions: the guide does not allow reverting active to inactive or reactivating an ended campaign. Only an inactive, never-started campaign may be permanently deleted. A successful status response reports campaign state, not donation or payment outcome; the separate payment/donation guides and their outcome evidence are required for those claims.

### Detail locators · 2026-09-15

- Scope, integration/role/nonprofit prerequisites, eligibility, 400-account-holder and one-active-campaign-per-store limits: pinned raw lines 15–42.
- Online and in-person interaction flows, terminal and offline behavior, and donation-type choices: pinned raw lines 44–106.
- Customer Area account-holder, nonprofit, channel, store, currency and initial-status sequence: pinned raw lines 114–161.
- API nonprofit/cause lookup and creation schema, field requirements, minor-unit amounts, test example and inactive result: pinned raw lines 163–400; use field tables at lines 270–295, not the sample response as a universal guarantee.
- Customer Area lifecycle and terminal edit propagation: pinned raw lines 402–419; account-holder list/status lookup: lines 430–452.
- Compatibility precheck, PATCH array replacement and status restriction: pinned raw lines 572–586; status transitions, repeat-status response and 422 failures: lines 666–691; irreversible deletion restriction: lines 693–711.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-giving]]
- [[adyen-platforms]]
- [[adyen-index]]

## Raw Sources

- [[raw/adyen/docs/platforms/donations/create-manage-campaigns/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/donations/create-manage-campaigns/2026-09-15|Platform Giving campaign management snapshot (2026-09-15)]]

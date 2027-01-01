---
title: "Adyen Platforms manage account holders"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/manage-account-holders"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/manage-account-holders/2026-12-27.md"
  - "adyen/docs/platforms/manage-account-holders/2026-09-15.md"
tags: [adyen, platforms, account-holders, verification]
---

## Overview

The December 27, 2026 Adyen for Platforms guide covers account holders in the Configuration API and Customer Area. An account holder represents a platform user and links their legal entities, balance accounts and capabilities. The liable account holder is associated with the platform company's legal entity (lines 21–25, 368–370).

## Key takeaways

Create a legal entity before POST /accountHolders. For sole proprietorships use the owner's individual legal entity ID. Save the holder ID and monitor balancePlatform.accountHolder.updated for capability verification results (lines 29–45, 272–276, 324).

GET /accountHolders/{id} returns holder details and capabilities. The Customer Area details page shows verification deadlines (lines 338–344, 374, 550–603). To request additional capabilities, PATCH /accountHolders/{id} with requested set to true under each selected capability and supply requestedLevel if required. Customer Area requests and enablement changes require Manage account holder capabilities. Check allowed, enabled, verificationStatus and problems separately (lines 1405–1449, 1764–1794).

API suspension disables payout capabilities while linked balance accounts and payment instruments remain active. API reactivation requires suspended status and excludes Adyen suspensions. Holders cannot be deleted. For permanent closure, empty every balance account, close non-primary accounts before the primary, then close the holder (lines 25, 849–853, 1111–1115, 1372–1382).

The Customer Area provides capability audit history and legal-entity KYC checks. Unsuccessful checks require remediation. Rejection is final (lines 2096–2118, 2126–2160).

> [!warning] Contradiction
> Conflict persists between the capability request introductions, examples and responses. On 2026-09-15, curl, Java, PHP, Go, Python, Ruby and TypeScript requested receivePayments without a level (lines 1296–1371, 1434–1534). C# v14.4.0 and Node JavaScript v16.2.0 already requested withdrawFromAtm at medium (lines 1373–1432). On 2026-12-27, curl and all eight SDK request examples show withdrawFromAtm at medium (lines 1455–1734). Both introductions name receivePayment and both responses show receivePayments with requested true, allowed false and verificationStatus pending (2026-09-15 lines 1292, 1536–1558 and 2026-12-27 lines 1451, 1736–1758). Neither response establishes an ATM capability outcome. Both guides require the Manage account holder capabilities role for Customer Area requests and instruct the operator to select a capability and its level if applicable before submitting it for Adyen's approval (2026-09-15 lines 1261–1281 and 2026-12-27 lines 1420–1440). Both API procedures tell the platform to set requested to true for the selected capability and supply requestedLevel if required (2026-09-15 lines 1283–1290 and 2026-12-27 lines 1442–1449). The test examples establish no universal medium level, removal of receivePayments or change in eligibility. Both disable examples target sendToTransferInstrument but show receivePayments in the response (2026-09-15 lines 1603–1614, 1845–1859 and 2026-12-27 lines 1803–1814, 2080–2094).
>
> The summary of the 2026-09-15 capture incorrectly distinguished account holders categorically from the platform's liable account holder. The liable account holder is itself an account holder associated with the platform company's legal entity (2026-09-15 lines 19, 334–340, 485–495 and 2026-12-27 lines 21, 368–374, 550–560).
>
> The September summary also grouped verification deadlines with Customer Area and GET results. Both guides document deadlines on the Customer Area details page. The holder GET describes holder details and capabilities, and a separate GET lists balance accounts. Neither capture establishes that these GET routes return verification deadlines (2026-09-15 lines 304–310, 340, 485–538 and 2026-12-27 lines 338–344, 374, 550–603).
>
> The September summary understated the KYC documents tab requirement by referring to respective roles. Both captures require both View KYC documents and Download KYC documents for tab access, then describe viewing or downloading as role-dependent (2026-09-15 lines 1923–1925 and 2026-12-27 lines 2158–2160).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms guide (last modified 2023-03-28; captured 2026-09-15) describes account-holder operations through the **Configuration API** and Customer Area. An account holder is the platform-user API resource linking legal entities, balance accounts and capability information. It is distinct from the underlying legal entity, its balance accounts and the platform's liable account holder; the guide does not itself prove a merchant's legal role, live eligibility, verification, payment or payout. See [[adyen]] and proposed [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Create and view:** Create a legal entity first, then POST an account holder with its legal-entity ID; for a sole proprietorship, the page specifies the owner's individual legal-entity ID. The response includes a distinct account-holder ID and default capability object; save the ID to match later webhooks, create a balance account and update the holder. Creation is part of broader onboarding and verification, not approval. Customer Area and GET routes show holder status, linked legal entities, separate balance accounts, capabilities and verification deadlines. The liable account holder is related to the platform company's legal entity, not a synonym for each seller holder.
- **Update and status:** PATCH can update an account holder, with changing its primary balance account shown as an example. Holders cannot be deleted. API suspension disables **payout capabilities** while related balance accounts and payment instruments remain active. API reactivation is limited to a holder currently suspended by the platform; the guide says an Adyen-suspended holder cannot be reactivated through that API. Status-change webhooks cover platform and Adyen-initiated updates. Do not infer all linked resources are disabled by suspension.
- **Permanent close:** To close a holder, first bring **each balance account to zero** by payout or transfer if necessary, close non-primary balance accounts before the primary, then set the account holder status to Closed. The guide also permits closing a balance account while retaining an active holder. These are consequential instructions, not an authorization to operate on a real account; completion of a transfer or bank payout is not established by the page.
- **Capabilities:** `requested`, `allowed`, `enabled` and `verificationStatus` convey different states. A request goes to Adyen for approval; the example response has requested true, allowed false and pending verification, so a request is not permission to use the capability. Customer Area request and enable/disable actions require the **Manage account holder capabilities** role. Audit-log viewing requires **View capabilities audit trail**.
- **KYC and access:** The Customer Area shows a legal-entity KYC summary/timeline and documents. Its legal-entity statuses include awaiting data, in review, verified, unsuccessful and rejected; **Rejected** is described as final. Viewing/downloading KYC documents requires respective roles and privacy care; searching an individual's legal-entity name/email requires **View account holders PII**. These status views are historical source descriptions, not a particular person's current compliance proof.
- API URLs and SDK examples in the raw use **test** environments and named library versions; they are illustrations rather than live-operation evidence. The page does not establish country- or entity-type-specific eligibility beyond its stated sole-proprietorship ID rule.

### Detail locators · 2026-09-15

- Resource identity, create prerequisite, API examples, response ID/default capabilities and webhook: pinned raw lines 15–290.
- View/search, liable account holder and distinct balance accounts: pinned raw lines 292–538.
- PATCH primary balance account and suspend/reactivate effects: pinned raw lines 540–1211.
- Destructive close ordering and zero-balance prerequisite: pinned raw lines 1213–1223.
- Capability state/request/enable roles and examples: pinned raw lines 1225–1859.
- Capability audit log, KYC status, documents and access roles: pinned raw lines 1861–1939.

### Related · 2026-09-15

- [[adyen-platforms]] — proposed platform account-holder and balance-platform hub owned by the campaign foundation worker; this entry requests a reciprocal link only.
- [[adyen-account-structure]] — Adyen company/merchant account hierarchy, a separate account model from the platform account holder.

## Raw Sources

- [[raw/adyen/docs/platforms/manage-account-holders/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/manage-account-holders/2026-09-15|Adyen Manage account holders, captured 2026-09-15]]

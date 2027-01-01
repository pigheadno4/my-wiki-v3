---
title: "Dynamic financing offers | Adyen Capital"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/get-grant-offers/dynamic-offers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/get-grant-offers/dynamic-offers/2026-12-27.md"
  - "adyen/docs/capital/get-grant-offers/dynamic-offers/2026-09-15.md"
tags: [adyen, capital, dynamic-offers, grant-offers, financing]
---

## Overview

The 2026-12-27 Adyen Capital guide explains how platforms retrieve up to three dynamic offers based on an account holder’s processing history, calculate preliminary terms and create a static offer after user confirmation. Business loans have 90-, 180- or 360-day repayment terms. UK-only merchant cash advances have estimated fulfillment periods of 90 or 180 days (lines 21–26, 50, 54–61).

## Key takeaways

Platforms need a Capital-enabled Adyen for Platforms integration, a Balance Platform API key with Capital Configuration and Grant Initiation roles, the user’s getGrantOffers capability, Capital webhook subscriptions and a compliant amount-selection UI (lines 36–52).

GET /dynamicOffers requires accountHolderId. Use contractType to distinguish loan from cashAdvance. Both use businessFinancing. Offers last seven days. Replacement depends on continued qualification and the range may change (lines 46–48, 69–104).

POST /dynamicOffers/{dynamicOfferId}/calculate provides informational terms only. After confirmation, POST /dynamicOffers/{dynamicOfferId}/grantOffer creates a legally binding offer for UI review. Both require an in-range amount in minor units and matching currency. In both Test and Live, calculate allows 120 requests per minute and grantOffer allows 30 requests per minute. Failed requests count toward each endpoint’s limit (lines 192–214, 284–306).

Never display maximum days or repayment thresholds for cash advances, even when returned. Grant initiation requires the static offer ID (lines 159, 244–247, 335–340, 395, 444–446).

> [!warning] Contradiction
> Conflict within both captures’ static offer examples remains unresolved. The request specifies EUR 500000 minor units but the response shows EUR 250000 (2026-09-15 lines 271–284, 303–312 and 2026-12-27 lines 311–324, 343–352). These examples cannot establish how a requested amount maps to the returned offer.
> 
> The 2026-09-15 guide described variable 90-, 180- and 360-day repayment terms as a limited pilot requiring contact with Adyen and listed only loan as contractType (lines 19–26, 92). The 2026-12-27 guide retains those loan terms, omits the pilot notice and adds UK-only cashAdvance offers with estimated 90- or 180-day fulfillment periods (lines 21–26, 50, 74, 95–103). The omission does not establish general availability or an end to access restrictions.
> 
> September’s preliminary and static offer displays included maximum repayment terms and thresholds (2026-09-15 lines 158, 206–209, 248, 297–300). December restricts those fields to loans and prohibits displaying them for advances even when the API or webhook supplies them (2026-12-27 lines 159, 194–196, 246–247, 286–288, 339–340, 395, 444–446).
> 
> September described daily deductions against incoming net volume and explained subscriptions in the notification section (2026-09-15 lines 206, 297, 338–343, 405). December specifies net captured volume, calls the advance percentage a daily earnings deduction and lists Capital webhook subscription among requirements (2026-12-27 lines 40, 244, 337, 378–383, 445). The wording alone does not establish a change in actual deductions.
> 
> Both guides retain seven-day validity, conditional replacement, informational calculation and a separate static offer ID for grant initiation. In both Test and Live, calculate allows 120 requests per minute and grantOffer allows 30 requests per minute. Failed requests count toward each endpoint’s limit (2026-09-15 lines 40–47, 156–169, 246–259, 295 and 2026-12-27 lines 41–48, 192–207, 284–299, 335).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Capital guide, captured 2026-09-15, explains a three-step API flow from a **dynamic amount range** through an informational preliminary calculation to a **static formal offer** for a selected amount and repayment term. Variable 90/180/360-day terms are expressly in a **limited-availability pilot** requiring access through an Adyen contact. These offer states are distinct from Terms of Service acceptance, grant initiation, disbursement and repayment. See [[adyen-capital]].

### Key takeaways · 2026-09-15

- A Capital-supporting Adyen for Platforms integration, a Balance Platform API key with Capital Configuration and Grant Initiation roles, and the user's `getGrantOffers` capability are listed. The platform must follow Capital compliance guidance and build a UI for selecting an amount within the user's range. The page gives no country list or proof that any specific account holder qualifies or has pilot access. [Raw: lines 19–49]
- `GET /dynamicOffers?accountHolderId=...` can return **up to three** dynamic offers based on processing history, each with its own range and repayment term; `financingType` currently supports `businessFinancing`. The response describes minimum/maximum amount, `startsAt`/`expiresAt`, contract type and estimated/maximum term days. Higher amounts are described as **typically** associated with longer terms, not guaranteed. The selected amount must remain in that user's returned range, though the UI may apply custom increments. A dynamic offer is described as valid for seven days; after expiry a new one is generated only **if the holder still qualifies**, possibly with a changed range. [Raw: lines 24–28, 40–47, 62–101]
- When the user selects an amount/term, `POST /dynamicOffers/{dynamicOfferId}/calculate` uses an amount in minor units and currency matching the dynamic offer. The UI must display preliminary selected amount, daily repayment basis points, 30-day threshold, fees, estimated/maximum term and validity period. This calculation is **informational only and cannot initiate a grant**. The captured rate limit is 120 requests/minute in Test and Live, counting failures. [Raw: lines 156–210]
- After user confirmation, `POST /dynamicOffers/{dynamicOfferId}/grantOffer` with in-range amount and matching currency creates a static offer with definitive terms for UI review; the page calls it a formal, legally binding offer. The returned **static offer ID**, separate from the dynamic-offer ID, is used in the later grant request. This endpoint's captured Test/Live limit is 30 requests/minute including failed requests. A created static offer, or a webhook announcing one, does not prove the user accepted terms, that a grant was approved or that money moved. [Raw: lines 246–301, 338–343, 395–408, 455–467]
- Dynamic and static creation have distinct webhook types and payload grains. The examples are TEST illustrations, not a live user's offer: the static-offer request example submits `EUR 500000` minor units while the displayed response shows `EUR 250000`; do not use that pair as a verified request/response amount mapping. [Raw: lines 271–335, 338–453]

### Detail locators · 2026-09-15

- Pilot, prerequisites, rates, amount range and seven-day conditional replacement: raw lines 19–49.
- Dynamic-offer GET fields and illustrative TEST range payload: raw lines 51–154.
- Preliminary calculation request/fields, informational boundary and rate: raw lines 156–244.
- Static offer request, definitive terms/ID, rate and inconsistent example amounts: raw lines 246–335.
- Dynamic versus static creation webhooks and separate Terms/grant next steps: raw lines 338–467.

### Related · 2026-09-15

- [[adyen-capital]] — Capital offer and grant lifecycle context
- [Manage user capabilities](https://docs.adyen.com/capital/manage-user-capabilities) — linked capability prerequisite
- [Capital Terms of Service](https://docs.adyen.com/capital/terms-of-service) — subsequent acceptance route
- [Make grant request](https://docs.adyen.com/capital/make-grant-request/) — subsequent grant/disbursement route

## Raw Sources

- [[raw/adyen/docs/capital/get-grant-offers/dynamic-offers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/get-grant-offers/dynamic-offers/2026-09-15|Adyen Capital dynamic financing offers — collected 2026-09-15]]

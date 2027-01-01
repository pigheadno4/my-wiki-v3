---
title: "Adyen · FSA/HSA healthcare payments with IIAS · online"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/enhanced-scheme-data/fsa-hsa"
raw_files:
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/fsa-hsa/2026-12-27.md"
tags: [adyen, fsa-hsa, docs]
---

## Overview

Adyen’s online Checkout guide explains how to accept US-issued Visa and Mastercard Flexible Spending Account (FSA) and Health Savings Account (HSA) cards for eligible Everyday Health Products. You use the Inventory Information Approval System (IIAS) to identify eligible purchases and send healthcare amounts for issuer auto-substantiation. In-person payments have a separate guide (lines 17–23, 42–48, 65–71).

## Key takeaways

The limited-release integration requires the advanced flow on Checkout API v72 or later and support for partial authorizations. Contact your Adyen account team to enable both FSA/HSA payments and partial authorizations. Everyday Health Products require SIG-IS IIAS certification and this integration. Implement an IIAS using the SIG-IS Eligible Product List, complete the applicable assessment and certification with your acquirer, and maintain an archive for IRS audits. Direct Medical Services businesses on healthcare-only MCCs and pharmacies or drug stores using the 90% Rule do not send healthcare data. The applicable program and registration requirements depend on business type and MCC (lines 31–38, 46–55).

Check card eligibility before showing FSA/HSA options. With API-only checkout, send the first eight card digits to `/cardDetails` and inspect `brands[].healthcare` for each brand. With advanced-flow Components or Drop-in on adyen-web 6.41.0 or later, check all `onBinLookup` entries in `supportedBrandsRaw`, since variants can differ, and pass the signal to your server. Look for `healthcare` set to `true`. Treat a missing flag as ineligible for that entry (lines 75–97, 114–134, 136–158).

You determine eligible amounts from your inventory and the SIG-IS Eligible Product List. Adyen does not calculate them. For an eligible card, include `enhancedSchemeData.healthcare` in `/payments` to signal IIAS intent and set `additionalData.allowPartialAuth` to `true` on every FSA/HSA payment. With Components or Drop-in, your server adds these fields after `onSubmit`. Adyen forwards IIAS data to the scheme and the issuer auto-substantiates the eligible amount. The shopper’s benefit provider may still request proof later (lines 35, 44, 65–71, 162–175).

Use integer minor units in the top-level payment currency. The required `totalHealthcareValue` must be positive and no greater than `amount.value`. The optional prescription, vision prescription, dental and other medical amounts together must not exceed that healthcare total. Adyen validates before authorization and rejects violations with HTTP 422 `InvalidFieldWithReason`. Correct the amounts and resubmit (lines 275–285, 291–309).

Read `/payments` response `resultCode`. `Authorised` means full authorization. `PartiallyAuthorised` means the issuer authorized only the available amount. Read `additionalData.authorisedAmountValue` in minor units and collect the remainder, for example by asking the shopper for another payment method. Follow the applicable action for other results (lines 213–243).

To confirm the card product after payment, first enable the card product ID field under Developers > Additional data in the Customer Area. Check `additionalData.cardProductId` in the AUTHORISATION webhook for Visa `J3` or Mastercard `MPX` or `MHB` (lines 245–273). Test cards and expected scenarios for full authorization, partial authorization and invalid amounts appear at lines 311–330.

> [!info] Scope and limitations
> Card eligibility and valid healthcare amounts do not establish business certification. The December 27 guide distinguishes programs by business type and MCC but gives no list of excluded MCCs or specific processing outcome for an ineligible business submitting otherwise valid healthcare data (lines 34–38, 46–48, 291–309).

## Related

- [[adyen]] · [[adyen-fsa-hsa]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/fsa-hsa/2026-12-27|December 27, 2026 snapshot]]

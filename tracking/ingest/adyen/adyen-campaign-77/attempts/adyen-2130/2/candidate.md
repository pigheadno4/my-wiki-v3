---
title: "Adyen · FSA/HSA healthcare payments with IIAS · in person"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/alternative-payment-methods/fsa-hsa-payments"
raw_files:
  - "adyen/docs/point-of-sale/alternative-payment-methods/fsa-hsa-payments/2026-12-27.md"
tags: [adyen, fsa-hsa, docs]
---

## Overview

Adyen’s US in-person guide explains how to identify Flexible Spending Account (FSA) and Health Savings Account (HSA) cards through Terminal API card acquisition. Your POS app uses an Inventory Information Approval System (IIAS) to identify eligible healthcare products. The guide covers payment for those products and separate collection of outstanding balances (December 27, lines 17–27, 43–49, 57–83).

## Key takeaways

For the US IIAS program, your business must be SIG-IS-certified. Businesses using Direct Medical Services or the 90% Rule do not need this integration. Supported cards are US-issued Visa and Mastercard. Adyen processes FSA/HSA payments only over those networks, even for cards co-badged with a US Debit network. Use Terminal API with terminal software 1.136.3 or later, complete the applicable SIG-IS setup, contact your Adyen account manager for enablement and ensure your integration supports partial authorizations (lines 23–39, 65–67).

Your POS app must check inventory against the SIG-IS Eligible Product List, calculate eligible and ineligible totals and make separate payments for the two groups. Adyen does not determine product eligibility or calculate these amounts. Collect payment for ineligible items using another payment method. Standard referenced and unreferenced refund flows apply without additional FSA/HSA requirements (lines 41–55, 71–83).

After the shopper presents a card, request card acquisition. Save the TimeStamp and TransactionID from POIData.POITransactionID. Decode Response.AdditionalResponse if it contains Base64-encoded JSON. With Result set to Success, healthcareIndicator=true identifies an FSA/HSA card if any brand qualifies. Your POS app need not select a brand. An absent indicator can mean a non-healthcare card or an unreachable backend. The response never returns healthcareIndicator=false. Store staff ask the shopper how they want to proceed if the response does not identify an FSA/HSA card. For a regular payment with the acquired card, include PaymentData.CardAcquisitionReference and omit healthcare fields. If the shopper wants another card, cancel the acquisition and acquire the new card (lines 61–72, 85–110, 141, 183–190).

Validate healthcare amounts in the POS app before requesting payment. Include the acquisition reference, the eligible total in PaymentTransaction.AmountsReq.RequestedAmount and the healthcare fields plus AllowPartialAuthorisation in SaleData.SaleToAcquirerData. The positive healthcare.totalHealthcareValue must equal the requested amount converted to minor units. Include each applicable prescription, vision, dental and other medical sub-amount in minor units, including on healthcare follow-ups. Their sum cannot exceed the healthcare total. Adyen validates amounts before authorization and declines invalid amounts. The guide gives Base64-encoded JSON and form-encoded examples (lines 194–245, 247–276). Each request’s ServiceID must be unique for that terminal within the last 48 hours (lines 99, 208, 505).

Payment Result of Success means the issuer approved the full eligible amount and AuthorizedAmount matches RequestedAmount. For Partial, alert store staff that the shopper has not paid the full amount even though the terminal displays a warning. If the shopper abandons the purchase because they do not want to pay the balance, cancel the authorization to release the hold. Configure a capture delay so cancellation can occur before capture (lines 318–327).

To collect an eligible balance, subtract PaymentResult.AmountsResp.AuthorizedAmount from the initial PaymentTransaction.AmountsReq.RequestedAmount and acquire the next card. If acquisition identifies an FSA/HSA card, make a healthcare payment for the balance. Your POS app determines the remaining applicable sub-amounts because the partial response supplies only totals. Their sum must not exceed the new healthcare.totalHealthcareValue. Otherwise, make a regular payment with AllowPartialAuthorisation, omit healthcare fields and include the new acquisition reference when acquisition was performed. Follow-up Response.Result of Success confirms payment of the remaining amount. Keep any ineligible items separate (lines 478–495, 513–520, 564).

For Failure, inspect Response.ErrorCondition and the refusalReason in decoded AdditionalResponse. Refusal with InvalidFieldWithReason does not identify the invalid amount. Check and correct the amounts before retrying. UnreachableHost with Failed to go online means the terminal cannot reach Adyen. The terminal blocks the healthcare payment without saving it for later. Refusal with Issuer unavailable means the FSA/HSA card cannot be used for this payment. In either availability failure, have the POS app alert staff so they can offer another payment method (lines 51–53, 329–335).

The listed test cards require manual key entry enabled on the test account and CardAcquisitionTransaction.ForceEntryMode set to Keyed on the acquisition request. The guide uses amounts ending in 139 to trigger partial authorization in test and lists expected results for approvals, declines and blocked payments (lines 611–646).

> [!info] Scope and limitations
> US in-person FSA/HSA payments cannot use Store and Forward or offline EMV. If the terminal cannot reach Adyen’s backend, it blocks the transaction without saving it for later. Payments without healthcare fields retain standard offline behavior (December 27, lines 51–53, 329–332).

## Related

- [[adyen]] · [[adyen-fsa-hsa]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/alternative-payment-methods/fsa-hsa-payments/2026-12-27|December 27, 2026 snapshot]]

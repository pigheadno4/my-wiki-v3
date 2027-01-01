---
title: "Adyen · SIG-IS registration and certification for FSA/HSA payments"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/enhanced-scheme-data/fsa-hsa/sig-is-setup"
raw_files:
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/fsa-hsa/sig-is-setup/2026-12-27.md"
tags: [adyen, fsa-hsa, docs]
---

## Overview

Adyen’s guide explains how to determine whether your US business needs SIG-IS registration under the 90% Rule, certification under the Inventory Information Approval System (IIAS), or neither to accept FSA/HSA card payments. It covers online and in-person acceptance, Adyen’s verification role, ongoing eligibility and decline troubleshooting. Separate guides cover the technical integrations (lines 19–23, 31–48, 52–58, 152–177).

## Key takeaways

The guide assumes an Adyen integration in the US accepting online or in-person card payments. The SIG-IS programs cover US-issued Visa and Mastercard FSA, HSA and Health Reimbursement Arrangement (HRA) cards. For registration or certification, create or sign in to a SIG-IS membership account and obtain Adyen’s acquirer values (lines 29–34).

Choose by business type and merchant category code (MCC). For Direct Medical Services on a healthcare-only MCC, issuers assess eligible transactions by MCC. You need neither SIG-IS registration nor an integration change (lines 38–46).

The 90% Rule applies to drug stores and pharmacies on MCC 5912 or 5122 where prescription medications and eligible over-the-counter products account for at least 90% of each qualifying store’s gross sales. Contact your Adyen account team before proceeding with a different MCC. Register each qualifying business separately through Access IIAS Forms > 90% Opt-In, select Adyen as acquirer, attest to the threshold and submit. No additional technical integration is required (lines 43, 60–75, 89–91).

Use Customer Area > Settings > Payment methods or the Account Configuration report for registration values. Do not guess them. The Mastercard ICA and Visa BIN correspond to Adyen’s Acquirer BIN for each scheme, and the Card Acceptor ID (CAID) corresponds to the MID. Adyen reviews the registration within a few business days. If approved, the business appears on the SIG-IS 90% merchant locator. For declines, check that MCC, ICA, Visa BIN and CAID exactly match authorization messages, then check annual attestation and membership (lines 79–93, 163–167, 179–187).

For real-time item-level substantiation of prescription or eligible over-the-counter purchases, IIAS requires certification and an online or in-person FSA/HSA integration. Implement an IIAS that uses the SIG-IS Eligible Product List and inventory eligibility flags, generates the required payment data and maintains an audit archive. Send the eligible total and applicable sub-amounts with each payment. Your checkout or POS app must identify eligible cards through online BIN lookup or an in-person card acquisition request and support partial authorizations (lines 31, 44, 48, 97–108).

A SIG-IS-certified inventory and POS vendor allows simplified TPS Merchant Certification. For an in-house checkout or an unlisted solution, complete the full IIAS Self-Assessment and testing checklist. Both paths use Access IIAS Forms > IIAS/TPS Self-Assessment and require selecting Adyen as acquirer. For self-assessment, coordinate testing with your POS vendor and Adyen, verify all IIAS fields in a test transaction before submission and upload the completed checklist as a PDF (lines 110–141).

Adyen reviews the submission and conducts or confirms testing. After approval, Adyen obtains the Visa Merchant Verification Value (MVV) and Mastercard Assigned ID (MAID), which takes about 10 to 14 business days. Locations go live when these Transaction Control Numbers are loaded. After go-live, remove any previous 90% Rule registration and keep the monthly Eligible Product List current. The guide says IIAS merchants must retain itemized sales receipts for five years for possible IRS audits of FSA cardholders (lines 143–150).

For IIAS declines, verify certification, receipt of both numbers from Adyen, their inclusion in authorization messages and their loading at any gateway you use. Check the POS vendor’s IIAS fields, weekly BIN file, monthly Eligible Product List, partial authorization indicator and any Rx or vision Rx subtotals sent (lines 169–177).

Re-attest annually under the 90% Rule. Missing re-attestation causes removal from that program and FSA/HSA card declines. Both programs require active SIG-IS membership. SIG-IS invoices annually and removes you from all programs if payment is 50 or more days past due (lines 152–157).

> [!info] Scope and limitations
> The December 27 guide distinguishes ordinary US Adyen card acceptance from the additional FSA/HSA integration required only for IIAS. Direct Medical Services on a healthcare-only MCC also bypasses SIG-IS registration, while qualifying 90% Rule businesses must register (lines 31–32, 38–48).

## Related

- [[adyen]] · [[adyen-fsa-hsa]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/fsa-hsa/sig-is-setup/2026-12-27|December 27, 2026 snapshot]]

---
title: "Adyen · Meal vouchers in Europe"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/industries/markets/europe-meal-vouchers"
raw_files:
  - "adyen/docs/industries/markets/europe-meal-vouchers/2026-12-27.md"
tags: [adyen, meal-vouchers, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to accept employer-funded, regulated meal vouchers through European online and in-person payments integrations. It covers supported issuers, sales channels, processing networks and activation requirements in Belgium, Finland, France, Germany, Luxembourg, Spain and Switzerland (lines 19–30, 38–57).

## Key takeaways

Employees can use meal vouchers for eligible goods and services. National rules govern eligible categories and spending limits. You must onboard and contract with each issuer whose cards you want to accept. Depending on the country and network, you also need issuer registration of your merchant ID (MID) or national authorization. The issuer declines payments for an unregistered MID or an ineligible merchant category code (MCC) (lines 19, 29–36).

For ecommerce, Adyen recommends accepting either meal vouchers or gift cards because combining them complicates the integration. Scheme vouchers travel over a global card scheme and non-scheme vouchers over a specific voucher network. This affects split-tender options. Check the country and brand rows for channel restrictions, including French Edenred and Belgian Pluxee over Intersolve, both listed for point of sale only (lines 34, 42–57).

In Belgium, identify the voucher types that match your inventory. A single card can carry separate balances for different voucher types, but an Adyen terminal can accept only one type. For multiple types, set up separate Customer Area stores per type with separate terminals. Belgian-issued Edenred, Monizze and Pluxee vouchers can only be used in Belgium (lines 61–84).

For Belgian activation, check that stores use country code BE and sign agreements for each store before submitting the issuer’s template. Send Edenred its template with your Mastercard MID and identify Adyen as your payment provider. Edenred confirms activation. For online split tenders on Edenred meal vouchers, ask your Adyen contact to enable partial authorizations (lines 88–107). Send Monizze and Pluxee templates to your Adyen Account Manager and await activation confirmation from Adyen. For Pluxee, the guide stresses enabling both Intersolve and Visa. Include your Visa MID so Pluxee can allowlist it for co-branded cards (lines 109–148).

In France, shoppers can spend up to EUR 25 per day and cannot use meal vouchers on Sundays or public holidays. Obtain CNTR authorization and the associated CONECS card and MID, sign agreements with each desired issuer and register your MIDs with them. Where applicable, ask your Adyen contact to enable Conecs on your merchant account (lines 164–180).

In Finland, contact Edenred to register your MID for each store. In Germany, Luxembourg and Spain, contact each relevant issuer for per-store MID registration. Issuers decline payments from unregistered MIDs (lines 150–160, 184–218). For Swiss Lunch Check (BonCard), sign an agreement with Lunch Check and ask your Adyen contact to enable Intersolve (lines 220–233).

> [!info] Scope and limitations
> The December 27 guide recommends choosing either meal vouchers or gift cards for ecommerce. It describes shared API operations as theoretically possible and does not establish a technical prohibition on accepting both or a date for resolving the complexity (line 34).

## Related

- [[adyen]] · [[adyen-meal-vouchers]]

## Raw Sources

- [[raw/adyen/docs/industries/markets/europe-meal-vouchers/2026-12-27|December 27, 2026 snapshot]]

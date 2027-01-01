---
title: "Adyen · Payment methods available in your Customer Area"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/add-payment-methods/available-on-customer-area"
raw_files:
  - "adyen/docs/payment-methods/add-payment-methods/available-on-customer-area/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide lists payment methods you can request in the live Customer Area. It distinguishes local legal entity requirements, direct setup and setup completed by Adyen Support, and identifies the additional information needed for each request. Some requirements depend on the payment channel, settlement currency or payment method variant (lines 17–25, 35–42, 74–83 and 137–158).

## Key takeaways

First check the linked requirements for adding payment methods and follow the linked request procedure. A Yes under direct setup means you can configure the method in the Customer Area. A No means your request opens a case for Adyen Support to complete setup. None under additional details means the request needs no extra information. Entity requirements remain separate (lines 19–25).

For Cartes Bancaires, in-person stores must be in France, while ecommerce requires neither an EU nor a French entity. French merchants must enter their SIRET. For other merchants the field is optional. If you lack a SIRET, Adyen requests a virtual one from Cartes Bancaires. The method remains Pending for up to five business days during this process. Adyen activates it automatically when Cartes Bancaires returns the virtual SIRET. eftpos requires an Australian entity and allows Customer Area setup only for in-person payments. Contact Support for ecommerce. In-person girocard requires a German entity. Ecommerce has no local entity requirement and is available only through Apple Pay girocard (lines 35–42).

You do not need to add Apple Pay or Google Pay for in-person payments. For Apple Pay setup, provide the merchant name and either shop websites for Adyen’s certificate or the merchant identifier for your own certificate. Adyen automatically sets up variants for schemes configured on the merchant account or store. Google Pay setup asks for the Google Pay Merchant ID. GrabPay requires a local entity for SGD or MYR settlement but not USD settlement (lines 66–67, 82–85).

For PayPal, Adyen sends an activation link to the email address you supply, which need not be your PayPal business address. Use it within seven days to give Adyen permission to process transactions on your PayPal account. Match the capture flow configured in PayPal. SALE, the recommended default, authorizes and captures immediately. AUTH allows immediate or later capture after authorization. Contact PayPal support before enabling recurring payments. Switching from AUTH to SALE prevents both capture and refund of transactions made before the switch. Switching from SALE to AUTH preserves capture but prevents refunds of those earlier transactions (lines 88–96).

Bizum generally requires a Spanish entity, although some local banks accept an EU entity. Check your bank’s conditions. You need a commercial agreement with your local bank and the merchant and terminal IDs from your acquiring bank. For Swish, a Swedish entity is required. Enter the Swish number from your bank agreement and make sure the bank connects it to Adyen’s technical supplier certificate 9875158603 (lines 110–111 and 129).

Afterpay for the US, Canada, New Zealand and Australia uses Support setup and asks for a merchant support URL and AUD, CAD, NZD or USD. UK Clearpay allows direct setup and asks for a merchant support URL and GBP. Both prefer a dedicated support URL and accept a generic website if shoppers can find your contact details there (lines 139–140 and 145–146).

For Klarna Pay Later, Pay Over Time and Pay Now, provide a public support email for invoices and a private dispute email also used for Merchant Portal access. Select EU, US, AU or a combination. You need a merchant ID for each region and each company. A merchant account or store with a different legal entity, support email or branding needs a separate ID. Processing USD and CAD on the same merchant account requires separate US and Canadian North America IDs. Optional auto capture requires an immediate capture delay in merchant settings or, with manual delay, sending `captureDelayHours` set to `0` (lines 147–151).

For Oney, select France, Spain or Italy and specify whether the shopper or you pay the interest fees. Customer Area setup covers three, four or six installments, with six available only in Spain. Contact Support for ten or twelve installments (lines 153–158). ACH Direct Debit requires a US bank account even though no local entity or additional request details are required. Adyen Support completes setup (lines 21–23 and 179–183).

The remaining tables cover US debit cards (lines 53–58), mobile payments and TWINT logo specifications (lines 168–175), cash methods (lines 185–197), and vouchers, prepaid cards and gift cards, including Givex credentials specific to each currency and store or merchant account (lines 199–217).

> [!info] Scope and limitations
> The December 27 guide describes requests in the live Customer Area. Direct setup does not guarantee immediate activation. For example, Cartes Bancaires can remain Pending for up to five business days while Adyen obtains a virtual SIRET. The guide links to general prerequisites without establishing eligibility for a particular account (lines 17–25 and 35–36).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/add-payment-methods/available-on-customer-area/2026-12-27|December 27, 2026 snapshot]]

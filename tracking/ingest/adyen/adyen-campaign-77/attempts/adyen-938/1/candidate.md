---
title: "Adyen · Bank Transfer Web Drop-in"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/bank-transfer/web-drop-in"
raw_files:
  - "adyen/docs/payment-methods/bank-transfer/web-drop-in/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Bank Transfer to an existing Web Drop-in integration using Sessions or Advanced flow. It covers virtual bank account selection, recurring payments, simulated transfers and live setup.

## Key takeaways

For either flow, add Bank Transfer in your Customer Area before beginning. Importing BankTransfer individually for tree shaking is optional (lines 35–37, 47–55, 97–99 and 103–111).

Sessions requires Checkout API v68 or later. No Bank Transfer-specific parameters are needed when creating a payment session (lines 35–43).

Advanced requires additional-action handling. In /payments, set paymentMethod.type to bankTransfer_IBAN and supply the shopper’s two-letter ISO countryCode. Adyen offers localized virtual accounts for Germany, France and the Netherlands, with a Netherlands virtual account by default for other country codes. Supply returnUrl even though the shopper is not redirected to their bank and back. The maximum length is 1,024 characters (lines 97–99 and 115–123). The v72 test request and Received response are examples (lines 125–148 and 478–498).

Both flows support tokenization through the initial payment. Adyen strongly recommends asking the shopper for explicit permission for future recurring payments. Subsequent tokenized EUR payments are processed as SEPA Direct Debit and require paymentMethod.type set to sepadirectdebit (lines 59–73 and 502–516).

To simulate a transfer, make a test payment, open Payments > Offers in the test Customer Area, select the payment and choose Promote this offer to sale. This converts the offer to a payment. Simulated settlement runs once daily. Check the AUTHORISATION webhook. Before accepting live Bank Transfer payments, contact Adyen Support to add the method in your live Customer Area (lines 77–87 and 520–530).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 Advanced Web Drop-in guide. The requirements specify handling action.type await (line 98), while the example /payments response shows action.type bankTransfer with resultCode Received (lines 478–495). The guide does not reconcile these values or establish which one will be returned for a particular payment.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/bank-transfer/web-drop-in/2026-12-27|December 27, 2026 snapshot]]

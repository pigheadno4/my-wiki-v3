---
title: "Adyen · Bank Transfer Web Component"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/bank-transfer/web-component"
raw_files:
  - "adyen/docs/payment-methods/bank-transfer/web-component/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Bank Transfer to an existing Web Components integration using Sessions or Advanced flow. It covers virtual bank account details, recurring payments, simulated transfers and live setup.

## Key takeaways

For either flow, add Bank Transfer in your Customer Area before starting and initialize the Web Component with the `BankTransfer` class (lines 35–37, 65–77, 115–117 and 121–133).

Sessions requires Checkout API v68 or later. Import `BankTransfer` from Adyen Web. No Bank Transfer-specific parameters are needed in `/sessions` or in the Component configuration (lines 35–61).

Advanced requires an integration prepared to handle an additional action. The requirements specify `action.type` as `await`, while the example response shows `bankTransfer` (lines 115–117 and 500–520). For the initial Bank Transfer `/payments` request, specify `paymentMethod.type` as `bankTransfer_IBAN`, the shopper’s two-letter ISO country code in `countryCode` and a `returnUrl` of at most 1,024 characters. The URL is required even though the shopper is not redirected to their bank and back. Germany, France and the Netherlands have localized virtual accounts. Other country codes default to a Netherlands virtual account (lines 137–145 and 157–169).

Both flows support creating a token through the initial payment for subsequent recurring payments. If you intend to make future recurring payments, Adyen strongly recommends asking the shopper for explicit permission. Transparency about the payment schedule and amount reduces the risk of chargebacks. For subsequent tokenized EUR recurring payments, set `paymentMethod.type` to `sepadirectdebit` because these transactions are processed as SEPA Direct Debit (lines 81–95 and 524–538).

To simulate a transfer, make a test payment, select it under Payments > Offers in the test Customer Area and choose Promote this offer to sale. This converts the offer to a payment. Simulated settlement runs once a day. Check the `AUTHORISATION` webhook. Before accepting live Bank Transfer payments, contact Adyen Support to add the method in your live Customer Area (lines 97–107 and 540–550).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 Advanced Web Component guide. The requirements specify `action.type` as `await` (line 116), but the example `/payments` response shows `action.type` as `bankTransfer` with `resultCode` set to `Received` (lines 500–520). The guide does not reconcile these values or establish which action type every integration will receive.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/bank-transfer/web-component/2026-12-27|December 27, 2026 snapshot]]

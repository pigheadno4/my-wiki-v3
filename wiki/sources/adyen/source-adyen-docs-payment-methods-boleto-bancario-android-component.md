---
title: "Adyen · Boleto Bancário Android Component"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/boleto-bancario/android-component"
raw_files:
  - "adyen/docs/payment-methods/boleto-bancario/android-component/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Boleto Bancário, an offline payment method, to an existing Android Components integration using Sessions or Advanced flow. It covers the Android Component, flow-specific server requests, voucher handling and reconciliation testing (lines 17–27, 174–194, 342–374).

## Key takeaways

For either flow, add Boleto Bancário in your Customer Area before beginning. Sessions requires an existing Sessions Android Components integration and Checkout API v68 or later. Advanced requires an existing Advanced Android Components integration configured to handle the additional `voucher` action (lines 31–37, 194–202).

Use `BoletoComponent`. With Jetpack Compose, import both the `boleto` and `components-compose` modules and use a distinct Component key for each screen or payment session. Generate a new key when resetting the Component. Without Compose, the examples import `boleto` and attach the Component to a view. Sessions obtains the payment method from `checkoutSession`, while Advanced selects it from the `/paymentMethods` response. The submit button is visible by default and the email-copy controls are hidden by default (lines 65–172, 206–315).

Send `shopperName` with first and last names, `billingAddress` and the shopper’s CPF or CNPJ in `socialSecurityNumber` in `/sessions` for Sessions or `/payments` for Advanced. Advanced also requires `paymentMethod.type` set to `boletobancario` (lines 41–49, 319–328).

The optional payment due date is `deliverAt` for Sessions and `deliveryDate` for Advanced. Use ISO 8601 in UTC. The shopper has five days by default and can pay on the next working day if the due date falls on a weekend or national holiday. Optional `shopperEmail` is used to send a copy of the payment form. If you supply `shopperStatement`, state that you do not accept payments above or below the original amount or after the due date. An empty statement receives default Portuguese instructions, including processing the order only after payment confirmation and an amount match (lines 50–61, 329–340).

The Advanced `/payments` response includes `PresentToShopper`, a PSP reference and a `voucher` action with the PDF download link, expiry, issuing bank, barcode reference and amount due. The voucher is payment information and does not establish that the shopper has paid (lines 342–358).

For either flow, simulate payment and test reconciliation in the test Customer Area under Payments > Offers. Select the pending Boleto’s PSP reference and choose Promote this offer to a sale. Pending and expired Boletos appear under Offers. Paid Boletos, including manually promoted test offers, appear under Payments > Payment list. Before accepting live payments, submit a Boleto Bancário request in the live Customer Area (lines 174–192, 356–374).

> [!info] Scope and limitations
> The December 27 Android Components guide specifies Checkout API v68 or later for Sessions. The Advanced requirements specify voucher-action handling and give no Checkout API minimum. The two flows also use different due-date fields (lines 31–37, 50, 194–202, 329).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/boleto-bancario/android-component/2026-12-27|December 27, 2026 snapshot]]

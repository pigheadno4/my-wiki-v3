---
title: "Adyen · Best practices when accepting meal vouchers"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/industries/markets/europe-meal-vouchers/best-practices"
raw_files:
  - "adyen/docs/industries/markets/europe-meal-vouchers/best-practices/2026-12-27.md"
tags: [adyen, meal-vouchers, docs]
---

## Overview

Adyen’s guide explains how to accept European meal vouchers online and in person, from issuer registration and product eligibility checks to handling insufficient balances. It distinguishes single-branded vouchers routed through Intersolve or Conecs from Mastercard co-branded vouchers and describes network-specific online refund limits.

## Key takeaways

Register your MIDs with each issuer before accepting its vouchers. For single-branded vouchers, obtain national authorization where required, ask your Adyen contact to enable the network on your merchant account and contract with each issuer. For Mastercard co-branded vouchers, determine which voucher types are legally applicable at each store and register your Mastercard MID separately for each type with each issuer (lines 30–48).

National rules determine eligible product categories. Issuers decline payments if the MID is unregistered for the voucher type or the MCC is ineligible. Check basket items. Online, show only voucher types and brands applicable to the products and store country, identify the eligible portion of mixed baskets and supply accurate product categories if sending order lines. Present each brand separately through Drop-in or Components, even for co-branded vouchers, so the payment follows the correct network and acquirer path. Keep voucher details out of the standard card form. In person, separate eligible and ineligible items before payment (lines 50–81).

Prepare to collect any shortfall with another payment method. For in-person payments, verify that your POS supports multiple tenders for one transaction. Online partial payments work only for single-branded non-scheme vouchers routed through Intersolve or Conecs. Partial authorization is a separate option for both channels, subject to issuer support (lines 83–98).

For Mastercard co-branded vouchers, ask Adyen Support to enable online partial authorizations. To handle an insufficient balance, request the full eligible amount with `additionalData.allowPartialAuth` set to `true` on Checkout API `/payments` or the `AllowPartialAuthorisation` tender option in Terminal API `SaleData.SaleToAcquirerData`. Check the response. Full authorization needs no follow-up. For partial authorization, request the remainder using another payment method, include the partial authorization parameter and use a reference that connects the authorizations for reconciliation. If the payment is declined because the balance is insufficient, ask the shopper to retry with a lower voucher amount before collecting the remainder (lines 100–128).

For the listed Intersolve vouchers, including Monizze, Pluxee in Belgium and Lunch Check in Switzerland, check funds first. Tell the shopper how much the voucher can cover and what remains. Request the available balance or the full purchase amount if funds are sufficient, then let the shopper choose another method for any remainder (lines 130–140, 234–238). Stored Value API `/checkBalance` applies only to non-scheme vouchers in either channel. Check `currentBalance` for available funds. The guide identifies Checkout API `/paymentMethods/balance` online and Terminal API `BalanceInquiry` in person as options for Mastercard co-branded vouchers. Check `balance` and `PaymentAccountStatus.CurrentBalance`, respectively. The Stored Value v46 and Checkout v72 test requests are examples using Monizze (lines 134–191, 193–232).

In person, print the voucher amount and, if the issuer supports it, the remaining balance. Online, explain known decline reasons and next steps. For insufficient funds, suggest a lower voucher amount and another method for the remainder. For ineligible products, identify the affected items. Resolve unregistered MIDs during onboarding without asking the shopper to act. Adyen receives only a generic card decline for an unregistered MID and cannot identify that underlying reason from the response. A generic decline alone does not establish insufficient funds (lines 35, 240–256).

Online, save voucher tokens for recurring or saved payments only with explicit issuer support. Most voucher types do not support recurring payments. Refund to the original voucher whenever possible because issuer rules or regulations may prohibit another method. Use the standard Mastercard refund flow for Mastercard vouchers. Adyen processes Intersolve refunds through Intersolve. French Conecs meal voucher payments cannot be refunded. Explain this at checkout and provide store credit or another remedy (lines 258–271). Before going live in either channel, test full, partial and zero voucher coverage (lines 273–278).

> [!info] Scope and limitations
> Online partial payments are limited to single-branded vouchers routed through Intersolve or Conecs. Mastercard co-branded vouchers can use partial authorization in either channel, but online enablement requires contacting Adyen Support and issuer support is not guaranteed (lines 90–104). A lower-amount retry applies to insufficient funds. A generic decline alone does not establish that cause (lines 35, 106–128, 247–256).

## Related

- [[adyen]] · [[adyen-meal-vouchers]]

## Raw Sources

- [[raw/adyen/docs/industries/markets/europe-meal-vouchers/best-practices/2026-12-27|December 27, 2026 snapshot]]

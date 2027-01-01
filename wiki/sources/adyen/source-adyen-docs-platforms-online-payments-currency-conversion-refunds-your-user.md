---
title: "Adyen Platforms FX refunds: book the remainder to the user"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/online-payments/currency-conversion/refunds/your-user"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/online-payments/currency-conversion/refunds/your-user/2026-12-27.md"
  - "adyen/docs/platforms/online-payments/currency-conversion/refunds/your-user/2026-09-15.md"
tags: [adyen, platforms, online-payments, refunds, foreign-exchange]
---

## Overview

The 2026-12-27 Adyen Platforms guide covers a limited-availability currency conversion pilot for captured online payments. When the platform books the remainder to its user, the customer receives the original processing-currency amount. A rise in the processing-to-settlement exchange rate increases the user's settlement-currency debit above the original credit. A fall reduces it (lines 21–30, 48–52, 72–82, 608–611).

## Key takeaways

The platform needs an online payments integration and checkout UI, Checkout credentials, standard webhook reception and a subscription to transfer or transaction webhooks. Account holders need receivePayments, receiveFromPlatformPayments and sendToTransferInstrument. Support must configure merchant-account currencies (lines 54–72).

For option 1, the platform sends POST /payments/{paymentPspReference}/refunds with both original amounts and a Remainder split naming the user's balance account. No remainder amount is needed. Adyen calculates and books it separately (lines 36–40, 84–91).

Option 2 also requires a Balance Platform FX credential, the Read FX rates role and merchant-account FX enablement. The platform calls POST /rates/calculate before submitting the Checkout refund. Multiple settlement-currency split amounts must sum to the full adjusted refund amount returned in exchangeCalculations[].targetAmount.value. The example totals CZK 1032.31, including an additional CZK 32.31. Correct calculation avoids a separate booking. Adyen recommends a Remainder split for discrepancies, reconcilable through the Balance Platform Accounting Report (lines 42–46, 60–61, 69, 617–644, 708–736).

> [!warning] Contradiction
> Conflict identified by the wiki. On 2026-09-15, the flow and example introduction described calculating the customer's processing-currency refund (lines 65, 595). The caption called it the cost of goods in the processing currency (line 597). On 2026-12-27, the flow correctly identifies the user's settlement-currency refund debit (line 80), but the example introduction still describes calculating the customer's receipt (line 670). The revised caption calls it the cost of goods in the settlement currency (line 672). The wiki finds that neither caption accurately identifies the calculated amount. In both examples the goods cost CZK 1000.00, the customer's PLN 201.74 refund is fixed and the calculation returns the user's adjusted CZK 1032.31 debit (September lines 565–581, 587–593, 625–643, December lines 628–644, 650–668, 700–718).
>
> September's opening PLN 6.31 remainder and illustrated appliedExchangeRate of 0.20174 (lines 24, 637) give way to a positive CZK 32.31 remainder and a PLN-to-CZK refund rate of 5.117032 in December (lines 30, 650–666, 712–718). September already described the additional CZK 32.31 debit at line 643. December explicitly explains both remainder signs, Adyen's separate booking under option 1 and how a correct platform calculation under option 2 avoids a separate booking (lines 28, 36–46, 608–611).
>
> The 2026-10-16 wiki summary overstated webhook requirements by listing all three together and understated the multiple-split total as advice (wiki lines 19, 21). Both captures require standard webhook reception and instruct the platform to subscribe to any of the listed transfer or transaction webhooks. Under option 2, multiple settlement-currency split amounts must equal the full adjusted refund amount. Adding a Remainder split is recommended (September lines 47–48, 657–661, December lines 62–63, 732–736). Pilot scope, prior capture and both refund routes remain in place (September lines 19–20, 28–37, 57, 69–76, 546–561, December lines 21–22, 34–52, 72, 84–91, 606–624).

## Related

- [[adyen]] · [[adyen-currencies-and-fx]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Platforms page describes a limited-availability pilot for currency-converted online-payment refunds where the platform chooses to book the FX remainder to its user's balance account. The shopper's refund is fixed in the processing currency originally paid, while the user's debit is in the settlement currency and may differ from the amount originally credited. This is an allocation and request guide, not evidence of current pilot access, an executed refund, shopper receipt or merchant-of-record identity. See [[adyen]], [[adyen-platforms]] and [[adyen-currencies-and-fx]].

### Key takeaways · 2026-09-15

- The page says currency conversion is in pilot and processes or documentation may change; contact Adyen about participation. Its scenario has the customer pay in processing currency (illustratively PLN) and the user's balance account credited in settlement currency (illustratively CZK). Booking the remainder to the user keeps the shopper-side refund at the original processing-currency amount, while the user bears the changed settlement-currency debit. The page's amounts and rate are examples, not a live quotation or guaranteed rate.
- Prerequisites are an Adyen online-payments integration with checkout UI, Checkout API credentials, standard/transfer/transaction webhook handling, account-holder capabilities `receivePayments`, `receiveFromPlatformPayments` and `sendToTransferInstrument`, Support configuration of required merchant-account currencies, and a captured payment before initiating a refund. Option 2 additionally needs the Balance Platform Foreign Exchange API credential, **Read FX rates role**, and Support enablement of the FX API for the merchant account. Listed capability requirements do not prove an account holder has them enabled.
- Option 1 reuses original payment values in the Checkout refund: `amount` holds the processing currency and original customer-paid value, while `splits.amount` holds the original settlement-currency value. Add a `Remainder` split specifying the user's balance account without a remainder amount. The guide says Adyen then books any conversion remainder to that account. The example uses PLN 201.74 at the top level and CZK 1000.00 in the user split; these are separate currency amounts, not interchangeable units.
- Option 2 first calls `POST /rates/calculate` with `type=splitRefund`, processing-currency `sourceAmount` in minor units, settlement `targetCurrency`, and `exchangeSide=sell`. The returned settlement-currency `targetAmount.value` is the proposed user refund debit; `appliedExchangeRate` includes Adyen's Markup. Then send a Checkout refund with the original processing-currency amount and adjusted settlement-currency split amount. For multiple splits, their settlement-currency sum should equal that adjusted amount; the guide recommends a `Remainder` split to assign any mismatch or miscalculation to the specified balance account. The rate response is calculation guidance, not proof that the eventual refund settled at the example rate.
- The guide's statement that the supplied splits are guaranteed must be read with its setup and account conditions; the separate [[source-adyen-docs-platforms-online-payments-split-transactions-split-refunds]] guide warns that Checkout validates split format rather than balance-account existence and may book an invalid or closed-holder target to the platform's liable balance. The page does not give a distinct partial-refund procedure or state that every payment method supports partial refunds. It shows test Checkout v72 and versioned SDK examples; `status: received` in its example response is not final refund or shopper-receipt proof.

### Detail locators · 2026-09-15

- Pilot warning, remainder example and processing-versus-settlement effects: raw lines 15–37. Requirements, distinct API credentials/role, capabilities, currency enablement and captured-payment condition: lines 39–57. Common flow: lines 59–67.
- Option 1 original amounts and explicit no-amount `Remainder` split: lines 69–76; test request/SDK examples and response: lines 80–545. Option 2 FX calculation request and response fields: lines 546–581; illustrative calculation/rate: lines 585–643; Checkout fields, split-sum and mismatch routing: lines 645–661; test request/SDK examples and `received` response: lines 665–1129.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-platforms]] — platform user and balance-account context.
- [[adyen-currencies-and-fx]] — provider FX and amount-unit context.
- [[source-adyen-docs-platforms-online-payments-split-transactions-split-refunds]] — refund split-booking and invalid-account fallback; distinct from this FX pilot procedure.

### Related raw API references · 2026-09-15

- The raw page links to the Foreign Exchange API rate calculator, Checkout refund endpoint and Balance Platform Accounting Report. Consult those independently for current API schema, availability and reconciliation semantics.

## Raw Sources

- [[raw/adyen/docs/platforms/online-payments/currency-conversion/refunds/your-user/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/online-payments/currency-conversion/refunds/your-user/2026-09-15|Adyen Docs: Book the remainder to your user (2026-09-15 snapshot; limited availability)]]

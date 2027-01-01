---
title: "Make Pay-at-table payments | Adyen Docs"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/pay-at-x"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/pay-at-x/2026-12-27.md"
  - "adyen/docs/point-of-sale/pay-at-x/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, pay-at-table, split-payments]
---

## Overview

Staff start Adyen Pay-at-table on a portable terminal at a table, in a hotel room or curbside. The integrated POS identifies the bill and sends Terminal API payment requests for equal or unequal splits. A single payer uses one unequal split for the full bill (2026-12-27, lines 21–30, 47–66, 165–171).

## Key takeaways

The terminal requires an integrated printer, Wi-Fi and cellular support. Employee-card swipes require a standard MICROS-format magnetic stripe on Android and Verifone VOS, plus terminal software 1.121 or later on Android (2026-12-27, lines 30–41).

Enable Pay@Table and event notifications, arrange staff authentication with Support and implement POS handling of SaleWakeUp. If employee instructions are blank, selecting the configured Pay@Table button causes the terminal to send SaleWakeUp immediately to the POS without the employee reference or card number. Otherwise either number is limited to 10 digits. The POS retrieves bills by terminal or employee identifier and requests staff input for multiple open bills (lines 47–51, 82–121, 148–161).

Reuse the bill’s SaleData.SaleTransactionID.TransactionID with PaymentData.PaymentType set to Normal and PaymentData.SplitPaymentFlag set to true. Start with the full RequestedAmount and zero PaidAmount. After Partial, send the remaining balance and cumulative amount paid. Success covers the requested amount. Pay later on a subsequent request interrupts the flow without invalidating the preceding split. Staff restart when another payer is ready (lines 74–80, 165–188, 269–281, 362–372).

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide excluded employee-card swipe authentication on Android terminals (lines 36–38, 375–380). The 2026-12-27 guide requires a standard MICROS-format magnetic stripe on both Android and Verifone VOS and terminal software 1.121 or later on Android (lines 38–41, 378–383). The 2026-10-13 wiki’s Android exclusion accurately reflected September but no longer describes December. Its general statement that staff authenticate after pressing the button was too broad even in September. Both captures specify that if employee instructions are blank, selecting the configured button causes the terminal to send SaleWakeUp immediately to the POS without the employee reference or card number. The POS can retrieve bills by terminal (2026-09-15, lines 44–48, 99–100, 111–118, 145–153 and 2026-12-27, lines 47–51, 102–103, 114–121, 148–156). Both retain POS-issued split requests with the same bill transaction ID, cumulative payments and remaining balance. Pay later on a subsequent request interrupts the flow without making the preceding split fail (2026-09-15, lines 162–185, 268–278, 359–369 and 2026-12-27, lines 165–188, 271–281, 362–372). Neither capture establishes the Android rollout date or eligibility of every terminal.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Pay-at-table guide describes a **terminal-initiated** in-person flow for a table, hotel room, or curbside while keeping the terminal integrated with a merchant POS. Staff initiate it on the terminal, but the POS identifies the bill and sends Terminal API payment requests for successive equal or unequal splits. The pinned webpage was fetched 2026-09-15 and reports `last_modified` 2020-11-02; this snapshot is not proof of current device, account, payment-method, or hosted outcome. [[adyen]] [[adyen-terminal-api]]

### Key takeaways · 2026-09-15

- This flow requires a Terminal API integration and a portable terminal with integrated printer plus Wi-Fi and cellular support. The guide says payment methods added to the merchant account, as well as cash, can be used; terminal tipping can be combined with splits. Employee-card swipe authentication is unavailable on Android terminals. Configure terminal Pay@Table settings in Customer Area, event notifications, staff authentication method through Adyen Support, and POS handling of `SaleWakeUp`; Support can configure skipping the cash/card choice if cash is not accepted.
- Staff press the terminal button and authenticate with a reference number or employee card. The terminal sends a `SaleWakeUp` `EventNotification` to the POS; `EventDetails` carries that reference/card number if configured. If the instruction field is left empty, notification follows the button press immediately without that identifier. The POS uses the identifier or terminal to find open bills and can use `InputRequest` for table/bill selection. A terminal `PrintRequest` for the bill is optional; a session spanning multiple input requests is also optional and is **not** the payment session or proof of payment.
- After choosing the bill, the **POS** sends `PaymentRequest` with `PaymentData.PaymentType: Normal`, `SplitPaymentFlag: true`, and `AmountsReq` `RequestedAmount` and `PaidAmount`. The first request uses the full bill and zero paid; later requests use the remaining amount and the sum already paid. Use a unique sale `SaleTransactionID.TransactionID` at the first request and repeat that **same sale ID** across splits for that bill. The terminal presents equal/unequal split and card/cash choices; a whole-bill single payer is an unequal split for the whole amount. Staff confirm cash on the terminal, while card shoppers interact with the terminal.
- The POS must process each result to track the cumulative paid amount. In this **split-payment** flow, `Response.Result: Success` means the current `RequestedAmount` was paid in full, while `Partial` means an amount remains due and another split request is needed. Read `AmountsResp.AuthorizedAmount` for the amount paid by that split. A later `Pay later` choice yields `Failure` with `PaymentRestriction` for the interrupted flow; the guide explicitly says it does **not** mean a preceding split failed. Restart Pay at table when another shopper is ready. Do not conflate this with the issuer-funded partial-authorization flow.
- Errors outside active payment processing reach the POS; staff near the table may need a POS-to-terminal display message. The guide gives no guarantee about concurrent terminal taps or bill selection, duplicate request recovery, final settlement, or automatic retry. Bill identity, split totals, and each payment result remain POS responsibilities.

### Detail locators · 2026-09-15

- Use cases, configured payment methods/cash, tipping, hardware and Android swipe limit: pinned raw, introduction and `## Requirements` (lines 15–38).
- Staff-terminal → `SaleWakeUp` → POS bill lookup → input/print → payment/split loop: pinned raw, `## How it works` (lines 40–77).
- Customer Area Pay@Table, event notification, Support settings, empty instruction field, and notification structure: pinned raw, `## Configure Pay at table` and `### SaleWakeUp event notification` (lines 79–141).
- Bill selection and optional multi-input session: pinned raw, `## 1. Retrieve the sale transaction` (lines 143–158).
- Same sale transaction ID, split flag, amount fields, and request examples: pinned raw, `## 2. Make a payment` (lines 160–260).
- `Success`/`Partial` for a split, authorized amount, cash/card indicators, `Pay later`/`PaymentRestriction`, decline handling: pinned raw, `## 3. Process the payment result` (lines 262–369).
- Staff authentication, navigation/cancel, and optional display feedback: pinned raw, `## Information for your staff` (lines 371–391).

### Related · 2026-09-15

- [[adyen-terminal-api]] — Terminal API message and in-person flow boundaries.
- [[source-adyen-docs-point-of-sale-partial-authorizations]] — separate issuer partial authorization of a card balance.
- [[adyen]] — provider hub.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/pay-at-x/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/pay-at-x/2026-09-15|Make Pay-at-table payments — 2026-09-15 snapshot]]

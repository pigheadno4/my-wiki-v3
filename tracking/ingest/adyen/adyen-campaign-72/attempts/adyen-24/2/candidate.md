---
title: "Adyen Sales day payout"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/account/sales-day-payout"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/sales-day-payout/2026-12-27.md"
  - "adyen/docs/account/sales-day-payout/2026-09-15.md"
tags: [adyen, sales-day-payout, merchant-settlement, payout-timing, reconciliation]
---

## Overview

Adyen’s Sales day payout groups merchant sales into a payable batch after a fixed delay. It is the default model, subject to its Terms of Service. Pass-through payout is the only available model in Africa, Brazil and India (lines 19–33).

## Key takeaways

The sales day defaults to midnight to midnight in the merchant account’s local time zone. Merchants can delay closing until 6:00 AM. Dynamic closing is possible in some cases (lines 119–125).

Payout delay measures time to batch assignment. Payment method mix, currency, acquiring location and holidays affect timing. Adyen reviews acceleration requests for merchants in specified locations (lines 56–117, 133–146).

Daily payouts are standard. Monthly batches can combine sales days. The guide specifies closure two hours after sales day close without explaining monthly timing. Adyen then creates a bank instruction and starts the Settlement details report if automatic generation is configured. Neither establishes bank receipt (lines 33–39, 127–131).

Adjustments enter the batch as they occur. Adyen deducts failed captures already paid out. If Adyen has not received captured funds from the scheme or payment method after 30 days, it debits the pre-financed amount. If the acquirer has not processed a refund within 30 days of initiation, Adyen credits the previously deducted refund amount. Merchants can enable SETTLED_REVERSED and REFUND_NOT_CLEARED respectively on the Standard webhook page. Both cover all payment methods and default to off (lines 41–54).

Lines 148–164 distinguish payout troubleshooting, acceleration refusals and Support escalation.

> [!warning] Contradiction
> Conflict between the regional lists affects which payout model merchants should expect. On 2026-09-15, line 29 identified Africa, Brazil and Turkey as markets where Pass-through payout was the only available model. On 2026-12-27, line 29 identifies Africa, Brazil and India. Turkey’s omission does not establish Sales day payout availability there or when any policy changed. December adds a debit of the pre-financed amount if Adyen has not received captured funds from the scheme or payment method after 30 days and a credit of the previously deducted refund amount if the acquirer has not processed the refund within 30 days of initiation. It also documents optional webhook events for both adjustments (2026-09-15 lines 45–51, 2026-12-27 lines 41–54). December adds troubleshooting, escalation criteria and evidence requirements for missing payouts (2026-09-15 lines 130–152, 2026-12-27 lines 133–166). Batch grouping, delay calculation, acceleration review, sales day configuration, closing, reporting and holiday rules remain materially unchanged (2026-09-15 lines 35–43, 53–143, 2026-12-27 lines 31–39, 56–146).

## Related

- [[adyen]] · [[adyen-sales-day-payout]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Sales day payout groups funds from a sales day into a payable batch after a configured payout delay, rather than tying the merchant payout to each shopper payment method's settlement timeline. It is the default model in the captured page, while Pass-through payout is the only available model in Africa, Brazil, and Turkey. Use is subject to Adyen's Sales day payout Terms of Service. This merchant settlement model is distinct from the legacy outbound Payout API. [[adyen]] [[adyen-sales-day-payout]]

### Key takeaways · 2026-09-15

- A sales day is midnight to midnight in the merchant account's local time zone by default. A different fixed closing time can be configured, as late as 6:00 AM, and the page points to a separate dynamic-closing route for some cases.
- The payout delay is the interval after a sale until its funds are assigned to a payable batch. Payout frequency affects grouping: daily is the default, while a monthly frequency can place several sales days into one batch. The page separately says a payable batch closes two hours after its sales-day closing time; it does not resolve the exact close for a non-daily schedule. The page's weekday schedule is an example for a daily frequency and two-business-day delay, not a universal payout promise.
- Delay depends on the merchant account's payment-method settlement mix, accepted currencies, and acquiring country or region. The page describes typical two- or three-business-day delays under stated conditions, partner-connected delays of three, seven, or twelve business days by industry, and potentially longer delays for slower methods. Bank holidays can extend a currency's delay when they fall on or between sales and payout days.
- Refunds, chargebacks, and other adjustments enter the payable batch when they occur, regardless of the original transaction's sales day. If Adyen cannot capture funds for a sale it already paid out, it subtracts them from a current payable batch. Consult Next Payout for the current payable balance rather than treating a sales-day total as the final transfer amount.
- The payable batch closes two hours after the sales-day closing time. After it closes, Adyen creates a bank payout instruction and starts a Settlement details report if automatic report generation is configured. Batch assignment, closure, instruction creation, and report generation are separate from bank receipt.
- For eligible merchant locations, a request to decrease the delay is reviewed by Adyen. The page gives unsupported currency/acquiring mix, unsupported payment-method mix, request error, and other reasons for refusal; some unsupported-method funds use Pass-through settlement when Adyen receives them. This snapshot does not establish a particular merchant's accelerated eligibility or bank-arrival date.

### Detail locators · 2026-09-15

- Opening and `## How it works`, lines 19–43: model, default and regional exception, payable-batch assignment, payout frequency, and illustrative schedule.
- `### Adjustments to your payout`, lines 45–51: timing of refunds, chargebacks, capture shortfalls, and Next Payout balance.
- `## Payout delay` and `### Payout delay calculation`, lines 53–88: assignment meaning, weekday example, bank-holiday caveat, currency/acquiring and partner qualifications.
- `## Decreasing your payout delay`, lines 90–114: eligible merchant locations, approval process, refusal reasons, and Pass-through outcome.
- `## Defining your sales day`, lines 116–122: local-time-zone default, fixed cutoff through 6:00 AM, and dynamic route.
- `## Payable batch closing and report generation` and `## Bank holidays`, lines 124–143: two-hour close, payout instruction, conditional automatic report generation, and holiday examples.

### Related · 2026-09-15

- [[adyen-sales-day-payout]] — provider concept for this merchant settlement model.
- [[source-adyen-docs-reporting-settlement-reconciliation-transaction-level-settlement-details-report]] — report generated after batch close when configured automatically.

## Raw Sources

- [[raw/adyen/docs/account/sales-day-payout/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/sales-day-payout/2026-09-15|Adyen Sales day payout, fetched 2026-09-15]]

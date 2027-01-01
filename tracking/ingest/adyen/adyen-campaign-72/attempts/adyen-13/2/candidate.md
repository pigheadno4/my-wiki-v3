---
title: "Adyen Getting paid"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/account/getting-paid"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/getting-paid/2026-12-27.md"
  - "adyen/docs/account/getting-paid/2026-09-15.md"
tags: [adyen, merchant-settlement, payouts, payable-batch]
---

## Overview

Adyen settles payments separately for each live merchant account processing payments. Add the receiving bank account first. The payout model determines batch assignment and payout frequency determines batch closure. A positive payable balance at close triggers Adyen’s payout instruction. Bank clearing follows separately (2026-12-27, lines 19–47).

## Key takeaways

Sales day payout, the recommended default, groups a whole sales day regardless of whether Adyen has received the funds. Pass-through can split the day across batches as funds arrive and is the only model available in Africa, Brazil and India (lines 57–63).

Both models deduct transaction costs, refunds, chargebacks and other adjustments. Adyen creates a Settlement details report at close. Currency depends on the acquiring connection’s country. Like-for-like settlement requires payment-method support. Currency clearing closures can interrupt payouts and incoming funds (lines 51–55, 71–75, 83–94).

Viewing and schedule changes require distinct permissions (lines 30–35, 96–107, 122–139). Check initiation under Balances > Sales to payouts > Payouts. Allow one to two business days after close for initiation and up to three more for bank posting, depending on currencies and banks. If funds are missing five business days after close, filter the Aggregate settlement details report for BankInstructionReturned. If unreturned, share the dashboard’s bank instruction letter with the bank. Consult Support guidance if the payout was unreturned and the bank confirms it lacks the funds (lines 69, 109–120).

> [!warning] Contradiction
> Conflict in regional and timing guidance. The 2026-09-15 capture lists Africa, Brazil and Turkey as pass-through only (lines 39–43). The 2026-12-27 capture lists Africa, Brazil and India (lines 61–63). Turkey’s omission leaves its eligibility unresolved. Sales day payout remains the default and is now expressly recommended. Its single-batch rule still applies even before Adyen receives the funds, qualifying the general capture sequence in 2026-12-27 lines 41–45. Pass-through still depends on transfer timing.
> 
> The 2026-09-15 estimate of up to two days for bank arrival (lines 45–55) gives way to one to two business days from batch close to initiation and up to three more for bank posting, depending on currencies and banks (2026-12-27 lines 65–75). The new missing-payout procedure checks initiation, investigates unsuccessful or returned payouts five business days after close and directs merchants with unreturned payouts to share a bank instruction letter with their bank. Support guidance applies if the payout was unreturned and the bank confirms it lacks the funds (2026-12-27 lines 109–120). Five business days is an investigation threshold, not a guaranteed arrival time.
> 
> December explicitly requires a live merchant account processing payments and prior setup of the receiving bank account. It consolidates the same viewing and change roles and separates capture, Adyen processing and bank clearing (2026-09-15 lines 19–27, 78–95, 103–123 and 2026-12-27 lines 19–49, 96–107, 122–139). Per-account configuration, positive-balance instructions, currency conditions, holiday effects, net deductions and batch-close reporting remain. The holiday download advances from 2026 to 2027 (2026-09-15 lines 25–33, 47–74 and 2026-12-27 lines 44–55, 67–94).

## Related

- [[adyen]] · [[adyen-sales-day-payout]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen account guide describes how funds from transactions Adyen processes for a merchant are assigned to payable batches and sent to the merchant's payout account **separately for each merchant account**. It concerns merchant settlement, routed through [[adyen-sales-day-payout]]; [[adyen-payouts]] covers the distinct legacy Payout API for paying other recipients. The guide was last modified in 2020 and captured in 2026; it does not establish current account eligibility or an individual bank receipt. See [[adyen]].

### Key takeaways · 2026-09-15

- The selected payout model assigns processed transactions to a payable batch. The **Payable balance** is described as the most up-to-date view of the current batch. The batch closes according to payout frequency; **if its balance is positive at close, Adyen instructs payout**. The instruction is a separate event from funds arriving at the bank.
- Both models pay on a **net** basis: sales for the period less transaction costs, refunds, chargebacks and other adjustments such as balance transfers. **Sales day payout**, described as the default, groups a whole sales day into one batch regardless of whether the scheme or payment method has transferred funds to Adyen. **Pass-through payout** can spread a sales day over several batches as those funds arrive. The captured guide says pass-through is the only available model in Africa, Brazil and Turkey; verify current regional configuration before applying it.
- Payout currency depends on the acquiring connection's country, and like-for-like settlement is offered only when that currency is also a supported settlement currency for the payment method. Frequency is configured per merchant account. The guide says bank arrival **may take up to two days depending on currencies and banks**, while currency-specific bank holidays can stop payout processing or Adyen's receipt of funds and shift timing. This is guidance, not a guaranteed arrival time.
- At batch close, Adyen creates a **Settlement details report** about credited/debited transactions and associated costs. Customer Area payout viewing requires one of the listed viewing roles; changing model or frequency requires **Change payout schedule** or **Merchant admin**. Changing the payout destination account follows a separate bank-account-details route.

### Detail locators · 2026-09-15

- Merchant-account separation, payable-batch close and net calculation: pinned raw lines 19–27.
- Currency and like-for-like qualification: pinned raw lines 29–33.
- Sales-day versus pass-through models and regional exception: pinned raw lines 35–43.
- Frequency, bank arrival and holiday effects: pinned raw lines 45–61.
- Net deductions, Settlement details report and payout-view roles/steps: pinned raw lines 63–99.
- Model/frequency change roles and Customer Area steps: pinned raw lines 101–123.

### Related · 2026-09-15

- [[adyen-sales-day-payout]] — merchant settlement and payable-batch concept.
- [[adyen-payouts]] — separate recipient disbursement API concept.
- [[adyen-reporting]] — report-level evidence boundary.

## Raw Sources

- [[raw/adyen/docs/account/getting-paid/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/getting-paid/2026-09-15|Adyen Getting paid, captured 2026-09-15]]

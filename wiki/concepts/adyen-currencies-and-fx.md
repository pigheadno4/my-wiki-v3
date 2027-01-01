---
title: "Adyen Currencies and FX"
type: concept
category: technology
tags: [adyen, currencies, minor-units, foreign-exchange]
---

## Overview

Adyen's dated payout-currency guide distinguishes payment acquiring, settlement into an Adyen bank account, and a later payout to the merchant bank. Settlement currency depends on acquiring region and payment method; local versus SWIFT payout depends on the receiving-bank currency/location and the acquiring-connection table. Per-currency payout accounts are configured at merchant-account level. The page's blanket no-SWIFT statement for MXN and AED conflicts with EU/UK table rows marking cross-border payout available, so the applicable route requires current Adyen/account verification. [[source-adyen-docs-account-supported-currencies]]


Adyen's API currency reference pairs each currency code with an amount decimal count. In the 2026-09-15 snapshot, most Adyen APIs require amount values in minor units; Terminal API is the stated exception. For CLP, CVE, IDR, and ISK, Adyen says its table's decimals take precedence over the differing ISO 4217 counts when submitting minor-unit amounts. The snapshot lists CLP 2, CVE 0, IDR 0, and ISK 2.

Where Adyen converts a transaction amount between currencies, it describes an FX reference rate plus an FX management fee or spread. The fee calculation comes from the merchant's Adyen contract; the default currency-category route and optional Visa/Mastercard scheme-rate route are detailed in the source. The snapshot does not establish a current currency's availability or a merchant-specific conversion rate or fee.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> The September and December payout guides both limit MXN and AED to local payouts in the prose while EU and UK tables show cross-border-only entries. Confirm the route before relying on either. The September EU table also listed KWD held in the Netherlands for cross-border payout. Its omission in December does not establish withdrawal of support. [[source-adyen-docs-account-supported-currencies]]

**Refunds with currency conversion.** In the limited-availability pilot for captured online payments, the platform can book the remainder to its user or to the platform. The default is the platform’s liable balance account. The wiki finds inconsistent wording in both snapshots. The Your platform link description names the customer, but the overview gives only two choices. The earlier wiki summary also inferred a specific user account that the overview does not name. [[source-adyen-docs-platforms-online-payments-currency-conversion-refunds]]

When the platform books the remainder to its user, the customer receives the original processing-currency amount. A higher processing-to-settlement rate increases the user’s debit relative to the original credit. A lower rate reduces it. December clarifies the flow, but the example introduction still refers to the customer’s refund. In both examples the calculation yields the user’s adjusted CZK 1,032.31 debit. The customer receives PLN 201.74 and the goods cost CZK 1,000. [[source-adyen-docs-platforms-online-payments-currency-conversion-refunds-your-user]]

> [!warning] Contradiction
> The wiki comparison identified an inconsistency within the September 15 Foreign Exchange v1 capture. The test example used `/fx/v1` and the live-key paragraph said that key could be used with a test host. The October 30 wiki summary overstated that possibility as an instruction to use the test host. The server list already separated test and live and used `/fx/api/v1`. On December 27 the overview’s example and live instructions match that list. [[source-adyen-api-explorer-foreignexchange-latest-overview]]
>
> For `POST /rates/calculate` the wiki found two entries without the required `value` in September’s 422 `invalidFields` example. December supplies `EURO` and `-100` as strings. The October 31 wiki also went too far in ruling out downstream effects. Both captures document calculation and possible later use in payment requests. Neither establishes that payment, conversion, refund or settlement occurred or gives a guarantee about side effects. [[source-adyen-api-explorer-foreignexchange-latest-post-rates-calculate]]

## Sources

- [[source-adyen-api-explorer-foreignexchange-latest-post-rates-calculate]] — 2026-12-27 · The 2026-12-27 Adyen Foreign Exchange API v1 reference covers POST /rates/calculate for calculating currency amounts and rates for split payments and refunds.


- [[source-adyen-api-explorer-foreignexchange-latest-overview]] — 2026-12-27 · The 2026-12-27 Adyen Foreign Exchange API v1 overview covers authentication and test and live server addresses for POST /rates/calculate, which calculates an amount in another currency.


- [[source-adyen-docs-marketplaces-currency-conversion]] — 2023-modified, 2026-09-15-captured Marketplace pilot FX overview distinguishing acceptance and settlement currencies and routing to separate payment/refund guides; no account-specific eligibility or financial-outcome proof.


- [[source-adyen-docs-marketplaces-currency-conversion-refunds]] — 2023-modified, 2026-09-15-captured limited-availability Marketplace FX-refund overview for original processing-currency customer credit, settlement-currency user debit, rate-plus-markup remainder and user/marketplace booking choice with liable default.


- [[source-adyen-docs-marketplaces-currency-conversion-payments]] — 2026-09-15-captured limited-availability Marketplace FX-payment orientation defining processing versus settlement currencies and routing fixed-user versus fixed-customer price guides.


- [[source-adyen-docs-marketplaces-currency-conversion-refunds-your-platform]] — 2026-09-15-captured pilot Marketplace FX-refund guide reusing original processing/settlement amounts and routing the remainder to the platform liable balance account; one sentence mislabels the recipient as customer.


- [[source-adyen-docs-marketplaces-currency-conversion-payments-fix-processing-currency]] — 2023-modified, 2026-09-15-captured Marketplace pilot guide for fixed customer processing amount, FX-calculated user settlement split and remainder booking; example amounts/units conflict and split destinations need actual booking verification.


- [[source-adyen-docs-marketplaces-currency-conversion-payments-fix-settlement-currency]] — 2023-modified, 2026-09-15-captured Marketplace pilot guide for fixed user settlement-currency goods amount, calculated shopper processing amount and explicit remainder booking; FX example buy/sell fields conflict.


- [[source-adyen-docs-marketplaces-currency-conversion-refunds-your-user]] — 2026-09-15-captured limited-availability Marketplace FX-refund guide for booking the processing/settlement-currency remainder to the user's balance account, using original or FX-adjusted refund splits.


- [[source-adyen-docs-business-accounts-compliance-guidelines-foreign-exchange-fees]] — 2026-09-15-captured cross-region FX rate/fee disclosure guideline and variable, fixed and intermediary-fee examples; no-legal-advice boundary and inconsistent fixed-fee table.


- [[source-adyen-docs-platforms-online-payments-currency-conversion-refunds]] — 2026-12-27 · Adyen for Platforms’ 2026-12-27 pilot guide covers currency conversion for online payment refunds and the choice of where to book the remainder.


- [[source-adyen-docs-platforms-online-payments-currency-conversion-payments-fix-settlement-currency]] — 2026-09-15 snapshot of pilot Platforms online-payment currency conversion fixing a user's settlement-currency goods amount while calculating the customer's marked-up processing-currency amount; prerequisites and remainder split booking are in the source.

- [[source-adyen-docs-platforms-online-payments-currency-conversion-payments]] — 2026-09-15 limited-availability Platforms overview of processing-versus-settlement currencies and the choice between fixed customer and fixed user amount paths.

- [[source-adyen-docs-platforms-online-payments-currency-conversion]] — 2026-09-15 capture of the limited-availability Platforms online conversion hub distinguishing accepted and settled currencies and routing to separate payment/refund guides; no implementation or current-eligibility proof.



- [[source-adyen-docs-platforms-online-payments-currency-conversion-refunds-your-user]] — 2026-12-27 · The 2026-12-27 Adyen Platforms pilot guide covers online payment refunds that allocate the currency conversion remainder to the user's balance account.

- [[source-adyen-docs-platforms-online-payments-currency-conversion-refunds-your-platform]] — 2026-09-15 limited-availability Platforms FX-refund guide for reusing original processing/settlement amounts and routing the remainder to the platform's liable balance account.


- [[source-adyen-docs-platforms-online-payments-currency-conversion-payments-fix-processing-currency]] — 2026-09-15 limited-availability Platforms guide for a fixed processing-currency customer amount and FX-calculated settlement-currency user split, with explicit remainder booking.



- [[source-adyen-docs-account-supported-currencies]] — 2026-12-27 · Adyen’s 2026-12-27 supported payout currencies guide maps settlement currencies and local or SWIFT payout options by acquiring connection.


- [[source-adyen-docs-point-of-sale-currency-conversion-download-and-use-the-dcc-overview-file]] — 2026-09-15 Adyen Docs snapshot of live Customer Area DCC dashboard/filtered CSV reporting and transaction not-offered reasons; separate from transaction-time rate or offer proof.


- [[source-adyen-docs-point-of-sale-currency-conversion]] — 2026-09-15 Adyen POS DCC guide for the shopper's local-versus-card-billing-currency choice, terminal disclosure, merchant markup/reporting, and dated eligibility; separate from generic FX management fees.

- [[source-adyen-docs-platforms-in-person-payments-dynamic-currency-conversion]] — 2026-09-15 Adyen for Platforms in-person DCC pilot guide for terminal customer choice, DCC markup allocation between user and liable balance accounts, and dated eligibility/receipt constraints; separate from generic FX fees and the broader POS guide.


- [[source-adyen-docs-development-resources-currency-codes]] — Adyen currency-code and decimal table, Terminal API exception, four ISO differences, and contract-qualified FX fee structure (webpage snapshot, 2026-09-15).

---
title: "Stripe — Minimum Balances for Automatic Payouts"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payouts/minimum-balances-for-automatic-payouts"
raw_files:
  - "stripe-changelog-basil-2025-08-27-balance-settings-nested-in-payments-field-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-minimum-balance-by-currency-on-balance-settings-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-payout-minimum-balance-2026-11-07.md"
  - "stripe-payouts-minimum-balances-for-automatic-payouts-2026-11-07.md"
  - "stripe-payouts-minimum-balance-2026.md"
tags: [stripe, payouts, minimum-balance, cash-flow, negative-balance, connect, balance-settings-api]
---

## Summary

The May 11 and November 7, 2026 [[stripe]] guides document the same minimum balance for automatic payouts. It retains funds for anticipated refunds, disputes and fees on every automatic payout schedule. Without a minimum, Stripe disburses the full available balance on the account's schedule. With a minimum, only available funds above it are paid out. If the account falls below the minimum, Stripe first tries to replenish it from available balance and uses incoming funds if none is available. The guides exclude Brazil, India and Thailand.

## Dashboard setup and changes

- Dashboard access is required for this setup path. In **Payout Settings → Minimum Balance**, enable the option, set the fixed amount and save.
- Lowering the amount releases funds into the next scheduled payout. Raising it accumulates the extra reserve from new payments. Setting it to zero or switching it off restores scheduled disbursement of the full available balance.
- Stripe generally recommends four to five times average daily processing volume, with an amount that covers typical refunds, disputes and fees. A minimum reduces negative-balance risk. Refunds exceeding the reserve can still leave a negative balance (May lines 17–47, November lines 18–48).

## Reconciliation

Report timing remains the same. The Payout Reconciliation Report shows the payout and the retained amount. In the worked USD example, Stripe initiates a 20,000 USD payout from 30,000 USD and the report shows a negative 10,000 USD retained-amount transaction. The guide says the same accounting applies in other currencies. The Balance Transaction API gives details of the hold. Report entries and payout initiation do not confirm bank arrival (May lines 49–65, November lines 50–66).

### December 2024 Acacia payout minimum balance transactions

The `2024-12-18.acacia` changelog adds two [[source-stripe-api-balance-transactions-object#Accounting and source objects|`BalanceTransaction.type`]] values for accounts with a minimum balance on automatic payouts. `payout_minimum_balance_hold` is negative and records funds withheld from a payout. `payout_minimum_balance_release` is positive, adds the amount back to the account balance and corresponds to the hold for the same payout (changelog raw lines 5–21, 62–69).

The example starts with 1,000 USD to pay out and a 100 USD minimum. The −100 USD hold leaves a 900 USD payout and the matching +100 USD release credits the account balance. This is a reconciliation example. The note gives no transaction matching key or bank-arrival evidence (changelog raw line 13).

## Platforms and connected accounts

A platform sets its own minimum in the Dashboard to cover negative balances and refunds for connected accounts. For each connected account's own settings, use the account-scoped Balance Settings API and `payments.payouts.minimum_balance_by_currency` with currency amounts in minor units. Stripe recommends contacting the connected-account customer before setting it to explain why payout amounts will differ from the displayed balance (May lines 67–81, November lines 68–82).

- **Set or add.** Supply codes and amounts. Adding a currency merges it into the map and preserves existing currencies.
- **Update.** Supply the same currency code with its replacement amount.
- **Delete one.** Set that currency's value to an empty string.
- **Delete all.** Set the entire `minimum_balance_by_currency` parameter to an empty string. The example returns a null map.
- **Retrieve.** Read the Balance Settings for the selected connected account.

The May guide uses Node's `stripe.balanceSettings.update()` and `stripe.balanceSettings.retrieve()` with `stripeAccount` for set, add, update and retrieval, plus cURL for deletions. November shows cURL for these operations against `/v1/balance_settings` scoped by the `Stripe-Account` header. Both captures describe the same setting and operations (May lines 75–366, November lines 76–333).

- [[source-stripe-payouts#September 2025 Clover Balance Settings launch]] — 2025-09-30.clover reference. Dated Balance Settings release alongside the July preview.

- [[source-stripe-api-balance-balance-object#September 2025 preview Balance Settings payments optionality]] — 2025-09-30.preview reference. Dated omission of the payments field on Balance Settings Update.

- [[source-stripe-api-events-types#October 2025 Clover Balance Settings update event]] — 2025-10-29.clover reference. Dated Balance Settings change event and separate endpoint configuration.

### August 2025 preview Balance Settings payments wrapper

The August 27, 2025 changelog tells Accounts v2 public-preview participants adopting `2025-08-27.preview` or later to use a new required top-level `payments` parent in Balance Settings Update and the returned BalanceSettings object. The REST rows remove the old top-level `debit_negative_balances`, `payouts` and `settlement_timing`. The prose places the existing settings under `payments` and scopes them to the Payments Balance. The direct header is `Stripe-Version: 2025-08-27.preview`. This August version describes requiredness for both shapes. It gives no empty-body or exact error behavior and does not define later Update requiredness. (Changelog raw lines 9–26 and 79–86.)

PHP lists object changes only. The other listed SDKs include Update and object changes. See [[source-stripe-api-balance-balance-object#Related raw API references|Balance Settings API navigation]] for the related reference. (Changelog raw lines 28–75.)

### September 2025 preview per-currency payout minimums

The September 30, 2025 preview note lists `payments.payouts.minimum_balance_by_currency` on Balance Settings Update and the Balance Settings object. A platform can retain a buffer in each currency’s minor units on a connected account during automatic payouts. Stripe says this can reduce the risk of a negative balance after a payout when refunds, disputes, or fees follow. The release supplies no defaults, numeric bounds, eligible country list, or measured outcome.

The REST table links use `api-version=2025-09-30.preview` and the direct API upgrade uses `Stripe-Version: 2025-09-30.preview`. The inline Update link instead spells the query `api-version=2025-09-30-clover.preview`. The later guides above describe individual map update and deletion operations. The December Acacia section describes the separate balance-transaction records.

## Related Pages

- [[stripe-payouts]] — payout schedules and balances
- [[source-stripe-payouts-reconciliation]] — payout reconciliation report
- [[source-stripe-payouts]] — receiving payouts

## Raw Sources

- [[raw/stripe-changelog-basil-2025-08-27-balance-settings-nested-in-payments-field-2026-11-07|August 27, 2025 preview Balance Settings payments wrapper changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-minimum-balance-by-currency-on-balance-settings-2026-11-07|September 30, 2025 preview per-currency payout minimums changelog]]
- [[raw/stripe-changelog-acacia-2024-12-18-payout-minimum-balance-2026-11-07|Payout minimum balance hold and release, 2024-12-18.acacia]]
- [[raw/stripe-payouts-minimum-balances-for-automatic-payouts-2026-11-07|Minimum balances guide, captured 2026-11-07]] — full guide with cURL examples and CDN screenshot reference.
- [[raw/stripe-payouts-minimum-balance-2026|Minimum balances guide, captured 2026-05-11]] — full 370-line guide with Node examples, cURL deletion requests and one screenshot.

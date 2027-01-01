---
title: "Stripe Payouts"
type: concept
category: technology
tags: [stripe, payouts, bank-account, payout-schedule, settlement, currencies, instant-payouts]
---

## Overview

Stripe payouts transfer your available balance to your bank account. Stripe typically schedules the first payout to complete within 7–14 days after your first successful live payment, depending on industry, country and risk. Subsequent payouts follow your chosen schedule, while settlement timing controls when funds become available and the recipient bank can take additional time. See [[source-stripe-payouts]].

The November 7, 2026 [[source-stripe-api-balance|Balance API overview]] defines the payments balance as its top-level `available` and `pending` fields. Stripe describes `balance.available` for applicable balance updates, such as charge funds becoming available for payout, and excludes negative transactions from that event.

## Payout Schedule

| Schedule | Behavior |
| --- | --- |
| Manual | You initiate; choose amount and timing |
| Daily | Stripe automatically transfers available funds every business day |
| Weekly / Monthly | Specific days; missing dates → last day of month |

A payout scheduled for a weekend or holiday arrives on the next business day. Stripe processes payments and payouts in UTC except in Asia-Pacific markets. The guide does not specify one time zone for all APAC markets. See [[source-stripe-payouts#December 29, 2026 · Receive payouts from Stripe|December 29 guide]].

**Country restrictions.** Brazil and India require automatic daily payouts. Thailand defaults to automatic daily payouts. Japan defaults to manual, allows weekly and monthly payouts and has no daily option. These restrictions can differ for Connect cross-border payouts or Global Payouts. See [[source-stripe-payouts#December 29, 2026 · Receive payouts from Stripe|December 29 guide]] for the separate settlement table.

**Key distinction**: schedule controls when funds are *sent*, not when they *become available*.

A previously created payout can be canceled while `pending` if it is not an automatic Stripe payout. Canceling returns funds to the available balance. [[source-stripe-payouts#Cancel a pending payout]]

- [[source-stripe-api-payouts-create]] — November 2026 Create API for balance checks, source type, destinations and initial payout state.

- [[source-stripe-payouts#Reverse an eligible payout]] — November 2026 reversal API for eligible connected-account bank payouts, with the signatory requirement and pending-manual cancellation route.

- [[source-stripe-payouts#July 2025 preview Balance Settings payout schedule|July 2025 preview Balance Settings payout schedule]] — July 2025 Accounts v2 preview changelog for multiple payout days in Balance Settings.
- [[source-stripe-payouts#September 2025 Clover Balance Settings launch|September 2025 Clover Balance Settings launch]] — The September 30, 2025 Clover Balance Settings launch covers platform controls, an empty settlement delay override reset, and optional migration from legacy Accounts v1 settings.
- [[source-stripe-api-balance-balance-object#September 2025 preview Balance Settings payments optionality|September 2025 preview Balance Settings payments optionality]] — The September 30, 2025 preview marks the `payments` request field optional on Balance Settings Update, with the omission scope distinct from readback.
- [[source-stripe-api-events-types#October 2025 Clover Balance Settings update event|October 2025 Clover Balance Settings update event]] — The October 29, 2025 Clover release adds a webhook event for connected-account Balance Settings changes, with distinct endpoint subscription and payload scope.

- [[source-stripe-payouts#May 2026 Dahlia automatic transfer rules|May 2026 Dahlia automatic transfer rules]] — The May 2026 Dahlia Balance Settings Update and object release covers automatic transfers from the payments balance to a Financial Account, with per-currency rules and a separate destination `payout_method`.

- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#November 2026 Connect cross-border and Global Payouts comparison]] — Dated comparison of platform-funded external payouts, connected-account payouts, and reversal limits.
- [[source-stripe-payouts-start-of-day#November 2026 Connect customized start of day]] — Dated Connect guide for cutoff eligibility, connected-account Balance Settings, and the changeover for existing balances.
- [[source-stripe-connect-manage-connected-account-payouts#November 2026 managing connected-account payouts|Managing connected-account payouts]] — Dashboard control by account configuration, failed destination remediation and v1 payout events.
- [[source-stripe-payouts#November 2026 Connect payout schedule|Connect payout schedule]] — Balance Settings, loss-liability and Platform controls, and settlement-delay override and reset.

## Settlement and Currencies

- In the bank-account setup workflow, add one bank account per supported settlement currency in supported countries. Under the [[source-stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings#December 29, 2026 · Adds settlement currency management to Balance Settings|Balance Settings preview]] (`2026-10-28.preview`), Connect platforms can enable or disable settlement currencies for connected accounts without an external bank account for each currency. Read the default currency from `payments.default_settlement_currency`. For `payments.settlement_currencies`, only `enabled` and `disabled` are writable. A response may also show `restricted_by_application`. Non-platforms can manage their own accounts. Currency configuration alone does not establish payout eligibility.
- Charges presented in an enabled settlement currency settle without conversion.
- Payments presented in an unconfigured currency automatically convert to the default currency.
- With multiple bank accounts, select a default settlement currency. You can change it at any time. See [[source-stripe-payouts#December 29, 2026 · Receive payouts from Stripe|December 29 guide]].

**Account-level multi-currency settlement on December 29, 2026.** Stripe lists AE, AU, CH, EU, GB, GI, HK, LI, NO, SG and US. Enable currencies in settlement settings. Add a separate supported bank account in each payout currency in Payout settings. Payouts require the minimum balance for that currency. Avoiding conversion can save FX fees. Some non-primary currencies qualify for fee-free settlement. Where a fee applies, Stripe charges it when funds settle, before payout. The [[source-stripe-payouts#December 29, 2026 · Receive payouts from Stripe|December 29 guide]] does not enumerate the exempt currencies. See the [[source-stripe-payouts-multicurrency#December 29, 2026 · Multi-currency settlement|account-level guide]].

- [[source-stripe-connect-multi-currency-settlement#November 2026 Connect multi-currency settlement|Connect multi-currency settlement]] — Connected-account controls, same-region scope and non-primary settlement fees.

- [[source-stripe-payouts#July 2025 preview Balance Settings settlement timing rename|July 2025 preview Balance Settings settlement timing rename]] — July 2025 Accounts v2 preview changelog for the custom settlement timing override and omission default.

## Supported Bank Account Types

- Traditional checking/savings
- The May 2026 guide lists virtual accounts such as N26, Revolut and Wise, with a higher payout-failure caveat. The November guide requires a Japanese futsū or tōza account in the legal entity’s name and excludes services that do not open accounts in that name, such as Wise and Payoneer, for Japan payouts.
- Debit cards (instant payouts, if eligible)
- For eligible US businesses, payment proceeds settle into a Stripe financial account. Bank details are needed for payouts to an external account. The full guide separately describes an optional Stripe financial account destination for approved Stripe Capital financing.

The November 7, 2026 [[source-stripe-api-accounts-update|Connect Accounts v1 update reference]] says that by default, supplying `external_account` sets the new default payout destination for its currency and deletes the prior default if present. To add a destination without replacing the existing per-currency default, Stripe points to the separate bank account or card creation APIs.

- [[source-stripe-api-cards-object#External-account cards|External-account Card object]] — November 2026 API object reference for payout methods, field visibility and the effect of an errored card on scheduled payouts.

- [[source-stripe-api-customer-bank-accounts-object#External Account payouts and remediation]] — 2026-11-07 External Account bank status reference for available payout methods, failure, and remediation.

- [[source-stripe-api-external-account-bank-accounts-create]] — November 2026 Connect API reference for adding a bank payout destination and choosing the per-currency default.
- [[source-stripe-api-external-account-bank-accounts-delete]] — November 2026 direct deletion reference for a connected account's destination bank account, including per-currency default safeguards.
- [[source-stripe-api-external-account-bank-accounts-update]] — November 2026 API reference for editing a connected account's existing bank destination, including the documented re-enable call.
- [[source-stripe-api-external-account-cards-create]] — November 2026 API reference for adding a connected account card destination and choosing the per-currency default.
- [[source-stripe-api-cards-object#Delete an external-account card]] — November 2026 direct card deletion reference, including per-currency default safeguards.
- [[source-stripe-api-cards-object#Update an external-account card]] — November 2026 direct update reference for an existing card destination and the per-currency default.

## Country Coverage (80+ countries)

Major native (non-cross-border) markets: US, UK, EU, Australia, Canada, India, Japan, Singapore, Hong Kong, Mexico, Brazil, New Zealand, Thailand.

Most other countries require cross-border payout accounts. Bank account format varies by country (IBAN for EU, SWIFT+account for many others, local formats for US/UK/AU/CA/IN/JP/SG/HK/MX/BR).

## Instant Payouts

The May and November 2026 Dashboard guides list 36 account countries. For eligible accounts, funds typically settle within 30 minutes, including weekends. The May guide quoted **1%** (CA/EU/UK/SG/NO/HK/MY) or **1.5%** (US/AU/NZ/AE). The November guide retains the per-payout fee and pre-deduction without percentages. Multi-currency settlement is unsupported. Daily limits use request time and regional resets, with up to 10 payouts and a separate daily maximum amount. `instant_available` is capped by the remaining daily limit and includes eligible card funds after charge completion and ACH/SEPA after settlement. The destination table allows debit cards or eligible bank accounts in the US, GB, Euro Area, SE, DK, AU and SG, bank accounts only in HK, and debit cards only in the other listed destination row. Use `method: 'instant'` with an eligible `destination` for API requests. See [[source-stripe-payouts-instant#Institution and rail directory|the dated institution directory]] for country, rail and destination details.

**Advance funding** (when payout exceeds available balance): Stripe pulls from pending balances, creating `advance_funding` transactions (one per day of pending funds pulled) and one `advance` transaction (credits available balance). For failed or canceled Instant Payouts, Stripe creates offsetting balance transactions to reverse the corresponding `advance` and `advance_funding` entries. Negative available balance: advance funding skips dates where cumulative balance is still negative. Filter via `stripe.balanceTransactions.list({ source: 'po_xxx' })`. See [[source-stripe-payouts-instant]].

See the November 7, 2026 [[source-stripe-api-balance-balance-object|Balance object reference]] for the API's `instant_available` field and its relationship to the separate available and pending fields.

- [[source-stripe-api-account-sessions-object#July 2025 preview embedded Instant Payouts promotion|July 2025 preview embedded Instant Payouts promotion]] — July 2025 preview changelog for the Connect embedded Instant Payouts promotion component and Account Session fields.
- [[source-stripe-api-account-sessions-object#July 2025 Basil embedded Instant Payouts promotion|July 2025 Basil embedded Instant Payouts promotion]] — July 2025 Basil changelog for the Connect embedded Instant Payouts promotion component and its Account Session scope.

- [[source-stripe-connect-instant-payouts#November 2026 Connect Instant Payouts|Connect Instant Payouts]] — Platform daily limit, destination eligibility and application-fee net amount.

## Next-Day Settlement

The November 2026 guide lists 24 Dashboard-user countries and directs platforms to their account team for connected-account access. Eligible domestic funds become available in the Stripe balance the next business day. On a daily automatic schedule Stripe sends eligible funds to the bank then, with receipt subject to bank timing. The guide gives regional exclusions and thresholds. May listed US-only Dashboard access and a 0.6% monthly fee. November retains a monthly assessment on the previous month’s accelerated charges and gives no percentage. Instant Payouts are on demand and charged per payout. See [[source-stripe-payouts-next-day]] and [[source-stripe-payouts-instant]].

## Minimum Balance

The May and November 2026 guides describe paying out only the available funds above an enabled minimum on each automatic payout schedule. The reserve covers anticipated refunds, disputes and fees and is unavailable in Brazil, India and Thailand. Stripe generally recommends four to five times average daily processing volume. The reconciliation report includes a retained-amount transaction in the example currency. Platforms configure individual connected accounts using the Balance Settings API's `minimum_balance_by_currency`. Adding a currency preserves the existing minimum balance settings for other currencies. Stripe recommends explaining the effect on payouts to those customers beforehand. See [[source-stripe-payouts-minimum-balance]].

- [[source-stripe-payouts-minimum-balance#August 2025 preview Balance Settings payments wrapper|August 2025 preview Balance Settings payments wrapper]] — August 2025 preview changelog for the Balance Settings Payments wrapper and historical request and response scope.
- [[source-stripe-payouts-minimum-balance#September 2025 preview per-currency payout minimums|September 2025 preview per-currency payout minimums]] — The September 30, 2025 preview maps the connected-account minimum-balance field on Balance Settings Update and the object, with amounts in each currency’s minor units.

## Customized Start of Day

Customized start of day groups automatic payout contents by a local-day cutoff for reconciliation. Stripe's November 7, 2026 direct guide lists AU, HK, ID, IN, JP, MY, NZ, PH, SG and TH and offers an email preview request with unspecified eligibility. It describes the default as local midnight with some APAC exceptions. Connected accounts without the full Stripe Dashboard or under platform control inherit the platform cutoff. The linked Connect guide describes platform customization in selected markets and a private preview for US connected accounts. In the direct Dashboard, use **Settings** → **Linked accounts and payouts** → **Settlement and transfer rules** → **Start of day**. Changes take effect at the new cutoff and pre-change transactions retain their original payout settings and timing. The May 11 capture documented a UTC-midnight default with some APAC exceptions, a preceding Dashboard path and a common platform-selected cutoff for Express and Custom accounts. See [[source-stripe-payouts-start-of-day]].

## Statement Descriptors

Set the account descriptor for automatic and manual payouts in Dashboard payout settings. For a single manual payout, the Dashboard balance overview or API `statement_descriptor` can override it. For Connect, a configured platform default applies only if precedence reaches it, the platform pays Stripe fees or has platform controls for the account, and the connected account both lacks API access and cannot use `read_write` OAuth. No Dashboard access satisfies both access conditions. If no descriptor applies, the fallback is `STRIPE`, subject to external factors such as the processing bank. The November 7, 2026 guide maps standard US ACH payouts to the 10-character ACH Company Entry Description and says Stripe silently truncates longer values before submission. The generic payout API request maximum is 22 characters. The beneficiary bank decides what appears. See [[source-stripe-payouts-statement-descriptors]].

## Trace IDs

Unique banking partner identifier for tracking missing/delayed payouts. Provide to bank if payout missing after 10 business days. Statuses: `pending` (not yet received), `supported` (`payout.trace_id.value`), `unsupported`. Available up to 10 days post-paid. Unsupported: Argentina, Bolivia, Chile, Colombia, Egypt, Japan, Philippines, UK Instant Payouts. See [[source-stripe-payouts-trace-ids]].

- [[source-stripe-api-payouts-object#December 2024 Acacia payout trace ID requiredness|December 2024 Acacia payout trace ID requiredness]] — 2024-12-18.acacia changelog for Payout trace field requiredness, separate from trace availability.

## Reconciliation

**Automatic payouts**: reconcilable via Dashboard, payout reconciliation report, or API. **Manual payouts**: Stripe cannot identify included transactions — merchant responsible.

The November 2026 [[source-stripe-api-payouts-object#Reconciliation|Payout object reference]] scopes listing the included Balance Transactions to standard automatic payouts with `reconciliation_status=completed`. Use the separate reconciliation guide for the Dashboard/report routes and API paging.

**API flow**: get payout ID (`po_xxx`) → `stripe.balanceTransactions.list({ payout: 'po_xxx' })` → optional `expand: ['data.source']` to inline Charge/Refund objects. Listen for `payout.reconciliation_completed` webhook. This payout reconciliation flow lists `charge`, `refund`, `stripe_fee`, and `payout` as examples of BalanceTransaction `type` values. See [[source-stripe-payouts-reconciliation]].

The November 7, 2026 [[source-stripe-api-balance-transactions-object|Balance Transaction object reference]] defines `net = amount - fee` in the smallest currency unit. Its `status` and `available_on` describe availability of the net funds in the Stripe balance. Stripe points to `reporting_category` for accounting classification.

- [[source-stripe-bank-reconciliation]] — November 2026 Dashboard guide to reconciling eligible automatic payouts with bank deposits.

- [[source-stripe-payouts-minimum-balance#December 2024 Acacia payout minimum balance transactions|December 2024 Acacia payout minimum balance transactions]] — 2024-12-18.acacia changelog for the matching negative hold and positive release on automatic payout minimums.

## Sources

- [[source-stripe-payouts-instant#November 2026 · payouts/instant-payouts-with-advance-funding]] — November 2026 Instant Payouts advance-funding guide covering dated pending balance debits, reversals, negative balances and reconciliation by payout token.

> [!note] November 7 advance-funding example
> The November 7 advance-funding guide describes the offsetting entries for failed or canceled Instant Payouts. See [[source-stripe-payouts-instant#November 2026 · payouts/instant-payouts-with-advance-funding]].

- [[source-stripe-payouts-multicurrency#November 2026 · payouts/multi-currency-settlement]] — November 2026 account-level multi-currency settlement guide covering presentment, currency setup, payout minimums and non-primary settlement fees.

> [!note] Settlement fees
> Avoiding conversion could save FX fees. Some non-primary currencies qualified for fee-free settlement. Stripe charged any applicable settlement fee when the funds settled. See [[source-stripe-payouts-multicurrency#November 2026 · payouts/multi-currency-settlement]].

- [[source-stripe-payouts-trace-ids#November 2026 · payouts/trace-id]] — November 2026 guide to payout Trace ID retrieval, status changes, bank inquiries and destination exceptions.

- [[source-stripe-no-code-payout]] — November 2026 no-code Connect guide to funding a platform balance and paying connected accounts through the Dashboard, a separate flow from collecting subscription fees from connected account balances.
- [[source-stripe-payments-balances]] — November 7, 2026 guide to Stripe balance availability, country and payment method settlement schedules, eligible faster access options and negative balance management.


- [[source-stripe-payouts]] — payout timing, schedule options, multi-currency, 80+ country bank account tables
- [[source-stripe-payouts-reconciliation]] — reconciliation: API flow, BalanceTransaction types, expand pattern
- [[source-stripe-payouts-trace-ids]] — Trace IDs: 3 statuses, access methods, unsupported countries
- [[source-stripe-payouts-statement-descriptors]] — May and November guides to configuration precedence, standard US ACH truncation, and beneficiary-bank display
- [[source-stripe-payouts-multicurrency]] — Account-level settlement currencies, bank accounts, non-primary settlement fees and payout minimums.
- [[source-stripe-payouts-next-day]] — May and November 2026 next-day settlement guides with dated country, balance, bank timing and fee qualifications.
- [[source-stripe-payouts-instant]] — May and November Dashboard guides to 36 listed countries, typical payout arrival, fees and amount limits, eligible balance, and destinations
- [[source-stripe-payouts-start-of-day]] — Automatic payout grouping by local-day cutoff, dated direct and Connect availability, and original transaction settings
- [[source-stripe-payouts-minimum-balance]] — May and November 2026 guides for retaining a reserve on automatic payouts, reconciling it and configuring connected-account currency settings.

- [[source-stripe-accounting-integrations]] — November 2026 accounting guide for QuickBooks Desktop IIF export and the distinct QuickBooks Online import route.

- [[raw/stripe-api-payouts-2026-11-07]] — Payouts v1 endpoints and payout event references. See the existing reconciliation route for component transactions.

- [[source-stripe-api-account-sessions-object#August 2025 Basil embedded Payout Details|August 2025 Basil embedded Payout Details]] — August 2025 Basil changelog for the separate embedded Payout Details view and Account Session request and object paths.
- [[source-stripe-api-account-sessions-object#August 2025 Basil embedded Payout Details public preview|August 2025 Basil embedded Payout Details public preview]] — August 2025 public-preview announcement for the embedded Payout Details component with a Basil request header.

- [[source-stripe-payouts#November 2026 Connect external payout reversal]] — Connect external bank payout reversal and its eligibility, status and event boundaries.

- [[source-stripe-payouts-statement-descriptors#November 2026 Connect payout default descriptors]] — Connect platform and connected-account default payout statement descriptors.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-balance-settings-api-settlement-currency-management-ga#December 29, 2026 · Makes settlement currency management generally available in the Balance Settings API|Makes settlement currency management generally available in the Balance Settings API]] — December 16, 2026 Stripe changelog announcing general availability of `Balance Settings API` settlement currency management for own and connected accounts and required response fields in `2026-12-16.preview`.
- [[source-stripe-changelog-endive-2026-12-16-settlement-currency-management-via-balance-settings-ga#December 29, 2026 · Adds settlement currency management to the Balance Settings API|Adds settlement currency management to the Balance Settings API]] — December 16, 2026 `2026-12-16.endive` changelog for Balance Settings settlement currency updates on own and Connect connected accounts and the bank account requirement for payouts.

- [[source-stripe-payouts-instant#December 29, 2026 · Instant Payouts for Stripe Dashboard users|Instant Payouts for Stripe Dashboard users]] — December 29, 2026 Stripe Dashboard guide to requesting Instant Payouts, interpreting `instant_available` and applying regional daily limits.
- [[source-stripe-payouts-instant#December 29, 2026 · Institution support for Instant Payouts|Institution support for Instant Payouts]] — December 29, 2026 Stripe Instant Payouts institution directory covering country selection, supported markets and local currency requirements.
- [[source-stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings#December 29, 2026 · Adds settlement currency management to Balance Settings|Adds settlement currency management to Balance Settings]] — October 28, 2026 `2026-10-28.preview` changelog for Balance Settings settlement currency updates and default currency lookup on connected and own accounts.

- [[source-stripe-payouts-statement-descriptors#December 29, 2026 · Payout statement descriptors|Payout statement descriptors]] — December 29, 2026 Stripe Connect guide to platform-wide payout descriptor eligibility, OAuth access and connected-account Balance Settings.

- [[source-stripe-connect-instant-payouts#December 29, 2026 · Instant Payouts for Connect|Instant Payouts for Connect]] — Stripe Connect guide to checking connected-account eligibility and choosing the Instant Payout amount by fee collection method.
- [[source-stripe-connect-payouts-bank-accounts#December 29, 2026 · Manage payout accounts for connected accounts|Manage payout accounts for connected accounts]] — Stripe Connect guide for viewing connected-account payout destinations and managing bank accounts or debit cards directly when the connected account lacks a Stripe-hosted Dashboard.
- [[source-stripe-payouts#December 29, 2026 · Receive payouts from Stripe|Receive payouts from Stripe]] — Stripe’s December 29, 2026 guide to scheduling bank payouts, qualifying for default settlement timing and handling negative payout amounts in events.

- [[source-stripe-api-capital-connect-financing-object#December 29, 2026 · The Financing offer object|The Financing offer object]] — Stripe Capital Financing offer object reference for connected account country at creation, environment and offer status

- [[source-stripe-payouts-next-day#December 29, 2026 · Next-day settlement|Next-day settlement]] — Stripe next-day settlement guide covering Dashboard eligibility, balance availability, bank payout timing and regional limits.
- [[source-stripe-connect-multi-currency-settlement#December 29, 2026 · Enable multi-currency settlement|Enable multi-currency settlement]] — Stripe Connect guide to regional eligibility, settlement currency controls, default currencies and non-primary settlement fees
- [[source-stripe-connect-manage-connected-account-payouts#December 29, 2026 · Manage connected account payouts|Manage connected account payouts]] — Stripe Connect guide to connected-account payout controls, cross-region payout options and failed payout recovery.
- [[source-stripe-payouts-start-of-day#December 29, 2026 · Customized start of day|Customized start of day]] — Stripe’s December 29, 2026 Dashboard guide to automatic payout cutoffs, default time zones, listed markets and when changes take effect.
- [[source-stripe-payouts-reconciliation#December 29, 2026 · Payout reconciliation|Payout reconciliation]] — Stripe payout reconciliation guide for automatic payout itemization, source matching and Connect account permissions.
- [[source-stripe-payouts-multicurrency#December 29, 2026 · Multi-currency settlement|Multi-currency settlement]] — December 2026 Stripe account-level multi-currency settlement guide covering currency setup, disabling, payout minimums and settlement fees.

- [[source-stripe-payments-balances#December 29, 2026 · Balances and settlement time|Balances and settlement time]] — Stripe’s December 29, 2026 guide to balance availability, qualification for default settlement timing and separate first payout scheduling.

- [[source-stripe-no-code-payout#December 29, 2026 · Pay out to people|Pay out to people]] — December 29, 2026 no-code Connect guide to Dashboard payouts and how transfer method and region affect settlement for refunds, disputes and negative balances.

---
title: "Bank Transfers (Stripe)"
type: concept
category: technology
tags: [stripe, bank-transfers, customer-balance, payments, ach, sepa, swift, wire]
---

## Definition

Stripe Bank Transfers is a push-payment method where customers send funds to a virtual bank account number that Stripe provides. Stripe uses this virtual account for reconciliation without exposing the merchant's real account details. Funds are held in a **customer cash balance** to handle overpayment and underpayment before being applied to invoices or payments.

## Key Properties

| Property | Value |
| --- | --- |
| Currencies | EUR, GBP, JPY, MXN, USD |
| Payment confirmation | November 7, 2026 overview: **delayed**; access is labeled **instant provisional**. Customer funding and reconciliation precede the documented completed-payment step, and standard payout timing applies. May 5, 2026 properties panel said **No**. |
| Recurring payments | Yes (requires customer action to fund) |
| Disputes | Conflict in November 7 overview: capability row says USD only; detailed reversal section discusses USD and CAD. CAD applicability is unresolved here. |
| Manual capture | No |
| Refunds | Yes / Partial yes |
| API enum | `customer_balance` |
| Requires redirect | No |

## Business Locations

- **EUR or USD**: 34 countries (AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HR, HU, IE, IT, LI, LT, LU, LV, MC, MT, NL, NO, PL, PT, RO, SE, SI, SK, SM, US)
- **GBP**: November 7, 2026 overview lists AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HK, HR, HU, IE, IT, LI, LT, LU, LV, MC, MT, NL, NO, PL, PT, RO, SE, SG, SI, SK, SM, US; the May 5 capture listed GB only. This is merchant-account eligibility for GBP, not a statement that cross-border payments are supported.
- **JPY**: JP only
- **MXN**: MX only

## Customer Balance Model

Unlike card payments, Stripe cannot control the amount a customer pushes. Funds land in the **customer cash balance**:

- Stripe **attempts** to return unreconciled funds held for **more than 75 days**; it may contact the customer for missing bank details. A return attempt is not a completed refund.
- If Stripe can't determine bank account info by **90 days** → swept to merchant's Stripe balance
- EU EUR payments: beneficiary name must exactly match business name on Stripe to avoid screening delays

## Product Support

Supported: Connect, Checkout (non-subscription, non-setup modes), Payment Element, Subscriptions, Invoicing.
Unsupported in the overview's product rows: Payment Links, Express Checkout Element, Mobile Payment Element and Customer Portal. The November 7, 2026 cross-border row and unsupported-features paragraph also label International transfers unsupported; its US wire section nevertheless discusses domestic and international SWIFT receipt for US bank-transfer users. See the unresolved [[source-stripe-bank-transfers]] wire conflict before deciding account, currency or rail eligibility.

The November 7 overview lists Checkout Sessions and PaymentIntents as supported APIs; its PaymentIntent payment-method enum is `customer_balance`. SetupIntents, manual capture, and `setup_future_usage` are unsupported. Checkout excludes subscription and setup mode; Invoices and Subscriptions require `send_invoice` collection. The May 5, 2026 acceptance guide separately documents a hosted Checkout Session flow backed by a PaymentIntent. Its November variant index links an Elements Checkout Sessions route, whose detailed prerequisites and behavior were not captured. See [[source-stripe-bank-transfers-accept-payment]].

- [[source-stripe-invoicing-bank-transfer#November 2026 bank transfer payments for invoices]] — Dated invoice configuration, USD and GBP default scope, and invoice-specific reconciliation controls.

## International and Domestic Wires

The November 7 overview's US wire section says US bank-transfer users can accept domestic and international SWIFT wires; international wires can take 3–5 business days to settle into the cash balance, Stripe does not refund them, and US accounts accept SWIFT in USD only. The same capture also labels cross-border payments unsupported and says International transfers are unsupported. Treat exact account, currency, and rail eligibility as unresolved by this overview.

## Disputes

- **USD (ACH)**: the November 7, 2026 detailed section says a remitting-bank reversal must be sent no later than five days after payment, with evidence supplied to the bank. The capability row separately limits dispute support to USD transactions.
- **CAD (ACH)**: the same detailed section says reversals are initiated by the remitting bank and honored by the beneficiary bank. Its USD-only capability row and presentment-currency list do not establish CAD payment or dispute availability; applicability remains unresolved.
- **Other currencies**: the detailed section says bank transfers cannot be reversed except USD and CAD. Read that dated statement with the capability-row conflict; do not infer a universal or current irreversibility rule from this page.

## Sender Information API

`stripe.customers.retrieveCashBalanceTransaction(customerId, transactionId)` — returns `type: 'funded'` with region-specific sender details:

| Region | Fields |
| --- | --- |
| EU | `bic`, `iban_last4`, `sender_name`, `network` (sepa) |
| GB | `account_number_last4`, `sender_name`, `sort_code` |
| JP | `sender_bank`, `sender_branch`, `sender_name` |
| MX | `clabe_last4`, `sender_bank`, `sender_name` |
| US | `sender_name`, `network` (open response enum). Previously `ach`, `domestic_wire_us` or `swift`. [[source-stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types#December 29, 2026 · Adds RTP and FedNow as US bank transfer network types for cash balance transactions\|`2026-10-28.endive`]] adds `rtp` and `fednow` only when the upstream bank classifies the transfer accordingly. Existing transactions are unaffected. Handle unknown values. |

## Refunds

Three distinct paths are documented in [[source-stripe-bank-transfers-refunds]]:

1. **Bank-transfer payment → customer bank**: Stripe needs destination bank details and may request them by Customer email (or `instructions_email`); missing Customer email can make refund creation fail. A payment can be refunded within 180 days of creation, and each bank-directed refund, including a partial refund, might incur a fee. Its Refund can move `requires_action` → `pending` → `succeeded`; a bank return can move it back to `requires_action`. `pending` is processing, while `succeeded` marks successful payout.
2. **Bank-transfer payment → customer cash balance**: choose **Customer cash balance** as the Dashboard refund destination. This succeeds immediately and is free. The pinned guide does not document a `destination: 'customer_balance'` API argument for this path.
3. **Available cash balance → customer bank**: use the Customer's cash-balance Dashboard refund flow or create a Refund with `origin: 'customer_balance'`, `customer`, `amount`, and `currency`, optionally `instructions_email`. This is a return of available cash balance, distinct from refunding a PaymentIntent.

The bank-directed **payment refund** can be canceled while it is still `requires_action` and before bank details arrive, using the payment Dashboard or `POST /v1/refunds/{id}/cancel` (older Node example: `stripe.refunds.cancel({ refund: id })`). An **available cash-balance return** can be canceled only before bank details arrive, through the Dashboard; cancellation credits the amount back to available cash balance.

**45-day warning:** The pinned guide says 45 days from the customer's receipt of the bank-detail request and a return to customer cash balance, but its status table says `failed` at 45 days after Refund creation and nearby prose says `refund.failed` with a return outside Stripe. Those clock and funds-destination statements are unresolved in the capture. Confirm the Refund and balance state rather than treating creation or `pending` as customer receipt.

International (SWIFT) refunds and automated refund emails are **not supported**; the guide describes a separate manual return path.

## Connect

All charge types supported. `on_behalf_of` not supported. Direct charges require the connected account to have activated the bank transfers capability.

- [[source-stripe-api-capabilities#June 2024 bank transfer capability migration|June 2024 bank transfer capability migration]] — Dated bank transfer capability deprecation and buyer-location replacements.

## Virtual Bank Account Numbers (VBANs)

VBANs are **permanent** — once allocated to a customer they belong to them forever; any future funds go to their cash balance. Stripe reuses an existing VBAN if one matches the customer and country.

**Allocation triggers**: PaymentIntent with `customer_balance` PM, Invoice with `customer_balance` PM, or Funding Instructions API (proactive).

**Best practices**: only allocate VBANs to customers likely to pay; don't assign to inactive customers or in registration flows.

**Per-region limits**:

| Region | Daily | Lifetime | Fee beyond |
| --- | --- | --- | --- |
| US | 10,000 | — | — |
| UK | 5,000 | — | — |
| EU | 5,000 | 50,000 | Yes (>1,000 EU allocations) |
| JP | 1,000 | — | — |
| MX | 1,000 | — | — |

## Integration — PaymentIntents

**Create PaymentIntent** with `payment_method_types: ['customer_balance']`, `funding_type: 'bank_transfer'`, and region-specific `bank_transfer.type`:

| Region | `bank_transfer.type` | Notes |
| --- | --- | --- |
| US | `us_bank_transfer` | |
| UK | `gb_bank_transfer` | |
| EU | `eu_bank_transfer` + `country` | In the May 5, 2026 manual examples, the request's country selects IBAN localization; Dashboard-managed selection uses Customer or Stripe-account country. The guide says new localized VBANs are unavailable for ES. |
| JP | `jp_bank_transfer` | May 5 automatic-method examples include `return_url`; manual examples omit it. |
| MX | `mx_bank_transfer` | May 5 automatic-method examples include `return_url`; manual examples omit it. |

Or use `automatic_payment_methods: { enabled: true }`. If customer balance covers amount → immediate `succeeded`.

**May 5, 2026 PaymentIntent funding events**: First confirmation with insufficient balance emits `payment_intent.requires_action`, including when pre-existing cash balance partially applies. Later incoming funds that still leave the Intent incomplete emit `payment_intent.partially_funded`; `payment_intent.succeeded` marks completion. Changing a partially funded Intent amount returns applied funds to customer balance; other open Intents may receive them automatically, while manual reconciliation requires reapplication.

**Reconciliation**: automatic by default; override per customer: `cash_balance.settings.reconciliation_mode = 'manual'`.

**Testing**: `POST /v1/test_helpers/customers/{id}/fund_cash_balance` or `stripe test_helpers customers fund_cash_balance`.

- [[source-stripe-customer-balance-funding-instructions#November 2024 Acacia bank transfer beneficiary details|November 2024 Acacia bank transfer beneficiary details]] — 2024-11-20.acacia changelog for ABA and SWIFT beneficiary details in funding instructions and PaymentIntent next actions.
- [[source-stripe-bank-transfers-accept-payment#December 2024 Acacia bank transfer beneficiary addresses|December 2024 Acacia bank transfer beneficiary addresses]] — 2024-12-18.acacia changelog for beneficiary address fields on IBAN, sort code, SPEI and zengin instructions.

## Checkout Constraints

Payment mode only (no subscription/setup mode). Single currency. One-time line items only. Customer must be specified in session. Delayed notification method.

## Subscription integration

Requires `collection_method='send_invoice'` and `payment_method_types=['customer_balance']`. Cash balance is central — every bank transfer subscription must have an associated Customer/Account. Set `days_until_due` for the payment window.

Invoice sent when due → auto-paid if cash balance sufficient → otherwise includes bank transfer instructions + Hosted Invoice Page link. Reconciliation (auto or manual) runs when funds arrive.

Accounts v2: manage cash balance via `v1/customers/acct_xxxxx/cash_balances`.

- [[raw/stripe-billing-subscriptions-bank-transfer-2026-11-07]] — November guide for subscription collection using bank transfer.

## Sources

- [[source-stripe-payments-mx-bank-transfers]] — November 2026 Mexico bank transfers guide covering domestic MXN payments, Citi confirmation timing, refund failures and Connect charge naming.

> [!warning] Contradiction
> The Mexico guide marked recurring payments unsupported while allowing customer-funded subscription balances, described gated access to `on_behalf_of` and prohibited refund cancellation. These qualifications conflict with the general concept’s broader statements. See [[source-stripe-payments-mx-bank-transfers]].

- [[source-stripe-payments-sources-credit-transfers]] — Deprecated Sources credit transfer guide covering ACH migration, method-specific limits and Multibanco beta product support for customers in Portugal.

- [[source-stripe-payments-customer-balance-ach-ct-automigration]] — Deprecated guide to automatic ACH Credit Transfer migration for USD invoices and subscriptions, including webhook and Billing API changes.
- [[source-stripe-payments-customer-balance-direct-sepa-ct-sources-migration]] — Superseded direct SEPA Credit Transfer migration guide covering EUR bank transfers on PaymentIntents, bank-detail checks and legacy integration retirement.
- [[source-stripe-payments-customer-balance-direct-sources-migration]] — Deprecated direct Sources or Charges migration guide for legacy ACH Credit Transfers, covering bank-detail verification and the switch to USD bank transfers on PaymentIntents.
- [[source-stripe-payments-customer-balance-invoicing-migration]] — Deprecated Invoicing and Billing migration guide for legacy ACH Credit Transfers, covering USD bank-detail continuity, staged rollout and separate Sources API usage checks.
- [[source-stripe-payments-customer-balance-invoicing-sepa-ct-migration]] — November 2026 Invoicing and Billing migration guide for legacy SEPA Credit Transfers, same-customer bank detail checks and individual EUR bank transfer rollout.

> [!warning] Contradiction
> The EUR SEPA migration guide’s deprecation notice addresses ACH and USD and gives no SEPA removal date. See [[source-stripe-payments-customer-balance-invoicing-sepa-ct-migration]].

- [[source-stripe-payments-customer-balance-migrating-from-sepa-credit-transfer]] — Deprecated November 2026 SEPA Credit Transfer migration guide covering Source conversion, customer migration triggers and replacement EUR virtual bank accounts.

> [!warning] Contradiction
> The deprecated SEPA migration guide says old virtual accounts reject incoming funds without notice but also says new transfers to the Source account reach customer cash balance. Old-account routing remains unresolved. See [[source-stripe-payments-customer-balance-migrating-from-sepa-credit-transfer]].

- [[source-stripe-payments-customer-balance-migrating-from-sources]] — Deprecated ACH Credit Transfer migration guide covering the move from Sources to USD Bank Transfers, customer migration triggers and virtual account continuity.

> [!warning] Contradiction
> The migration table describes unreconciled funds as returned to the customer, while the overview allows a sweep to the merchant’s balance if bank details remain unavailable by 90 days. See [[source-stripe-payments-customer-balance-migrating-from-sources]].

- [[source-stripe-payments-customer-balance-sepa-ct-connect-migration]] — Deprecated Standard Connect guide for migrating SEPA Credit Transfer direct charges to EUR Bank Transfers, including VBAN changes and migration checks.
- [[source-stripe-payments-customer-balance-standard-connect-migration]] — Deprecated Standard Connect direct-charge migration guide covering ACH Credit Transfers, USD Bank Transfers, bank-detail continuity and Stripe-assisted rollout.

> [!warning] Contradiction
> The mandatory migration notice conflicts with the guide’s continued legacy-use guidance. The guide also uses both `bank_transfer_payments` and `us_bank_transfer_payments` for activation checks. See [[source-stripe-payments-customer-balance-standard-connect-migration]].

- [[source-stripe-bank-transfers-vban#November 2026 · payments/customer-balance/virtual-bank-account-numbers]] — November 7, 2026 customer balance guide covering VBAN allocation, invoice amount due, reconciliation and regional limits.

> [!warning] Contradiction
> The existing concept and May 5, 2026 guide list 1,000 new Japanese VBANs every 24 hours. The November 7, 2026 guide lists 600. See [[source-stripe-bank-transfers-vban#November 2026 · payments/customer-balance/virtual-bank-account-numbers]].

- [[source-stripe-bank-transfers]] — May 5 and November 7, 2026 full overviews: virtual-account and customer-cash-balance model, expanded GBP account eligibility, Checkout Sessions and PaymentIntents support, sender-info examples, Connect, and unresolved cross-border/SWIFT and USD/CAD dispute contradictions.
- [[source-stripe-bank-transfers-accept-payment]] — May 5, 2026 full PaymentIntent, Checkout and Direct API guide, plus November 7 variant-index navigation (including an unread Elements Checkout Sessions route); consult the source's dated qualifications.
- [[source-stripe-bank-transfers-vban]] — VBAN permanence, allocation triggers, best practices, per-region daily/lifetime limits
- [[source-stripe-bank-transfers-refunds]] — three payment-refund/cash-balance return paths, distinct cancellation routes, captured 45-day wording conflict, dated 180-day and SWIFT limits, and test helpers
- [[source-stripe-subscriptions-bank-transfers]] — subscription setup: send_invoice+customer_balance required, days_until_due, cash balance auto-pay, reconciliation flow

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types#December 29, 2026 · Adds RTP and FedNow as US bank transfer network types for cash balance transactions|Adds RTP and FedNow as US bank transfer network types for cash balance transactions]] — Stripe `2026-10-28.endive` changelog for RTP and FedNow response values on US bank transfer Cash Balance Transactions.

- [[source-stripe-bank-transfers#December 29, 2026 · Bank transfer payments|Bank transfer payments]] — December 29, 2026 bank transfer overview covering GBP business locations including JP, activation review, customer balance reconciliation and unresolved wire and dispute limits.

- [[source-stripe-invoicing-bank-transfer#December 29, 2026 · Bank transfer|Bank transfer]] — December 2026 Stripe invoice bank transfer guide covering setup, misapplied payment correction and the Connect partial-payment restriction.

---
title: "Customer Balance (Stripe)"
type: concept
category: technology
tags: [stripe, customer-balance, bank-transfers, payments, reconciliation, invoicing]
---

## Definition

The Stripe customer balance is a per-customer ledger with two distinct sub-balances:

| Type | Purpose | Usable for payment? |
| --- | --- | --- |
| **Cash balance** | Reconciliation layer for incoming bank transfers | Yes — up to available amount |
| **Invoice balance** | Liability offset between merchant and customer | No direct payment. The balance normally applies at the next matching-currency invoice finalization. The `2026-11-18.preview` API can apply existing credit to an eligible open invoice. |

## Cash Balance

Funds flow in when customers overpay via bank transfer or when transfers aren't automatically reconciled. Each customer can hold cash balances in multiple currencies (one per accepted bank transfer currency).

**Constraints.** A cash balance cannot be topped up directly. It funds future payments or returns to the customer’s bank account and is neither a digital wallet nor e-money. The Dashboard-only [[source-stripe-payments-customer-balance-move-balance#December 29, 2026 · Move funds between customer cash balances|private preview for misdirected bank transfers]] lets an Admin or Operator with enabled access and customer edit permission move available incoming funds between customers on the same Stripe account in the same currency, up to the available source balance. Unreconcile any funds already applied to a payment or invoice first.

**Refund and return routes**: A bank-transfer payment refunded to the Customer cash balance through the Dashboard succeeds immediately and is free; this differs from returning available cash balance to the customer's bank. For the latter, [[source-stripe-bank-transfers-refunds]] documents a Refund with `origin: 'customer_balance'`, Customer ID, amount, and currency, or a Dashboard flow. An unprocessed return can be canceled through the Dashboard before bank details arrive, crediting the amount back to available cash balance. Bank-directed Refunds can require details and pass through `requires_action` and `pending`; those states do not show customer receipt. The captured guide has unresolved 45-day clock and post-failure funds-location wording (new raw lines 19, 49, 54; old raw lines 18, 52, 57).

**Retrieve**: expand `cash_balance` on the Customers API. A Customers v1 customer uses its `cus_` ID; a customer-configured Accounts v2 Account uses its `acct_` ID as the path parameter at `GET /v1/customers/acct_xxxxx`. The November 2026 guide says Accounts v2 was generally available for Connect users, in public preview for other Stripe users, and required a preview API version for preview participants. The May Node.js example uses `stripe.customers.retrieve(id, { expand: ['cash_balance'] })`. See [[source-stripe-customer-balance]] for the dated route. Separately, the November funding-instructions guide uses a customer-configured Account ID at `/v1/customers/acct_xxxxx/funding_instructions`; this is a funding-instructions route, not cash-balance retrieval, and does not establish account-specific access. See [[source-stripe-customer-balance-funding-instructions]].

**Pay from cash balance**: The November 2026 guide first says to enable bank transfers in Dashboard. Create a PaymentIntent with `payment_method_data.type: 'customer_balance'`, the amount/currency, and `customer_account` for a customer-configured Accounts v2 Account or `customer` for Customers v1; its example sets `confirm: true`. The May Node.js example also includes `payment_method_types: ['customer_balance']`, while November curl omits it, without proving API removal. The page says sufficient available cash succeeds and insufficient cash fails; verify the actual Intent state before treating a request or return URL as payment success. See [[source-stripe-customer-balance]].

The [[source-stripe-customer-balance#December 29, 2026 · The Cash balance object|December 29 Cash Balance reference]] permits deleting a Customer once every cash balance is zero. A positive balance in any currency blocks deletion.

The November 2026 [[source-stripe-customer-balance#Cash Balance object and Customer deletion|Cash Balance object reference]] says a Customer with any cash balances cannot be deleted, even if the balance is zero.

The November Billing Customer invoice balance guide allows a Customer with a cash balance to be deleted only at zero (raw line 227), while the November Cash Balance object reference prohibits deletion even at zero (raw line 30). The November Customers Delete reference did not resolve that disagreement. See [[source-stripe-customer-balance#Cash Balance object and Customer deletion]].

- [[source-stripe-api-customers-delete#Cash balance and historical retrieval]] — 2026-11-07 Customers v1 deletion contract and Cash Balance object restriction.

- [[raw/stripe-billing-subscriptions-bank-transfer-2026-11-07]] — November guide for subscription collection using bank transfer.

- The [[source-stripe-js#November 2026 Customer Balance browser confirmation|Customer Balance browser confirmation reference]] locates the three PaymentIntent outcomes, the explicit `handleActions: false` option, and the browser funding fields.

## Reconciliation

**Modes**: `automatic` (default) or `manual`. Override per customer: `stripe.customers.update(id, { cash_balance: { settings: { reconciliation_mode: 'manual' } } })`. Reset with `merchant_default`.

**Automatic priority order** (US/UK/EU/MX, November 7, 2026 capture):

1. Match transfer reference → single invoice number (capped at the triggering transfer amount).
2. Match transfer reference → single incomplete PI by `display_bank_transfer_instructions.reference` (same cap).
3. Match the exact *available cash balance* to a group of 1–5 invoices and PIs → smallest group → most invoices → oldest PIs.
4. Fully fund eligible invoices, oldest **due** first.
5. Apply remainder to oldest incomplete PIs.

The full same-currency available balance includes earlier unreconciled transfers; later steps consider funds remaining after reference matching. JPY skips reference matching, then matches an exact-balance group, fully funds invoices by oldest **finalization** time, and applies the remainder to PIs by oldest **confirmation** time. Automatic invoice eligibility is `open` and current or overdue within the last **365 days**. The May 5, 2026 source said **30 days**, matched the amount sent, and used oldest finalization in the US/UK/EU/MX invoice fallback; treat those as dated descriptions.

An incoming payment can partially fund an incomplete PaymentIntent. For non-Connect invoices, automatic partial payment requires automatic partial reconciliation and the invoice number in the transfer memo. Connect invoices require cash balance sufficient for the full remaining amount. At invoice finalization, Stripe applies an existing balance only if it covers the invoice after the configured underpayment threshold. Otherwise the funds stay in cash balance. See [[source-stripe-customer-balance-reconciliation#December 29, 2026 · Reconciliation|December 29 guide]].

**Manual reconciliation.** Manual mode disables automatic application. You can fund an incomplete or partially funded PaymentIntent or an open invoice, including an overdue invoice, in the Dashboard. The Cash Balance option requires an invoice accepting bank transfers and a customer cash balance in its currency. Only non-Connect invoices allow partial funding. The November reconciliation guide shows `currency` in the cURL example for applying a balance to a PaymentIntent. See [[source-stripe-customer-balance-reconciliation#December 29, 2026 · Reconciliation|December 29 guide]].

The November 2026 [[source-stripe-customer-balance-reconciliation#Apply cash balance to a PaymentIntent|endpoint reference]] lists `currency` and `amount` as optional. For an Invoice-created PaymentIntent, it says the full PaymentIntent amount is applied regardless of the supplied `amount`. The Dashboard permits partial funding only for non-Connect invoices that accept bank transfers and have a customer cash balance in the invoice currency. Connect invoices require full remaining coverage. See [[source-stripe-customer-balance-reconciliation#December 29, 2026 · Reconciliation|December 29 guide]].

**Webhook examples**: The November 7, 2026 source uses `customer_cash_balance_transaction.created`, a single transaction object; filter for `type: funded` before considering eligible same-currency PIs and recheck balance after each application. The May 5, 2026 source used `cash_balance.funds_available` with an aggregate CashBalance snapshot, including earlier funds. The newer example does not establish deprecation of the older event. Neither event alone proves an invoice or PI is paid.

**Unreconciled funds.** You remain responsible for reconciling customer cash balances promptly and accurately. The [[source-stripe-bank-transfers|bank transfer overview]] describes a return attempt after more than 75 days. The [[source-stripe-customer-balance-reconciliation#December 29, 2026 · Reconciliation|December 29 guide]] describes an automatic return attempt at 75 days for the aged portion only. Newer funds age separately. A return can fail. Stripe may contact the customer if it lacks their bank details. At 90 days Stripe transfers any remaining aged portion to your Stripe account balance without another return attempt. Coordinate directly with the customer to ensure they receive those funds.

The November 2026 [[source-stripe-customer-balance-reconciliation#Cash Balance API funds-available trigger|Cash Balances API overview]] documents `cash_balance.funds_available` when a positive balance remains after automatic reconciliation of new funds, or whenever new funds enter a manually reconciled cash balance.

## Invoice Balance (Credit Balance)

- [[source-stripe-invoicing-customer-balance#December 29, 2026 · Customer credit balance|Customer credit balance]] — December 29, 2026 Stripe Invoicing guide to customer invoice credit adjustments, Dashboard currency selection and internal note visibility.

The 2026-11-07 Customer Balance Transactions API family describes a debit or credit that applies automatically when the customer's next invoice finalizes. Adjust it through a Customer Balance Transaction or a direct Customer balance update. See [[source-stripe-customer-balance#Invoice balance transaction endpoint map]]. The invoice ledger is separate from the bank-transfer cash balance.

The 2026-11-07 Create API applies a Customer Balance Transaction to the currency-specific `invoice_credit_balance`. See [[source-stripe-customer-balance#Create an invoice balance adjustment]] for required amount and currency and the effect on an unset Customer currency.

For the November 2026 `customer_balance_transaction` object, negative `amount` is a credit and positive is a debit. Negative `ending_balance` lowers the next invoice amount due and positive raises it. See [[source-stripe-customer-balance#Invoice Balance Transaction API object]].

- [[source-stripe-customer-balance#Update an invoice balance transaction]] — 2026-11-07 Update REST reference for description and metadata changes on an existing invoice credit balance transaction.

The 2026-11-07 Customer object documents opposite signs for its two invoice balance fields. Negative `balance` means credit in the default currency. Positive `invoice_credit_balance` means credit in the corresponding currency. See [[source-stripe-api-customers-object#Invoice balance representations]] for the field definitions and finalization rules.

The November Billing guide documents manually applying existing invoice credit to an eligible open invoice through the version-selected public preview `2026-11-18.preview`, with no account enrollment required for this feature. The ordinary next-invoice default, bank-transfer cash balance and Accounts v2 preview access have separate scopes. See [[source-stripe-customer-balance#November 2026 manual credit on an open invoice]].

- [[source-stripe-billing-scripts-customer-balance]] — Billing scripts customer balance.

- [[source-stripe-customer-balance#March 2025 Basil Checkout subscription balance transactions|March 2025 Basil Checkout subscription balance transactions]] — March Basil invoice-ledger transaction types for Checkout completion and expiry, with Session linkage.

- [[source-stripe-customer-balance#November 2025 Clover Customer Balance Transaction creation filters|November 2025 Clover Customer Balance Transaction creation filters]] — The dated List filter supports an exact creation timestamp or a pair of inclusive or exclusive bounds.
- [[source-stripe-customer-balance#December 2025 Clover Customer Balance Transaction invoice filter|December 2025 Clover Customer Balance Transaction invoice filter]] — The dated List operation can filter invoice-ledger transactions by the associated invoice ID.

## Cash Balance Transaction Types

| Type | Description |
| --- | --- |
| `funded` | Customer made a bank transfer; funds may auto-apply to open PaymentIntents |
| `applied_to_payment` | Funds applied to a PaymentIntent (auto or manual reconciliation) |
| `unapplied_from_payment` | Partially funded PaymentIntent was modified/canceled; funds returned to cash balance |
| `refunded_from_payment` | Successful PaymentIntent refunded back to cash balance |
| `return_initiated` | Unspent funds being returned to customer's bank account |
| `return_canceled` | Return attempt canceled (bank details not collected or refund canceled) |
| `transferred_to_balance` | Funds swept to merchant's Stripe balance due to failed refund or missing bank details |

The November 2026 [[source-stripe-customer-balance#Cash Balance Transaction API object|Cash Balance Transaction API object]] lists `adjusted_for_overdraft` and `funding_reversed` alongside the seven guide-covered types and says future types may be added. For a transaction's currency, `net_amount` is the signed change and `ending_balance` is the resulting available balance.

## Funding Instructions

`stripe.customers.createFundingInstructions(id, { funding_type: 'bank_transfer', bank_transfer: { type }, currency })` — retrieve virtual bank account details without a PaymentIntent.

Per-region `financial_addresses` examples: US → ABA (ACH/domestic wire) and SWIFT; UK → sort_code (May: Bacs/FPS; November 2026: Bacs/CHAPS/FPS); EU → IBAN/BIC (SEPA); JP → zengin; MX → SPEI/CLABE. The captured SEPA pricing description includes up to 1,000 VBANs without a stated per-account denominator; Spain's restriction applies to creating **new localized VBANs**, not all funding instructions. Networks describe the captured address schema, not every actual customer's returned address. See [[source-stripe-customer-balance-funding-instructions]].

Live mode: Stripe says each customer receives a unique **set of bank-transfer details**, not necessarily one VBAN; a response can contain distinct financial-address types. Sandbox/test details are invalid and might not always be unique. The May 2026 funding guide describes a Dashboard PDF ownership letter; the November page links to a separate letter page whose content was not in this capture. See [[source-stripe-customer-balance-funding-instructions]].

## See Also

- [[stripe-bank-transfers]] — primary funding mechanism for the cash balance
- [[source-stripe-customer-balance]] — overview: two balance types, transaction types, payment from balance API

## Sources

- [[source-stripe-customer-balance-funding-instructions#November 2026 · payments/customer-balance/funding-instructions/account-ownership-letter]] — November 7, 2026 Dashboard guide to obtaining a dated ownership letter for a customer’s virtual bank-transfer account details.

- [[source-stripe-customer-balance]] — 2026-05-05 and 2026-11-07 full customer-balance guides: cash versus invoice ledger, `cus_`/`acct_` retrieval, November Accounts v2 access scope and bank-transfer enablement before a cash-balance PaymentIntent, and seven transaction types; requested payment is not confirmed success.
- [[source-stripe-customer-balance-reconciliation]] — May 5 and November 7, 2026 webpage captures: automatic and manual reconciliation, transaction versus aggregate webhook examples, and aged-portion 75/90-day handling
- [[source-stripe-customer-balance-funding-instructions]] — May/November 2026 funding-instructions guide: Customer/API address shapes, UK CHAPS table addition, Accounts v2 customer-configured Account route, SEPA VBAN limit, and dated ownership-letter route
- [[source-stripe-bank-transfers-refunds]] — bank-transfer payment refunds, available cash-balance returns, cancellation boundaries, and captured 45-day wording conflict

## December 2026 documentation

- [[source-stripe-js#December 29, 2026 · Confirm a Customer Balance payment|Confirm a Customer Balance payment]] — December 29, 2026 Stripe.js browser reference for confirming a Customer Balance PaymentIntent, handling insufficient funds and displaying bank transfer instructions.

- [[source-stripe-changelog-endive-2026-11-18-manually-apply-customer-balance-to-open-invoices#December 29, 2026 · Adds support for manually applying a customer balance to an open invoice|Adds support for manually applying a customer balance to an open invoice]] — Stripe Endive `2026-11-18.preview` release note on creating a customer balance transaction to apply invoice credit to a specific open invoice.

- [[source-stripe-customer-balance#December 29, 2026 · The Cash balance object|The Cash balance object]] — December 29, 2026 Stripe Cash balance object API reference for per-currency funds, Customer deletion at zero and sandbox mode.
- [[source-stripe-customer-balance-reconciliation#December 29, 2026 · Reconcile a customer_balance PaymentIntent|Reconcile a customer_balance PaymentIntent]] — December 29, 2026 Stripe REST reference for manually applying customer cash balance to a PaymentIntent, including the remaining-amount limit and Invoice-created exception.
- [[source-stripe-customer-balance#December 29, 2026 · Customer invoice balance|Customer invoice balance]] — December 29, 2026 Stripe Billing guide to default invoice adjustments, credit-note destinations and manual application of existing credit to eligible open invoices with `2026-11-18.preview`.

- [[source-stripe-payments-customer-balance-move-balance#December 29, 2026 · Move funds between customer cash balances|Move funds between customer cash balances]] — December 29, 2026 Stripe Dashboard-only private preview guide for Admins or Operators with customer edit permission to move available misdirected bank transfer funds between same-account, same-currency customer cash balances.
- [[source-stripe-payments-customer-balance-verify-incoming-funds#December 29, 2026 · Verify incoming bank transfer funds|Verify incoming bank transfer funds]] — December 29, 2026 Stripe private preview guide to reviewing pending bank transfers in the Dashboard or API before approving funds for cash-balance reconciliation or declining them for automatic return.

- [[source-stripe-customer-balance#December 29, 2026 · Customer balance|Customer balance]] — December 2026 Stripe Customer balance guide on choosing cash or invoice credit and enabling bank transfers before creating a cash-balance PaymentIntent.
- [[source-stripe-customer-balance-reconciliation#December 29, 2026 · Reconciliation|Reconciliation]] — December 2026 Stripe reconciliation guide for checking Dashboard cash-balance eligibility and full remaining coverage before funding a Connect invoice.

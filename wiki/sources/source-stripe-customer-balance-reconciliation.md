---
title: "Stripe: Customer Balance Reconciliation"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/reconciliation"
raw_files:
  - "stripe-api-payment-intents-apply-customer-balance-2026-12-29.md"
  - "stripe-payments-customer-balance-reconciliation-2026-12-29.md"
  - "stripe-api-payment-intents-apply-customer-balance-2026-11-07.md"
  - "stripe-api-cash-balance-2026-11-07.md"
  - "stripe-payments-customer-balance-reconciliation-2026-11-07.md"
  - "stripe-customer-balance-reconciliation-2025.md"
tags: [stripe, customer-balance, bank-transfers, reconciliation, webhooks, invoicing]
---

## December 29, 2026 · Reconcile a customer_balance PaymentIntent

When manually applying a customer’s cash balance to a `customer_balance` PaymentIntent, cap the requested `amount` at the amount remaining. For an Invoice-created PaymentIntent, Stripe says it applies the full PaymentIntent amount regardless of the supplied `amount`.

Call `POST /v1/payment_intents/{id}/apply_customer_balance` with the required PaymentIntent ID. The optional `amount` is a positive integer in the smallest currency unit and defaults to the remaining requested amount. Optional `currency` must be a supported lowercase three-letter ISO code. The endpoint returns a PaymentIntent. Check its actual status before treating the payment as successful.

On November 7, 2026, the reference capped `amount` at the PaymentIntent amount. On December 29, 2026, it capped `amount` at the amount remaining, which can be lower after partial funding. Both retain the omission default and Invoice-created exception (both captures, lines 82–93). The cURL example adds a trailing colon to the secret-key argument and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive`. The non-live response changes from a card PaymentIntent with zero received and `requires_payment_method` to a `customer_balance` PaymentIntent with US bank-transfer funding, 1000 received against 1000 requested and `succeeded` (both captures, lines 18–21, 28–35, 45–65 and 74). These examples establish neither a version-specific enforcement date nor guaranteed success.

Evidence — [[raw/stripe-api-payment-intents-apply-customer-balance-2026-12-29|Reconcile a customer_balance PaymentIntent, December 29]] · Lines 5–7 for purpose, 9–21 for prerequisite creation and the cURL request, 24–78 for the example response, 80–93 for parameters and 95–97 for the return object.

## December 29, 2026 · Reconciliation

Stripe requires the customer’s cash balance to cover the full remaining amount of a Connect invoice before applying funds. For other invoices, the Dashboard supports partial or full funding when the invoice accepts bank transfers and the customer has a cash balance in the invoice currency.

- Stripe reconciles automatically by default. For non-Connect invoices, automatic partial payment requires you to enable automatic partial reconciliation and the customer to include the invoice number in the transfer memo. At finalization, Stripe leaves existing funds unapplied unless they cover the invoice after the configured underpayment threshold. The guide gives no threshold exception to the Connect full-coverage rule.
- In manual mode, Stripe leaves funds unapplied until you act. Select the open invoice in the Dashboard, choose **Charge customer**, then **Cash Balance**. If a transfer reached the wrong customer’s balance, you can request access to move it in the Dashboard. The request alone does not move funds.

On November 7, 2026, the guide described automatic and Dashboard partial invoice payments without distinguishing Connect invoices (lines 50–52, 102–104). On December 29, 2026, it explicitly required full remaining coverage for Connect invoices and documented when the Dashboard offers **Cash Balance** (lines 50–52, 102–106). Both captures retain the automatic partial-payment setting and memo conditions for eligible invoices. December also adds Global Payouts to the Accounts v2 general-availability wording, updates the Ruby retrieval example and adds a wrong-customer access request (November lines 71, 185–197, December lines 71, 187–201).

Evidence — [[raw/stripe-payments-customer-balance-reconciliation-2026-12-29|Reconciliation, December 29]] · December 29, 2026 lines 18–52 for automatic matching and partial payments, 67–81 for customer overrides, 85–119 for manual funding, 123–199 for the webhook example and transfer correction, 205–211 for aged funds and 220–222 for invoice credits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe documents how incoming bank transfer funds in a customer's cash balance are applied to incomplete PaymentIntents and open invoices. The November 7, 2026 capture describes automatic reconciliation, manual application through the Dashboard or API, a transaction-level webhook example, and the separate aging of unreconciled funds. This is documentation of reconciliation behavior, not evidence that a particular payment succeeded or that funds settled. See [[stripe]] and [[stripe-customer-balance]].

## Automatic reconciliation

The default is `automatic` for all customers; the merchant can change the Bank Transfers reconciliation setting and override an individual customer's mode in the Dashboard or Customers API. Set `reconciliation_mode: manual` to override, or `merchant_default` to return to the merchant setting. Automatic reconciliation considers the entire available cash balance in the payment currency, including earlier unreconciled transfers. It considers incomplete PaymentIntents and `open` invoices that are current or became overdue within the last **365 days**. These eligibility and application rules are from the November 7, 2026 capture; the May 5, 2026 capture said **30 days**.

- [[source-stripe-invoicing-bank-transfer#Automatic invoice matching]] — The dated invoice-only guide describes a direct transfer-memo reference match that bypasses the 365-day limit. That guide leaves reference support for JPY unresolved.

For bank transfers in the US, UK, EU, and MX, Stripe applies funds in this order:

1. Match the transfer reference to one invoice number. Reference matching can apply no more than the amount of the triggering transfer.
2. Otherwise match it to one incomplete PaymentIntent's `display_bank_transfer_instructions.reference`, with the same transfer-amount cap.
3. If there is no single reference match, find a group of one to five invoices and PaymentIntents for the **exact available cash balance**, preferring the smallest group, then the most invoices, then the oldest PaymentIntents.
4. Fully fund eligible invoices, beginning with the oldest **due** invoices.
5. Apply remaining funds to incomplete PaymentIntents, beginning with the oldest.

The later steps consider remaining available cash balance, including older funds. In JPY, Stripe does not use reference matching: it finds an exact-balance group with the same tie breaks, then fully funds invoices by oldest **finalization** time, then applies remaining funds to incomplete PaymentIntents by oldest **confirmation** time. The older capture described exact matching against the amount the customer sent, and described US/UK/EU/MX invoice fallback by oldest finalization time. Keep those as dated historical descriptions rather than current rules.

When funds arrive, automatic reconciliation can partially fund an incomplete PaymentIntent. It applies an incoming transfer as a **partial invoice payment** only when automatic partial reconciliation is enabled and the customer includes the invoice number in the transfer memo. At invoice finalization, existing cash balance is applied only if it can fully pay the invoice after the configured underpayment threshold; otherwise Stripe leaves it unapplied. These automatic invoice conditions do not prohibit manual partial invoice funding in the Dashboard.

- [[raw/stripe-invoicing-automated-collections-2026-11-07]] — Dated navigation to invoice collection and reconciliation guides.

- [[source-stripe-invoicing-automatic-collection#November 2026 one-off invoice recovery]] — Standalone invoice retry settings, communications and collection constraints.

- [[source-stripe-legacy-apis#November 2026 deprecated Sources invoice reconciliation]] — Historical ACH Credit Transfer Sources invoice reconciliation and current guide handoff.

- [[source-stripe-invoicing-no-code-guide#November 2026 no-code Stripe Invoicing]] — No-code invoice setup and separate collection, retries and reconciliation paths.

## Manual reconciliation and identities

In `manual` mode, Stripe does not automatically apply the cash balance. The Dashboard or API can apply funds to an incomplete or partially funded PaymentIntent or an open invoice, including an overdue open invoice. In the Dashboard, use **Fund from cash balance** on a payment, or **Charge customer** then **Cash Balance** on an invoice; the invoice flow can fund it partially or fully. The payment button does not appear without available cash balance. For a PaymentIntent, the API is `POST /v1/payment_intents/{id}/apply_customer_balance` with `currency` and optional `amount`; omitted `amount` defaults to its remaining requested amount. The page's API example addresses a PaymentIntent, while the described invoice partial-payment control is in the Dashboard.

The November reconciliation guide includes `currency` in its cURL example (guide lines 108–117). The exact endpoint marks `currency` optional. See [[#Apply cash balance to a PaymentIntent]] for that request contract and the separate Invoice-created PaymentIntent rule.

For a customer-configured Account under Accounts v2, manage cash balance settings through the Customers API with the **Account ID** as the path parameter, for example `v1/customers/acct_xxxxx`. The November capture says Accounts v2 is generally available for Connect users and in public preview for other Stripe users; preview participants need to specify a preview version. In the webhook example, expand the event's Customer to obtain its `customer_account` property when an Account ID is needed to retrieve cash balance. Do not substitute the Customer ID for that Account ID.

### Apply cash balance to a PaymentIntent

The November 7, 2026 [Reconcile a customer_balance PaymentIntent API reference](https://docs.stripe.com/api/payment_intents/apply_customer_balance) documents `POST /v1/payment_intents/{id}/apply_customer_balance` for manual reconciliation of a `customer_balance` PaymentIntent. The ID is required. The endpoint marks supported lowercase `currency` as optional. The optional positive `amount` uses the smallest currency unit, with the PaymentIntent amount as its maximum. Omission defaults to the remaining requested amount. For an Invoice-created PaymentIntent, the reference says it applies the full PaymentIntent amount regardless of the supplied `amount` (raw lines 5–7 and 80–97). This rule concerns that endpoint; see the separate Dashboard invoice controls above for partial invoice funding.

The `2026-10-28.endive` cURL fixture supplies the ID without a body. Its separate response shows a non-live, card-only PaymentIntent with zero received, so it does not demonstrate successful cash-balance application (raw lines 9–78).

## Manual webhook example

The November page's **Ruby example** receives `customer_cash_balance_transaction.created`. Its event contains one `CustomerCashBalanceTransaction`, with that transaction's `customer` and `currency`; the handler verifies the signature and processes only `type: funded`. It lists that customer's PaymentIntents, filters to the same currency, `customer_balance` payment method, and `requires_payment_method` or `requires_action` status, applies balance to the oldest first, and retrieves cash balance again after each application. The oldest-first choice is an example policy, not a mandatory manual priority rule. A funded-transaction event records incoming funds; it is not a paid-PaymentIntent or invoice outcome.

The May 5, 2026 page instead showed a **Node.js example** using `cash_balance.funds_available`, whose event object represented the entire current CashBalance, including older funds. The November page's use of a different event and language does not establish that the older event was removed or deprecated. Implementations must preserve the distinction between transaction-level detail and an aggregate balance snapshot.

### Cash Balance API funds-available trigger

The [November 7, 2026 Cash Balances API overview](https://docs.stripe.com/api/cash_balance) documents `cash_balance.funds_available` for both reconciliation modes. In automatic mode, it occurs when a positive cash balance remains after Stripe automatically reconciles new funds. In manual mode, it fires whenever new funds enter the cash balance (raw lines 17–22). See the webhook examples above for the separate transaction-event and aggregate balance payloads.

## Unreconciled funds and credit balance

The merchant remains responsible for timely reconciliation. At **75 days** Stripe attempts to return the **aged portion** of unreconciled funds to the customer's bank account; a bank return can fail. Newer funds retain their own 75-day timeline. If Stripe lacks bank details it may contact the customer. At **90 days**, any still-unreconciled aged portion is transferred to the merchant's Stripe balance; this is not a second return attempt or proof that the customer received money. The May 5, 2026 capture described these dates for a customer balance more generally; the November capture makes the per-portion aging explicit.

Customer **credit balance** is distinct from cash balance. It is an invoices-only merchant/customer liability applied when an invoice is finalized to reduce the amount due.

## Related raw API references

The family overview routes to the customer cash-balance subresource (raw lines 7–15).

- [[raw/stripe-api-cash-balance-retrieve-2026-11-07|GET /v1/customers/:id/cash_balance]]
- [[raw/stripe-api-cash-balance-update-2026-11-07|POST /v1/customers/:id/cash_balance]]

## Raw Sources

- [[raw/stripe-api-payment-intents-apply-customer-balance-2026-12-29|December 29, 2026 · Reconcile a customer_balance PaymentIntent]]

- [[raw/stripe-payments-customer-balance-reconciliation-2026-12-29|December 29, 2026 · Reconciliation]]

- [[raw/stripe-api-payment-intents-apply-customer-balance-2026-11-07|Apply customer balance API, 2026-11-07]]
- [[raw/stripe-api-cash-balance-2026-11-07|Cash Balances API overview, 2026-11-07]]
- [[raw/stripe-payments-customer-balance-reconciliation-2026-11-07|Stripe customer balance reconciliation — November 7, 2026 full capture]]
- [[raw/stripe-customer-balance-reconciliation-2025|Stripe customer balance reconciliation — May 5, 2026 capture]]

---
title: "Stripe: Customer Balance"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance"
raw_files:
  - "stripe-billing-customer-balance-2026-12-29.md"
  - "stripe-api-cash-balance-object-2026-12-29.md"
  - "stripe-payments-customer-balance-2026-12-29.md"
  - "stripe-changelog-clover-2025-11-17-customer-balance-transactions-list-created-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-customer-balance-transations-list-invoice-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-new-customer-transaction-types-2026-11-07.md"
  - "stripe-billing-customer-balance-2026-11-07.md"
  - "stripe-api-customer-balance-transactions-2026-11-07.md"
  - "stripe-api-customer-balance-transactions-create-2026-11-07.md"
  - "stripe-api-customer-balance-transactions-object-2026-11-07.md"
  - "stripe-api-customer-balance-transactions-update-2026-11-07.md"
  - "stripe-api-cash-balance-object-2026-11-07.md"
  - "stripe-api-cash-balance-transactions-object-2026-11-07.md"
  - "stripe-payments-customer-balance-2026-11-07.md"
  - "stripe-customer-balance-2025.md"
tags: [stripe, customer-balance, bank-transfers, payments, reconciliation, invoicing]
---

## December 29, 2026 · Customer invoice balance

To correct a paid invoice, use a credit note to create or link a refund that returns money to the customer, or set `credit_amount` on the credit note to issue future invoice credit. Refund an amount already credited to the invoice balance only if you intend to give the customer an additional benefit (lines 40–41, 258–282).

- Invoice adjustments apply by default to the next finalized invoice in the matching currency, after billing credits and taxes. Merchants can also apply existing credit to an eligible open invoice through the `2026-11-18.preview` API. Automatic credits reduce the amount due up to the invoice total. Debits apply in full. Customers with cash balances must keep invoice balances at zero or below. Checkout invoices created with `invoice_creation` enabled are excluded (lines 47–48, 63–78, 140–153).
- Billing credit grants cover eligible metered subscription usage reported through Meters. They apply after discounts and before taxes. A credit note or refund does not replenish a grant. Restoring the grant-funded share after a credit note requires a separate replacement grant. Voiding an eligible open invoice reinstates applied grant credits, which expire immediately if the grant has expired. A paid invoice cannot be voided. Verify refund success and grant availability separately (lines 37–51, 247–294).
- Manual application requires `2026-11-18.preview` on both the server-side application and invoice retrieval requests, with a supporting public-preview SDK if applicable. No enrollment is required for this feature. Use an open invoice for the same customer, account, mode and currency with no pending payment. Scope Connect requests to the connected account. A positive integer in minor units must fit both available credit and the unpaid remainder. Verify the negative applied amounts and invoice status after the request (lines 140–203).
- Retry a timeout with the same request and idempotency key. An opposite adjustment reverses a ledger adjustment without unapplying invoice credit. There is no standalone unapply API. Voiding an eligible open invoice restores applied invoice credit (lines 205–225).

On November 7, 2026, the guide described invoice adjustments, manual application and cash balances without a separate comparison of grants, credit notes and refunds (lines 9–27, 108–193, 215–228). On December 29, 2026, it added selection and timing tables, independent correction examples and destination checks. It explicitly warns that refunding the same amount already credited to the invoice balance gives the customer an additional benefit (lines 21–51, 247–294). December also adds Global Payouts alongside Connect to the Accounts v2 general-availability wording and changes the customer-configured Account cash example from `balance_transactions` to `cash_balance_transactions` (November lines 15, 221 and December lines 15, 302). The invoice adjustment and history routes retain `balance_transactions` (November lines 99–106, 206–213 and December lines 131–138, 238–245). Both captures retain automatic next-invoice application as the default and the separate manual application preview. The revised idempotency placeholder and link formatting leave the request and verification rules unchanged (November lines 31–46, 108–184 and December lines 63–78, 140–216). These edits do not establish a service rollout date.

Evidence — [[raw/stripe-billing-customer-balance-2026-12-29|Customer invoice balance, December 29]] · Lines 21–51 cover credit destinations and timing, 61–138 cover invoice constraints and adjustments, 140–225 cover the manual application preview, 227–245 cover transaction history, 247–282 cover independent correction examples and the duplicate-benefit warning, 284–294 cover destination verification, and 296–309 cover cash balances.

## December 29, 2026 · The Cash balance object

You can delete a Customer once all of its cash balances are zero. A positive balance in any currency blocks deletion under Stripe’s December 29, 2026 Cash balance object reference.

Check every currency in the nullable `available` map. Amounts use the smallest currency unit. `customer` identifies the Customer and nullable `customer_account` identifies an Account representing a customer. The deletion condition applies to the Customer. `livemode` is `true` only in live mode and `false` in a sandbox.

On November 7, 2026, the object reference prohibited deleting a Customer with any cash balances, even at zero (line 30). On December 29, 2026, it explicitly permits deletion once all balances are zero and prohibits it while any currency has a positive balance (line 30). This resolves the earlier ambiguity about zero in the object reference. November described `livemode` as false in test mode, while December explicitly includes sandboxes and all other non-live modes (both line 39). Neither edit establishes a service rollout date.

Evidence — [[raw/stripe-api-cash-balance-object-2026-12-29|The Cash balance object, December 29]] · Attributes, lines 24–42, especially `available` at lines 29–30 and `livemode` at lines 38–39. The JSON example is at lines 9–22.

## December 29, 2026 · Customer balance

Stripe lets you use available bank-transfer cash for the same customer’s payments or return it to their bank account. Invoice balances offset future invoices, while separate Billing credit grants cover eligible usage-based charges.

- Cash balances hold overpayments and unreconciled transfers by accepted currency. You cannot top them up directly or use them as a wallet. Returns are limited to available funds. Adjust invoice balances through a Customer Balance Transaction (lines 9–21).
- Expand `cash_balance` when retrieving the Customer. For a customer-configured Accounts v2 Account, use its `acct_` ID on the Customers endpoint. The December guide describes general availability for Connect and Global Payouts and public preview for other users. Preview participants must specify a preview API version (lines 25–36).

On 2026-11-07, the introduction described cash and credit, and the Accounts v2 note named Connect for general availability (lines 9, 29). On 2026-12-29, the guide distinguishes invoice credit from Billing credit grants and adds Global Payouts alongside Connect (lines 9, 29). Both retain the preview-version requirement for preview participants, the cash and invoice use limits and the bank-transfer enablement step. Revised curl syntax and sample IDs leave the illustrated operations unchanged (November lines 13–44, 125–167 and December lines 13–43, 124–162).

Evidence — [[raw/stripe-payments-customer-balance-2026-12-29|Customer balance, December 29]] · Lines 9–21 cover balance uses, 25–36 cover Accounts v2 retrieval, 124–162 cover payment and insufficient funds, and 164–182 cover transaction history across currencies.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe distinguishes a customer's cash balance, a per-currency reconciliation layer for bank transfers, from an invoice balance, a liability offset for future invoices. The 2026-11-07 page adds an Accounts v2 access/version qualifier and an explicit Dashboard bank-transfer enablement step before a cash-balance PaymentIntent. Both captures describe seven cash-balance transaction types (new raw lines 9-31, 125-187; old raw lines 8-26, 115-185).

## Balance types and permitted uses

- **Cash balance** receives overpayments and bank transfers that have not been automatically reconciled to outstanding payments. A customer may have a separate balance in each accepted bank-transfer currency. Available funds can pay later obligations of the *same customer* or be returned to that customer's bank account up to the available amount (new raw lines 9-17).
- Cash cannot be added directly or topped up as a wallet; the page calls it a reconciliation layer, not digital wallet or e-money. It is not for other purposes (new raw lines 15-17).
- **Invoice balance** records merchant-customer liability. It cannot fund a direct payment; it offsets future invoices and can be adjusted through a Customer Balance Transaction (new raw lines 19-21). Do not treat these two ledgers as interchangeable.

- [[raw/stripe-changelog-2019-10-17-renames-account-balance-customer-object-2026-11-07]] — 2019-10-17 archived Stripe API reference. Customer balance field rename.

- [[source-stripe-invoicing-multi-currency-customers#November 2026 multi-currency invoicing]] — Currency-scoped invoice credits, pending items and subscription limits.

### Invoice balance transaction endpoint map

The separate [2026-11-07 Customer Balance Transactions API family](https://docs.stripe.com/api/customer_balance_transactions) describes a debit or credit automatically applied when the customer's next invoice finalizes. It documents two ways to change the balance: update the Customer's `balance` directly, or create a Customer Balance Transaction whose signed `amount` increments or decrements it (API family lines 25–27).

| Operation | Route |
| --- | --- |
| [Create](https://docs.stripe.com/api/customer_balance_transactions/create.md) | `POST /v1/customers/:customer_id/balance_transactions` |
| [Update](https://docs.stripe.com/api/customer_balance_transactions/update.md) | `POST /v1/customers/:customer_id/balance_transactions/:transaction_id` |
| [Retrieve](https://docs.stripe.com/api/customer_balance_transactions/retrieve.md) | `GET /v1/customers/:customer_id/balance_transactions/:transaction_id` |
| [List](https://docs.stripe.com/api/customer_balance_transactions/list.md) | `GET /v1/customers/:customer_id/balance_transactions` |

The family lists the routes at lines 7–23. Use the endpoint references for field contracts, supported changes, and response behavior.

### November 2025 Clover Customer Balance Transaction creation filters

The November 17, 2025 Clover note adds the `created` filter to Customer Balance Transactions List. A scalar such as `?created=1609459200` matches that exact creation timestamp. For a range, use `gt` or `lt` to exclude a bound and `gte` or `lte` to include it. The January 2021 example combines `created[gte]=1609459200` and `created[lt]=1612137600`, including the lower boundary and excluding the upper boundary. The example text calls the `gte` result “after” January 1, while the operator definition includes equality. (November changelog lines 9–21.)

The REST table puts the filter on `Customer#balance_transactions`, the invoice-balance List operation mapped above. The Impact examples say “invoice payments,” and the separate Invoice Payments changelog link is navigation. The SDK tables describe List parameter bindings for seven languages. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. The note gives no timezone, fractional timestamp, pagination or malformed-range contract. (Lines 25–82 and 163–166.) See [[stripe-customer-balance#Invoice Balance (Credit Balance)|invoice balance]] for ledger context.

### December 2025 Clover Customer Balance Transaction invoice filter

The December 15, 2025 Clover changelog adds the optional string `invoice` filter to Customer Balance Transactions List. Pass the invoice ID to retrieve balance transactions associated with that invoice. Stripe describes reconciliation of possible adjustments below the minimum charge threshold as a use case. The filter avoids listing the customer’s entire balance ledger and narrowing it locally for that lookup. The changelog gives no adjustment threshold, invalid or wrong-customer ID behavior, pagination interaction, or combined-filter rule. (December changelog lines 9–17.)

The REST table lists the `invoice` input on `Customer#balance_transactions`, the invoice-ledger List operation mapped above. Seven SDK tables also list it on List bindings. The opening field hyperlink uses bare `2025-12-15`, while the endpoint links and direct REST upgrade use `2025-12-15.clover`. See [[#November 2025 Clover Customer Balance Transaction creation filters|the separate November date filters]] and [[stripe-customer-balance#Invoice Balance (Credit Balance)|invoice balance context]]. (Lines 9, 21–78.)

### Create an invoice balance adjustment

The separate [2026-11-07 Create API reference](https://docs.stripe.com/api/customer_balance_transactions/create) documents `POST /v1/customers/:customer_id/balance_transactions`. Pass the required Customer ID, integer `amount` in the smallest currency unit, and a supported lowercase three-letter `currency`. The currency selects the customer's `invoice_credit_balance` to adjust. If the Customer has no `currency` set, Stripe updates it to this value (Create API lines 16–24, 46–55).

Create describes the transaction as immutable. The separate [Update API reference](https://docs.stripe.com/api/customer_balance_transactions/update) explicitly permits editing description and metadata on the existing transaction (Update API line 7). The Create fixture first creates a Customer. Its `2026-10-28.endive` request sets `amount=-500` USD and illustrates `type: adjustment`, `ending_balance: -500`, and `livemode: false` in the response. Use the raw parameter section for optional description and metadata fields (Create API lines 5–7, 9–44, 57–67).

### Update an invoice balance transaction

The separate [2026-11-07 Update API reference](https://docs.stripe.com/api/customer_balance_transactions/update) documents `POST /v1/customers/:customer_id/balance_transactions/:id` with both the Customer ID and the existing transaction ID required. It describes most transaction fields as immutable and permits editing `description` and `metadata`. The parameters do not expose a new adjustment amount or currency on this operation (Update API lines 5–7, 18–25, 49–65).

The fixture first creates a Customer and a balance transaction. The `2026-10-28.endive` request updates `metadata[order_id]` and returns the same test-mode transaction with the sample amount and ending balance retained. On success the endpoint returns the transaction object. See Update API lines 9–47 for the example and 55–65 for description limits and metadata clearing syntax.

## View a cash balance and preserve customer identity

Retrieve a Customer with `cash_balance` expanded, or use the Customer page's Payment methods section in Dashboard. The expanded object shows `available` by currency and `settings.reconciliation_mode` in the sample (new raw lines 23-56, 123).

For a customer-configured **Account** in Accounts v2, the page says to use the Customers API endpoint with the `acct_` Account ID as the path parameter, for example `/v1/customers/acct_xxxxx`. This differs from a Customers v1 `cus_` ID (new raw lines 25-38, 42-56). The November page says Accounts v2 was generally available for Connect users and in public preview for other Stripe users; participants in that preview must specify a preview API version. This is documented capture scope, not proof that a particular account has access (new raw lines 27-31).

The May capture illustrated `stripe.customers.retrieve(id, { expand: ["cash_balance"] })` in Node.js; the November page uses curl. The example-language change does not remove the retrieval behavior (old raw lines 22-37; new raw lines 23-38).

### Cash Balance object and Customer deletion

The [November 7, 2026 Cash Balance object reference](https://docs.stripe.com/api/cash_balance/object) describes `cash_balance` with a nullable `available` map whose amounts are expressed in the smallest currency unit, a `customer` ID, a nullable `customer_account` ID for an Account representing a customer, and a `settings` object. Stripe says a Customer with any cash balances cannot be deleted, even if the balance is zero (raw lines 24–42). This restriction is documented for deleting a Customer.

The example shows a test-mode balance in EUR with automatic reconciliation and `using_merchant_default: true` (raw lines 9–22).

- [[source-stripe-api-customers-delete]] — Customers v1 Delete API, separate from Account closure.

The November Billing guide’s cash-balance note gives `v1/customers/acct_xxxxx/balance_transactions` as an Account-ID example (raw line 221). The same guide uses that path for invoice-balance adjustments and transaction listing (raw lines 95–106 and 195–213). Use the separate payments guide’s Customers API `cash_balance` expansion above for the documented cash-balance retrieval path. The Billing example does not establish a cash retrieval contract.

> [!warning] Contradiction
> The [November Billing Customer invoice balance guide](../../raw/stripe-billing-customer-balance-2026-11-07.md#L215-L228) says a Customer with a cash balance can be deleted only when the cash balance is zero (raw line 227). The [November Cash Balance object reference](../../raw/stripe-api-cash-balance-object-2026-11-07.md#L24-L33) says any cash balance prohibits deletion, including zero (raw line 30). The [Customers Delete API reference](../../raw/stripe-api-customers-delete-2026-11-07.md#L34-L43) provides no cash-balance condition that resolves the disagreement. Eligibility at zero remains unresolved in these captures.

- [[raw/stripe-invoicing-customer-balance-2026-11-07]] — Dated Invoicing counterpart to the Billing customer balance guide.

## Pay from available cash balance

**Enable bank transfers in Dashboard before creating the intent**, as the November guide explicitly instructs (new raw lines 125-129). Its curl examples create and confirm a PaymentIntent with `payment_method_data[type]=customer_balance`, an amount and currency, and either `customer_account` for Accounts v2 or `customer` for Customers v1; they also include an illustrative `return_url` (new raw lines 131-159). The May Node.js examples additionally specified `payment_method_types: ["customer_balance"]` and `payment_method_data.type`; omission of `payment_method_types` from the new curl examples is not evidence that the field was removed from the API (old raw lines 119-157).

The page says a cash-balance payment succeeds if sufficient funds exist and fails otherwise. For insufficient funds, use the separate bank-transfer-funding route to collect more (new raw lines 161-167). Creating an Intent with `confirm=true`, or including `return_url`, does not by itself prove that a particular payment succeeded, redirected, or had adequate funds; check the actual PaymentIntent state.

## Cash-balance transaction types

The current page lists changes per customer across all cash-balance currencies (new raw lines 169-177). The seven types retain their prior meanings:

| Type | Recorded change |
| --- | --- |
| `funded` | Incoming bank transfer; later automatic application depends on reconciliation (new raw line 181) |
| `applied_to_payment` | Cash applied to a PaymentIntent through automatic or manual reconciliation (new raw line 182) |
| `unapplied_from_payment` | Funds on a partially funded Intent returned to cash balance when that Intent was modified or canceled (new raw line 183) |
| `refunded_from_payment` | Successful Intent refunded to customer cash balance for later use (new raw line 184) |
| `return_initiated` | Return of unspent funds to the customer's bank was initiated; completion is not implied (new raw line 185) |
| `return_canceled` | Bank return attempt was canceled or bank details could not be collected (new raw line 186) |
| `transferred_to_balance` | Funds moved from customer cash balance to Stripe balance after failed refunds or insufficient refund details (new raw line 187) |

### Cash Balance Transaction API object

The separate [November 7, 2026 API object reference](https://docs.stripe.com/api/cash_balance_transactions/object) describes one `customer_cash_balance_transaction`. For its currency, `net_amount` is the signed change to available cash (positive adds funds, negative removes them), while `ending_balance` is the total available after the transaction. Both use the smallest currency unit. The object distinguishes expandable `customer` and nullable `customer_account` (raw lines 51–70).

The object enum lists nine entries, including `adjusted_for_overdraft` and `funding_reversed` in addition to the seven guide-covered types above. Stripe says future types may be added. The object reference describes overdraft cause information but only names `funding_reversed` (raw lines 42–46 and 78–109). See raw lines 42–46, 63–76 and 108–109 for the type-specific detail entry points. The JSON example is a test-mode EUR funding transaction (raw lines 9–32).

## Invoice Balance Transaction API object

The separate [2026-11-07 Customer Balance Transaction object reference](https://docs.stripe.com/api/customer_balance_transactions/object) describes `customer_balance_transaction` for the invoice ledger. A negative `amount` credits the customer and a positive `amount` debits the customer. `ending_balance` is the resulting balance: negative decreases what is due on the next invoice and positive increases it. These are the invoice transaction object's sign conventions. See the separate Cash Balance Transaction API object above for available cash (Invoice Transaction Object API lines 27–36, 59–60).

- The reference identifies the expandable `customer` and nullable `customer_account` separately. Nullable, expandable references identify a linked Checkout Session, Credit Note, or Invoice when present (API lines 38–54, 62–63).
- `applied_to_invoice` and `unapplied_from_invoice` trace application and reversal. The two `checkout_session_subscription_payment` types trace a Checkout-linked application and its paired reversal. The `invoice_too_large` and `invoice_too_small` debit descriptions require the customer to have no cash balance (API lines 71–108).
- The introductory transaction type list omits `migration`, which appears in the possible values as funds migrated from a legacy customer credit balance. See API lines 71–108 for the complete stated values. The example is a test-mode USD adjustment (API lines 9–25).

- [[source-stripe-subscriptions-invoices#December 2019 applied customer balance on invoice void]] — December 2019 archived restoration of previously applied customer balance, including the documented debit and credit cases.

### March 2025 Basil Checkout subscription balance transactions

The March 31 release pins `Stripe-Version: 2025-03-31.basil` and adds `checkout_session` and two type values to the invoice-ledger `CustomerBalanceTransaction` object (changelog raw lines 9–28, 88–95).

- When a transaction is made to the customer balance on Checkout completion, the note marks it `checkout_session_subscription_payment` and populates `checkout_session` with the corresponding Session ID.
- If the Session expires, the note says it reverses that transaction. The reversal has type `checkout_session_subscription_payment_canceled` and carries the corresponding Session ID.

The two entries describe application and reversal on the invoice balance ledger. The change note does not specify that every Session creates a balance entry or establish cash refunds, webhook order or settlement (changelog raw lines 13–16). The SDK tables separately describe binding scope (changelog raw lines 30–84). See [[source-stripe-api-checkout-sessions-object#Session status and payment status|Checkout Session status]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## November 2026 manual credit on an open invoice

The [Billing Customer invoice balance guide](../../raw/stripe-billing-customer-balance-2026-11-07.md#L29-L46) says the invoice ledger ordinarily applies to the next finalized invoice. The separately scoped public preview lets merchants manually apply existing invoice credit to a specific open invoice using `2026-11-18.preview`. Set that version on the apply and retrieve requests and use a supporting public-preview SDK if using an SDK. The captured guide says no enrollment is required and preserves the generally available API and Dashboard restrictions (raw lines 29–46 and 108–124).

Use a same-customer, same-account, same-mode open invoice in the currency of the available invoice credit, with no pending payment. Connect requires an account-scoped request. The amount is a positive minor-unit integer no greater than the available credit or the invoice's unpaid remainder. From the server, create a balance transaction with `type=applied_to_invoice`, `applied_to_invoice[invoice]`, `amount` and `currency`. Omitting `type` creates an ordinary adjustment (raw lines 116–143).

Retrieve the Invoice and inspect `customer_balance.automatically_applied_balance`, `manually_applied_balance` and `applied_balance`. These credit amounts are negative, while the application request amount is positive. A partial application normally leaves the invoice open. Full application of the unpaid remainder transitions it to paid, and Stripe might also settle a remainder below the minimum chargeable amount (raw lines 145–171).

Use one unique idempotency key per intended application. Retry a timed-out request with the same data and key. Re-fetch the credit balance and invoice before constructing a changed request after an error. There is no standalone unapply API, and an opposite ledger adjustment does not undo an invoice application. Voiding an eligible open invoice restores its applied credit. The guide says tax calculations remain unchanged, existing events apply, and the credit breakdown is available through the Invoice API outside Sigma queries and exports (raw lines 173–193).

- [[raw/stripe-invoicing-customer-balance-2026-11-07]] — Dated Invoicing counterpart to the Billing customer balance guide.

## Related Pages

- [[stripe-customer-balance]] — customer-balance concept and identity/prerequisite qualifications
- [[source-stripe-customer-balance-funding-instructions]] — bank-transfer funding instructions
- [[source-stripe-customer-balance-reconciliation]] — allocation and reconciliation behavior
- [[source-stripe-bank-transfers-refunds]] — returns and refund status
- [[stripe]] — Stripe company page

- [[source-stripe-billing-customer]] — Billing customer.

## Raw Sources

- [[raw/stripe-billing-customer-balance-2026-12-29|December 29, 2026 · Customer invoice balance]]

- [[raw/stripe-api-cash-balance-object-2026-12-29|December 29, 2026 · The Cash balance object]]

- [[raw/stripe-payments-customer-balance-2026-12-29|December 29, 2026 · Customer balance]]

- [[raw/stripe-changelog-clover-2025-11-17-customer-balance-transactions-list-created-2026-11-07|November 17, 2025 Clover Customer Balance Transaction creation filters changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-customer-balance-transations-list-invoice-2026-11-07|December 15, 2025 Clover Customer Balance Transaction invoice filter changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-new-customer-transaction-types-2026-11-07|March 31, 2025 Basil Checkout customer balance transaction types changelog]]
- [[raw/stripe-billing-customer-balance-2026-11-07|Billing Customer invoice balance guide, captured 2026-11-07]]
- [[raw/stripe-api-customer-balance-transactions-2026-11-07|2026-11-07 Customer Balance Transactions API family]]
- [[raw/stripe-api-customer-balance-transactions-create-2026-11-07|2026-11-07 Create a customer balance transaction API reference]]
- [[raw/stripe-api-customer-balance-transactions-object-2026-11-07|2026-11-07 Customer Balance Transaction object API reference]]
- [[raw/stripe-api-customer-balance-transactions-update-2026-11-07|2026-11-07 Update a customer credit balance transaction API reference]]
- [[raw/stripe-api-cash-balance-object-2026-11-07|Cash Balance object reference, 2026-11-07]]
- [[raw/stripe-api-cash-balance-transactions-object-2026-11-07|Cash Balance Transaction API object, 2026-11-07]]
- [[raw/stripe-payments-customer-balance-2026-11-07|Customer balance guide, captured 2026-11-07]] — current pinned full page, including access and bank-transfer enablement qualifiers
- [[raw/stripe-customer-balance-2025|Customer balance guide, captured 2026-05-05]] — earlier full guide and Node.js examples

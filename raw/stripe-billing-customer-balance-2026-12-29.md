<!-- Source URL: https://docs.stripe.com/billing/customer/balance -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Customer invoice balance

Learn how to use the customer invoice balance.

Every customer in Stripe Billing has an invoice balance that you can issue credit and debit adjustments against. Adjustments in the invoice balance could be a credit (meaning you owe them money) or a debit (meaning they owe you money). These adjustments sum up to a balance on the customer that you can apply to future *invoices* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice).

Because the invoice balance is computed from a ledger — an immutable list of debit and credit transactions — it provides an audit trail of transactions for the customer. These [Customer Balance Transactions](https://docs.stripe.com/api/customer_balance_transactions/object.md) can refer to the object related to the adjustment (such as a [Credit Note](https://docs.stripe.com/invoicing/dashboard/credit-notes.md) or [Customer](https://docs.stripe.com/invoicing/customer.md)), or even [metadata](https://docs.stripe.com/api/metadata.md) for your own reference.

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect and Global Payouts, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

## Invoice balance, billing credits, and cash balance 

Customer invoice balance and customer credit balance are names for the same invoice-adjustment ledger. They aren’t billing credits or a cash balance. Stripe tracks these mechanisms separately:

- **Invoice balance**: Credit and debit adjustments to future invoices, recorded as [customer balance transactions](https://docs.stripe.com/api/customer_balance_transactions/object.md).
- **Billing credits**: Prepaid or promotional usage credit allocated through [credit grants](https://docs.stripe.com/api/billing/credit-grant.md), recorded as [credit balance transactions](https://docs.stripe.com/api/billing/credit-balance-transaction.md). The [credit balance summary](https://docs.stripe.com/api/billing/credit-balance-summary.md) reports a ledger balance after recorded transactions and an available balance. Expiration and unrecorded transactions can cause these balances to differ. Available credits must still meet invoice eligibility rules.
- **Cash balance**: Bank transfer funds tracked by [cash balance transactions](https://docs.stripe.com/api/cash_balance_transactions/object.md). The `customer_balance` payment method uses this balance, not invoice adjustments or billing credit grants.

The customer’s `invoice_credit_balance` refers to invoice adjustments, not the billing credit balance summary. When creating a credit note, `credit_amount` credits the invoice balance, not a credit grant. Your business’s Stripe balance, which funds refunds, is also separate from these customer balances.

## Choose how to credit a customer 

Choose how to credit based on whether you want to adjust an invoice, provide future usage credit, or return money. Correcting an invoice and returning money or billing credits can require separate actions.

| Customer outcome | Mechanism | Eligibility and purpose |
| --- | --- | --- |
| Reduce a future invoice. | [Invoice balance adjustment](https://docs.stripe.com/billing/customer/balance.md#modifying) | Offsets invoices in the matching currency. It doesn’t send money to the customer or create a credit grant restricted to metered usage. |
| Provide prepaid or promotional credit for future usage. | [Billing credit grant](https://docs.stripe.com/billing/subscriptions/usage-based/billing-credits.md) | Applies to eligible subscription line items with metered prices that report usage through Meters. You can restrict the applicable prices. It isn’t a cash balance, gift card, or digital wallet. |
| Use or return unspent bank transfer funds. | [Customer cash balance](https://docs.stripe.com/payments/customer-balance.md#cash) | Holds funds received by bank transfer for payment reconciliation. An invoice balance adjustment or credit grant doesn’t fund this balance. |
| Correct a finalized invoice without replacing it. | [Credit note](https://docs.stripe.com/invoicing/dashboard/credit-notes.md) | Reduces an open invoice’s amount owed. For a paid invoice, allocate the credit-note total to a refund, the invoice balance, or an adjustment outside Stripe. |
| Return money collected through a payment. | [Refund](https://docs.stripe.com/refunds.md) | Returns all or part of a successful payment, subject to payment-method limits. For an invoice correction, use a credit note to create or link the refund. |

### Timing, expiration, and reversals 

| Mechanism | Timing | Expiration | Reversal behavior |
| --- | --- | --- | --- |
| Invoice balance adjustment | By default, applies to the next finalized invoice in the matching currency, after taxes and billing credits. | No expiration timestamp. | An opposite transaction reverses an adjustment, but doesn’t unapply credit from an invoice. Voiding an eligible invoice restores its applied invoice balance credit. |
| Billing credit grant | Applies at finalization, after discounts and before taxes and the invoice balance, subject to [eligibility rules](https://docs.stripe.com/billing/subscriptions/usage-based/billing-credits.md#credit-grant-eligibility). | Optional `expires_at`. You can also expire remaining credits. | Voiding an invoice reinstates applied credits, which expire immediately if the grant has expired. A credit note doesn’t reinstate them. You can only void grants never applied to an invoice. |
| Cash balance | Funds apply automatically or through manual reconciliation. | No grant-style expiration. Follow the [bank transfer refund rules](https://docs.stripe.com/payments/customer-balance/refunding.md) to return funds. | Refund bank transfer payments to the cash balance or the customer’s bank account. Canceling a partially funded PaymentIntent returns applied funds to the cash balance. |
| Credit note | Adjusts a finalized invoice without recording a payment. | Not applicable. A credit note isn’t stored credit. | You can void a credit note only on an open invoice. This reverses its invoice adjustment, not a credit grant application. |
| Refund | Requested after payment succeeds. Completion depends on the payment method and refund status. | Not applicable. Payment-method rules can limit refund eligibility. | Some refunds can be canceled before completion. A refund doesn’t replenish a billing credit grant. |

## Example use cases 

Some common use cases for customer invoice balances include:

- [Issuing a Credit Note](https://docs.stripe.com/invoicing/dashboard/credit-notes.md) to create a credit that reduces the amount due on the next invoice.
- Prorations from [downgrading a subscription](https://docs.stripe.com/billing/subscriptions/change-price.md) can indirectly create credits to reduce the amount due on the next invoice.
- When the amount due on an invoice is less than the [minimum chargeable amount](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts) the invoice is marked as paid and the amount owed moved to the invoice balance as a debit. This functionality only occurs for customers without a [cash_balance](https://docs.stripe.com/billing/customer/balance.md#customer-cash-balances).

## Customer invoice balance details 

Keep the following details in mind when using customer invoice balances. By default:

- The invoice balance automatically applies to the next invoice finalized for the customer.
- A credit invoice balance is applied up to the invoice total amount.
- A debit invoice balance applies the full balance to the invoice.

To use the Customer Balance Transaction preview API to apply existing credit to a specific open invoice, see [Apply credit to an open invoice](https://docs.stripe.com/billing/customer/balance.md#apply-to-open-invoice).

You can customize how customer balance applies to invoices using [customer balance application scripts](https://docs.stripe.com/billing/scripts/customer-balance.md).

The following constraints apply to customer balances:

- The invoice balance and the invoice currencies must match.
- Customers with a [cash balance](https://docs.stripe.com/api/customers/object.md#customer_object-cash_balance) must maintain a zero or negative balance. The invoice balance can only reduce the amount due on the next invoice.
- The invoice balance doesn’t apply to invoices created by Checkout Sessions with [invoice_creation](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-invoice_creation) enabled.
- If you [edit an open invoice](https://docs.stripe.com/invoicing/invoice-edits.md), Stripe applies any invoice balance to the revised invoice.

## Debits and credits 

**Negative values** are treated as a *credit* (a reduction in the amount owed by the customer) that you can apply to the next invoice.

**Positive values** are treated as a *debit* (an increase in the amount owed by the customer to you) that you can apply to the next invoice.

## Transactions 

All modifications to the invoice balance are recorded as [Transactions](https://docs.stripe.com/api/customer_balance_transactions/object.md). After it’s been created, you can only update its `description` or `metadata`—you can’t edit other properties or delete a transaction.

### Undo a transaction

To reverse a credit or debit adjustment, create an opposite adjustment. For example, if you credit the customer 10 USD, debit the customer 10 USD in a new transaction. An opposite adjustment doesn’t unapply credit from an invoice. For more information, see [Behavior and limitations](https://docs.stripe.com/billing/customer/balance.md#apply-to-open-invoice).

### Transaction types 

[Transactions](https://docs.stripe.com/api/customer_balance_transactions/object.md) that you create as balance adjustments with the API or Dashboard have a [type](https://docs.stripe.com/api/customer_balance_transactions/object.md#customer_balance_transaction_object-type) value of `adjustment`. You can also create `applied_to_invoice` transactions with the Customer Balance Transaction preview API to [apply existing credit to an open invoice](https://docs.stripe.com/billing/customer/balance.md#apply-to-open-invoice).

The `type` property has many more possible values to represent the creation source and reason for the transaction. The following table outlines and describes each of these `type` values:

| Type | Description |
| --- | --- |
| `adjustment` | An explicitly created adjustment transaction to debit or credit the invoice balance. |
| `applied_to_invoice` | Traces the application of credit against a linked [Invoice](https://docs.stripe.com/invoicing/overview.md). |
| `credit_note` | Traces the creation of credit to a [Credit Note](https://docs.stripe.com/invoicing/dashboard/credit-notes.md) and the associated [Invoice](https://docs.stripe.com/invoicing/overview.md). |
| `invoice_too_small` | When the amount due on an invoice is less than our [minimum chargeable amount](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts) and the customer doesn’t have a cash balance, we debit the invoice to the invoice balance and add it to the amount due of the next issued invoice. |
| `invoice_too_large` | When the amount due on an invoice is greater than our [maximum chargeable amount](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts) and the customer doesn’t have a cash balance, we debit the invoice to the invoice balance and add it to the amount due of the next issued invoice. |
| `unapplied_from_invoice` | Traces the reversal of an applied invoice balance from a linked [Invoice](https://docs.stripe.com/invoicing.md). Paired with an earlier `applied_to_invoice` transaction. |
| `unspent_receiver_credit` | When unspent funds in [receiver Sources](https://docs.stripe.com/sources.md#flow-for-customer-action) attached to a customer without a cash balance aren’t fully charged after 60 days, Stripe automatically charges them on your behalf and credits your balance. When this happens, Stripe also creates a corresponding credit transaction. |
| `initial` | Represents the starting value of the customer invoice balance when a customer is created using the API with a non-zero invoice balance. |

## Modify the invoice balance 

#### Dashboard

You can modify a customer invoice balance in the Dashboard by creating a new [Customer Balance Transaction](https://docs.stripe.com/api/customer_balance_transactions/object.md) adjustment from the customer details page.

Under **Customer invoice balance**, click **Adjust balance** to display the **Credit balance adjustment** modal.

You can set information about the adjustment, such as:

- **Adjustment type**: Choose credit or debit
- **Currency**: Available only if the customer doesn’t have a currency set
- **Amount**
- **Internal note**: Visible to Dashboard users, but not to the customer
![How to adjust a customer's subscription balance.](https://b.stripecdn.com/docs-statics-srv/assets/2-Customer-balance.ed7d6df96ba2b8595461e1091e4da7a9.png)

#### API

Create adjustments using the [Customer Balance API](https://docs.stripe.com/api/customer_balance_transactions/create.md), as shown in the following code example.

If you represent your customers as [customer-configured Accounts instead of Customers](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md), pass the `Account` ID instead of the `Customer` ID (for example, `v1/customers/acct_xxxxx/balance_transactions`).

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/balance_transactions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=-500 \
  -d currency=usd
```

## Apply credit to an open invoice  (Public preview)

You can manually apply a customer’s existing invoice credit balance to a specific open invoice instead of waiting for Stripe to apply it automatically to a new invoice.

The Customer Balance Transaction preview API is available with API version `2026-11-18.preview`. You don’t need to enroll your account. Access to this preview doesn’t change the restrictions that apply to generally available API versions or the Dashboard.

## Before you begin

Before you apply credit:

- Set `Stripe-Version: 2026-11-18.preview` on both the credit application and invoice retrieval requests. If you use an SDK, install the corresponding released [public preview SDK](https://docs.stripe.com/sdks/versioning.md#public-preview-release-channel) that supports manual invoice credit application. Generally available SDKs and older preview SDKs might not include the required parameters and properties.
- Use the customer’s invoice credit balance, not their [cash balance](https://docs.stripe.com/api/customers/object.md#customer_object-cash_balance). The customer must have enough available credit to cover the amount you want to apply.
- Select an open invoice that belongs to the customer and uses the same account and mode. The invoice must have no pending payment, and the request currency must match the invoice currency. For a connected account, use an [account-scoped request](https://docs.stripe.com/connect/authentication.md#stripe-account-header).
- Choose a positive integer amount in the currency’s [minor unit](https://docs.stripe.com/currencies.md#zero-decimal) that doesn’t exceed the invoice’s remaining unpaid amount.
- Send requests from your server using a secret API key stored securely in your environment. When possible, use a restricted API key with the `customer_write` permission to apply credit and the `invoice_read` permission to retrieve the invoice. Never embed secret keys in code or expose them in client-side code. See [API key management](https://docs.stripe.com/keys-best-practices.md).

To test the integration in a sandbox, finalize the invoice before you [create the credit adjustment](https://docs.stripe.com/billing/customer/balance.md#modifying) that you want to apply manually. If you create the adjustment first, Stripe might apply the credit automatically when you finalize the invoice.

### Apply the credit

[Create a customer balance transaction](https://docs.stripe.com/api/customer_balance_transactions/create.md?api-version=2026-11-18.preview) with `type=applied_to_invoice`, `applied_to_invoice[invoice]`, `amount`, and `currency`. A positive transaction amount consumes existing credit. It doesn’t grant new credit. Omitting `type` continues to create an ordinary adjustment instead.

For example, to apply 30 USD (3000 cents) to an open USD invoice, make this request from your server. Generate a unique idempotency key for this intended application; don’t derive it from the invoice ID and amount.

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/balance_transactions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-11-18.preview" \
  -H "Idempotency-Key: {{IDEMPOTENCY_KEY}}" \
  -d type=applied_to_invoice \
  -d "applied_to_invoice[invoice]={{INVOICE_ID}}" \
  -d amount=3000 \
  -d currency=usd
```

Save the returned balance transaction `id` to reconcile the application with the invoice and the customer’s transaction history.

### Verify the invoice

[Retrieve the invoice](https://docs.stripe.com/api/invoices/retrieve.md?api-version=2026-11-18.preview) after the request:

```curl
curl https://api.stripe.com/v1/invoices/{{INVOICE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-11-18.preview"
```

The invoice’s [customer_balance](https://docs.stripe.com/api/invoices/object.md?api-version=2026-11-18.preview#invoice_object-customer_balance) property breaks down the credit applied to the invoice:

- `automatically_applied_balance`: Credit applied when Stripe finalized the invoice.
- `manually_applied_balance`: Credit applied after finalization.
- `applied_balance`: The total automatically and manually applied credit.

These values are **negative** because the credit reduces the amount owed. However, pass `amount` as a positive value in the application request.

For example, a 50 USD invoice with 10 USD automatically applied at finalization starts with 40 USD due. After the customer receives at least 30 USD more credit, applying 30 USD leaves 10 USD due and 40 USD total applied. Use the generated retrieval request above to check these values on the invoice (amounts are in cents):

- `status`: `open`
- `amount_due`: `1000`
- `customer_balance.automatically_applied_balance`: `-1000`
- `customer_balance.manually_applied_balance`: `-3000`
- `customer_balance.applied_balance`: `-4000`

A partial application normally leaves the invoice `open`. Applying the full remaining unpaid amount transitions it to `paid`; if a remainder is below the [minimum chargeable amount](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts), Stripe might also settle it.

### Handle errors and retries

If the API rejects the preview parameters or the invoice response doesn’t include `customer_balance`, verify that both requests use API version `2026-11-18.preview` and that your SDK supports this feature. A generally available SDK doesn’t provide access to public preview features.

A request can return HTTP 400 when:

- The invoice ID doesn’t belong to the specified customer, or the invoice isn’t open or has a pending payment. Check the invoice and customer IDs and wait for any pending payment to resolve.
- The request currency doesn’t match the invoice currency. Use the invoice’s currency.
- The customer has insufficient available credit, or the amount exceeds the invoice’s remaining unpaid amount. Reduce the amount or add credit before trying again.
- The amount is zero, negative, or not an integer in the currency’s minor unit. Specify a positive integer.

Before constructing a *changed* request after an error, re-fetch the customer credit balance and invoice. Use a unique [idempotency key](https://docs.stripe.com/api/idempotent_requests.md) for each intended application, even if you apply the same amount to the same invoice again. If a request times out, retry that **same request with the same key** instead of generating a new one; use a new key only for a new intended application.

### Behavior and limitations

- There’s no standalone API to unapply credit from an invoice. Creating an opposite adjustment doesn’t undo an invoice application.
- Voiding an eligible open invoice restores its applied credit to the customer’s balance.
- Applying credit doesn’t change the invoice’s tax calculations.
- This integration doesn’t introduce new webhook event types. Existing invoice and balance events still fire as applicable.
- Stripe Revenue Recognition supports manually applying credit to open invoices. See [Revenue Recognition with customer credit balances](https://docs.stripe.com/revenue-recognition/methodology/subscriptions-and-invoicing.md#customer-credit-balance).
- Stripe Sigma queries and exports don’t include the automatically applied, manually applied, or total credit amounts. Retrieve these values with the Invoice API.

## Invoice balance transaction history 

#### Dashboard

Audit adjustments to a customer invoice balance in the Dashboard on their customer details page, under **Customer invoice balance**.

This section displays the current value of the invoice balance. Click **View details** to see the transaction history used to calculate that value. Each transaction line displays information relevant to the [transaction type](https://docs.stripe.com/billing/customer/balance.md#types), such as a link to the invoice that applied the invoice balance, or the credit note that credited the balance.
![Viewing the invoice balance transaction history](https://b.stripecdn.com/docs-statics-srv/assets/3-Balance-history.446845092bb178c7924a9cbee2538f94.png)

#### API

Use the [Customer Balance List](https://docs.stripe.com/api/customer_balance_transactions/list.md) to retrieve a list of all transactions for a customer.

If you represent your customers as [customer-configured Accounts instead of Customers](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md), pass the `Account` ID instead of the `Customer` ID (for example, `v1/customers/acct_xxxxx/balance_transactions`).

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/balance_transactions \
  -u "<<YOUR_SECRET_KEY>>:"
```

## Credit-note and invoice-void examples 

The following examples are independent alternatives, not sequential operations on the same invoice. Each starts with:

- One subscription invoice line for 100 USD of metered usage reported through Meters.
- A 40 USD monetary credit grant, effective and eligible for that usage, fully applied at finalization.
- No taxes, discounts, invoice balance adjustments, other grants, or customer cash balance.
- A remaining invoice amount of 60 USD, collected by card in the paid-invoice examples.

After finalization, the original grant’s ledger and available balances are both 0 USD. The invoice balance remains 0 USD. The examples exclude payment processing fees and assume no other balance activity before verification.

### Partial credit note with a refund 

The customer pays 60 USD by card and the invoice becomes `paid`. To credit half of the usage and return the corresponding money and billing credits:

1. [Preview a credit note](https://docs.stripe.com/api/credit_notes/preview.md) for 50 USD against the original invoice line. Stripe attributes 20 USD to the applied grant: `50 × 40 ÷ 100 = 20`. Deducting that grant-funded share leaves a credit-note `total` of 30 USD (`3000`), with the 20 USD attribution in `pretax_credit_amounts`.
2. [Issue the credit note](https://docs.stripe.com/invoicing/integration/programmatic-credit-notes.md#paid-invoices) with `refund_amount=3000`. After the refund succeeds, 30 USD returns to the original card and the business retains 30 USD of the payment.
3. To restore the grant-funded share, separately [create a credit grant](https://docs.stripe.com/billing/subscriptions/usage-based/billing-credits/implementation-guide.md#grant-the-billing-credits) for 20 USD. Choose its category, applicable prices, effective date, and expiration to match your intended replacement.

Verify that the refund succeeded and check the grants separately: the original stays at 0 USD, and the replacement has 20 USD available if it’s immediately effective and unexpired. The invoice balance and cash balance remain 0 USD.

### Partial credit note with future invoice credit 

Alternatively, issue the same credit note with `credit_amount=3000` instead of `refund_amount=3000`. The business retains the full 60 USD card payment, and the invoice balance receives a 30 USD credit. Follow the credit note’s `customer_balance_transaction` to verify a `credit_note` transaction of `-3000` in USD minor units.

If you also create the 20 USD replacement grant as in the refund example, the customer has 30 USD of invoice balance credit and 20 USD of billing credits, not a 50 USD grant. No amount goes to the cash balance. Don’t also refund the same 30 USD unless you intend to give an additional benefit. Invoice balance credits and grants have different eligibility and tax timing.

### Void before collecting the card payment 

Start from the same finalized invoice, but don’t collect the remaining 60 USD. The invoice is still `open` and has no pending payment. [Void the invoice](https://docs.stripe.com/invoicing/overview.md#void) to cancel it entirely. Stripe reinstates the applied 40 USD to the original grant, so no replacement grant is needed.

The remaining 60 USD is no longer collectible on this invoice. No payment was collected, so there’s no refund. The invoice balance and cash balance remain 0 USD. If the grant has expired, the reinstated credits expire immediately and aren’t available for future usage.

Verify `status=void` on the invoice and a grant transaction with `credit.type=credits_application_invoice_voided`, a 40 USD amount, and a reference to that invoice. Check the credit balance summary for 40 USD available if the grant remains effective and unexpired. A reinstatement transaction alone doesn’t prove the credits are spendable.

You can’t void the paid invoice from the previous examples. Use a credit note for a paid-invoice correction.

## Verify the credit destination 

Save the customer, invoice, credit note, grant, balance transaction, and refund IDs relevant to your adjustment. Use the corresponding API or Dashboard history to confirm the destination, not only the amount shown on the invoice.

| Destination or adjustment | Verification |
| --- | --- |
| Invoice balance | [List customer balance transactions](https://docs.stripe.com/api/customer_balance_transactions/list.md). Follow the linked invoice or credit note and check the transaction type, currency, amount, and ending balance. |
| Billing credit grant | [Retrieve a credit balance summary](https://docs.stripe.com/api/billing/credit-balance-summary/retrieve.md) filtered to the relevant grant, and [list credit balance transactions](https://docs.stripe.com/api/billing/credit-balance-transaction/list.md) for that grant. Check both ledger and available balances, plus the grant’s effective date, expiration, currency, and applicability. |
| Cash balance | [View the cash balance](https://docs.stripe.com/payments/customer-balance.md#view-balance) and its [cash balance transactions](https://docs.stripe.com/payments/customer-balance.md#cash-balance-transactions). Confirm whether funds returned to the cash balance or the customer’s bank account. |
| Credit note | [Retrieve the credit note](https://docs.stripe.com/api/credit_notes/retrieve.md). Check `total`, `pretax_credit_amounts`, `customer_balance_transaction`, and refunds as applicable. Preview line-based credits before issuing them, especially when grants, discounts, or taxes apply. |
| Refund | [Retrieve the refund](https://docs.stripe.com/api/refunds/retrieve.md) and confirm its amount, payment association, and status. A pending or failed refund doesn’t confirm that the customer received money. |

## Customer cash balances 

Customers using the [bank transfers](https://docs.stripe.com/payments/bank-transfers.md) payment method have a [cash balance object](https://docs.stripe.com/api/customers/object.md#customer_object-cash_balance) with one or more currencies in the `available` object. You can use the funds to [make payments](https://docs.stripe.com/payments/customer-balance.md#make-cash-payment) or pay invoices.

> #### Manage cash balances for customer-configured Accounts
> 
> If you use customer-configured [Accounts](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-customer) to represent your customers, you can access an `Account`’s cash balance by passing its ID instead of the `Customer` ID (for example, `v1/customers/acct_xxxxx/cash_balance_transactions`).

Customers with available balances have the following behavior:

- You can’t create a negative customer cash balance since it represents money sent from the `Customer`.
- You can’t finalize a too-small or too-large invoice with the cash balance (for example, creating a subscription for 0.01 USD). Learn more about [minimum and maximum amounts](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts).
- You can delete `Customers` that have a cash balance, but only if their cash balance is 0.
- You can’t remove a `Customer`’s available balance.

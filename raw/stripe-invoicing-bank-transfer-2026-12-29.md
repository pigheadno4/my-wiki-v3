<!-- Source URL: https://docs.stripe.com/invoicing/bank-transfer -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Bank transfer

Accept bank transfer payments on your invoices.

You can offer your customers the ability to pay your invoices with bank transfers, such as ACH in the US, or Bacs in the UK. Stripe creates a unique virtual bank account number and displays it on the invoice PDF and the [hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md), so your customers know where to send the funds.

Stripe automatically reconciles these bank transfers to the correct invoices when they’re received. If we can’t automatically reconcile a transfer, it remains in the customer balance until you manually reconcile it.

This method allows you to accept bank transfers without exposing your own bank details.

## Receive a bank transfer 

You can enable bank transfer as a supported payment method through the Dashboard or API.

#### Dashboard

To enable bank transfers as a default payment method for USD and GBP invoices:

1. In the Stripe Dashboard, go to **Settings** > **Billing** > [Invoices](https://dashboard.stripe.com/settings/billing/invoice).
2. Under **Default payment methods**, select **Edit payment methods**.
3. On the next page, click **Turn on** for **Bank transfer**.
4. After the bank transfer payment method shows an active status, bank transfer payments display by default for any new invoice you create. If **Bank transfer** doesn’t appear on the invoice settings page, first enable it in your [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods).

> For all other currencies, you can’t enable bank transfers as a default payment method. However, you can add it as a payment method on individual invoices.

#### API

The following diagram shows an overview of the common steps when accepting a bank transfer payment:

Common steps when accepting a bank transfer payment (See full diagram at https://docs.stripe.com/invoicing/bank-transfer)

```text
[Server] -- Stripe creates an invoice with bank account information: POST /v1/invoices --> [Stripe]
[Stripe] -- Invoice sent by email --> [Customer]
[Customer] -- The customer sends the correct amount of funds by bank transfer --> [Stripe]
[Stripe] -- Adds funds to cash balance --> [Stripe]
[Stripe] -- Reconciles against outstanding invoices --> [Stripe]
[Stripe] -- POST invoice.paid webhook --> [Server]
[Stripe] -- POST payment_intent.succeeded webhook --> [Server]
[Server] -- Responds with 200 OK --> [Stripe]
```

To accept bank transfers on an invoice, include `customer_balance` in `payment_settings[payment_method_types]` when you create the invoice.

If you represent your customers as customer-configured [Account](https://docs.stripe.com/api/v2/core/accounts/object.md) objects instead of [Customer](https://docs.stripe.com/api/customers/object.md) objects, replace the `customer` parameter in these code examples with the `customer_account` parameter. For more details, see [Represent customers using Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md).

#### EU

First, you create an invoice.

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_settings[payment_method_types][]=customer_balance" \
  -d "payment_settings[payment_method_options][customer_balance][funding_type]=bank_transfer" \
  -d "payment_settings[payment_method_options][customer_balance][bank_transfer][type]=eu_bank_transfer" \
  -d "payment_settings[payment_method_options][customer_balance][bank_transfer][eu_bank_transfer][country]=NL" \
  -d collection_method=send_invoice \
  -d days_until_due=30
```

Then you can add one or more invoice items to the invoice.

```curl
curl https://api.stripe.com/v1/invoiceitems \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1234 \
  -d currency=eur \
  -d "customer={{CUSTOMER_ID}}" \
  -d "description=Professional services" \
  -d "invoice={{INVOICE_ID}}"
```

Then you can finalize the invoice.

```curl
curl -X POST https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/finalize \
  -u "<<YOUR_SECRET_KEY>>:"
```

After the invoice is finalized, your customer can view their payment instructions on the hosted invoice page. The URL for the hosted invoice page is included in the API response as `hosted_invoice_url`.

#### UK

First, you create an invoice.

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_settings[payment_method_types][]=customer_balance" \
  -d collection_method=send_invoice \
  -d days_until_due=30
```

Then you can add one or more invoice items to the invoice.

```curl
curl https://api.stripe.com/v1/invoiceitems \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1234 \
  -d currency=gbp \
  -d "customer={{CUSTOMER_ID}}" \
  -d "description=Professional services" \
  -d "invoice={{INVOICE_ID}}"
```

Then you can finalize the invoice.

```curl
curl -X POST https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/finalize \
  -u "<<YOUR_SECRET_KEY>>:"
```

After the invoice is finalized, your customer can view their payment instructions on the hosted invoice page. The URL for the hosted invoice page is included in the API response as `hosted_invoice_url`.

#### JP

First, you create an invoice.

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_settings[payment_method_types][]=customer_balance" \
  -d collection_method=send_invoice \
  -d days_until_due=30
```

Then you can add one or more invoice items to the invoice.

```curl
curl https://api.stripe.com/v1/invoiceitems \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1234 \
  -d currency=jpy \
  -d "customer={{CUSTOMER_ID}}" \
  -d "description=Professional services" \
  -d "invoice={{INVOICE_ID}}"
```

Then you can finalize the invoice.

```curl
curl -X POST https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/finalize \
  -u "<<YOUR_SECRET_KEY>>:"
```

After the invoice is finalized, your customer can view their payment instructions on the hosted invoice page. The URL for the hosted invoice page is included in the API response as `hosted_invoice_url`.

#### MX

First, you create an invoice.

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_settings[payment_method_types][]=customer_balance" \
  -d collection_method=send_invoice \
  -d days_until_due=30
```

Then you can add one or more invoice items to the invoice.

```curl
curl https://api.stripe.com/v1/invoiceitems \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1234 \
  -d currency=mxn \
  -d "customer={{CUSTOMER_ID}}" \
  -d "description=Professional services" \
  -d "invoice={{INVOICE_ID}}"
```

Then you can finalize the invoice.

```curl
curl -X POST https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/finalize \
  -u "<<YOUR_SECRET_KEY>>:"
```

After the invoice is finalized, your customer can view their payment instructions on the hosted invoice page. The URL for the hosted invoice page is included in the API response as `hosted_invoice_url`.

#### US

First, you create an invoice.

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_settings[payment_method_types][]=customer_balance" \
  -d collection_method=send_invoice \
  -d days_until_due=30
```

Then you can add one or more invoice items to the invoice.

```curl
curl https://api.stripe.com/v1/invoiceitems \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1234 \
  -d currency=usd \
  -d "customer={{CUSTOMER_ID}}" \
  -d "description=Professional services" \
  -d "invoice={{INVOICE_ID}}"
```

Then you can finalize the invoice.

```curl
curl -X POST https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/finalize \
  -u "<<YOUR_SECRET_KEY>>:"
```

After the invoice is finalized, your customer can view their payment instructions on the hosted invoice page. The URL for the hosted invoice page is included in the API response as `hosted_invoice_url`.

### Handle underpayments and overpayments 

With bank transfer payments, it’s possible that the customer sends you more or less than the expected payment amount. If the customer sends too little, Stripe partially funds an open Payment Intent. Invoices won’t be partially funded and remain open until incoming funds cover the full invoice amount.

If the customer sends more than the expected amount, Stripe attempts to reconcile the incoming funds against an open payment and keep the remaining excess amount in the customer balance. Learn more about [how Stripe handles reconciliation](https://docs.stripe.com/payments/customer-balance/reconciliation.md).

When a customer underpays:

A customer has sent a bank transfer for less than the expected amount (See full diagram at https://docs.stripe.com/invoicing/bank-transfer)

```text
[Stripe] -- POST cash_balance.funds_available --> [Server]
[Server] -- Responds with 200 OK --> [Stripe]
```

When a customer overpays:

A customer has sent a bank transfer for more than the expected amount (See full diagram at https://docs.stripe.com/invoicing/bank-transfer)

```text
[Stripe] -- POST payment_intent.succeeded --> [Server]
[Stripe] -- POST cash_balance.funds_available --> [Server]
[Stripe] -- POST invoice.paid --> [Server]
[Server] -- Responds with 200 OK --> [Stripe]
```

## Automatic transfer reconciliation 

When Stripe receives an inbound transfer, it uses the transfer’s reference code and amount to find matching invoices.

If multiple invoices are eligible, Stripe prioritizes them by due date or finalization date. If reference matching doesn’t use all the funds, later matching steps consider the customer’s full cash balance, including unreconciled funds from earlier transfers.

### Reference codes 

​​Transfers commonly include a memo, such as:

- *INVOICE-0011*
- *Payment for INVOICE-0001*
- *This is for 001. I’ll send the check for 002 next week.*

If the memo contains an invoice number, Stripe first attempts to reconcile the transfer to the referenced invoice. A direct reference match bypasses the 365-day overdue limit. Stripe reconciles the transfer to the matched invoice regardless of how long it’s been overdue.

### Exact amount 

If there’s no reference match, Stripe looks for the oldest open invoice where the amount precisely matches the amount available in the cash balance. If we find one, we reconcile the funds to the invoice. For amount-based and multi-invoice matching, Stripe can only reconcile cash balance funds to open or past due invoices that are less than 365 days overdue.

### Multiple invoices 

If any balance remains, it’s possible that your customer tried to pay multiple invoices with one or more transfers. Stripe looks for a group of invoices (five or fewer) where the available cash balance matches the total expected. If there are multiple possible combinations, Stripe selects the smallest combination. If there are multiple options for the smallest combination, Stripe selects the combination that contains the oldest invoice.

### Oldest payable invoice 

If more balance remains, it’s possible that your customer tried to pay multiple invoices with one transfer, or transferred extra funds. Stripe progressively pays open invoices by due date or until no invoices remain to pay.

### Reconciliation failures 

When funds transferred to Stripe aren’t reconciled to any open [PaymentIntents](https://docs.stripe.com/api/payment_intents.md) or invoices, the funds are placed in the customer balance and Stripe sends the `cash_balance.funds_available` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination).

## Fix a reconciliation mistake 

If Stripe applies a bank transfer payment to the wrong invoice, you can [unapply the payment](https://docs.stripe.com/invoicing/apply-payments.md#unapply-a-payment-from-an-invoice) to reopen the invoice. Before you begin, review the [payment application limitations](https://docs.stripe.com/invoicing/apply-payments.md), including invoice eligibility and integration support.

After you unapply the payment, you can reapply it to another open invoice for the same customer. On that invoice, select **Apply payment**. The payment amount can’t exceed the invoice’s remaining balance, and you can’t split an existing payment across invoices.

If you do need to apply a single bank transfer payment across multiple invoices, follow these steps after you unapply the payment:

1. [Set the customer’s reconciliation mode to manual](https://docs.stripe.com/payments/customer-balance/reconciliation.md#cash-override-reconciliation-behavior). This prevents Stripe from automatically applying the funds to another invoice when you refund the payment to the customer’s cash balance in the next step.
2. [Refund the payment to the customer’s cash balance](https://docs.stripe.com/payments/customer-balance/refunding.md#refund-customer-balance-payment-customer-balance). In the refund dialog, select **Customer cash balance** as the destination instead of the customer’s bank account.
3. In the Dashboard, open each invoice you want to pay, click **Charge customer**, and select **Cash Balance** as the payment method. The invoice must accept bank transfers, and the customer must have a cash balance in the invoice’s currency.
4. After you allocate the funds, turn automatic reconciliation back on for the customer.

## Manual reconciliation 

In certain circumstances, you might want to [override the Stripe automatic reconciliation](https://docs.stripe.com/payments/customer-balance/reconciliation.md#cash-manual-reconciliation) behavior on a per-customer basis.

In manual reconciliation mode, Stripe doesn’t attempt to automatically reconcile any funds received, so you must manually reconcile all payments.

Learn more about [manual payment application](https://docs.stripe.com/invoicing/apply-payments.md).

## Unreconciled cash balance funds 

Funds might remain unreconciled in a customer balance, for example, if a customer sends excess funds and there are no open invoices. If funds remain unreconciled for 75 days, Stripe automatically attempts to return the aged portion to the customer’s bank account. A return can fail if the customer’s bank can’t process it (for example, if the bank account is closed).

Newer funds remain in the cash balance and follow their own 75-day timeline. If the aged funds remain at the 90-day mark, Stripe transfers that portion to your Stripe account balance instead of making another return attempt.

You can see the full list of customers who have [unreconciled cash balances](https://docs.stripe.com/payments/customer-balance/reconciliation.md#cash-unreconciled-funds) and the attempted return date in your [Dashboard](https://dashboard.stripe.com/test/customers?tab=remaining_balance).

## Confirm account ownership 

Your customer might want to verify your bank details before initiating a transfer. If they ask for account ownership verification (or a bank verification letter), you can [download a letter confirming account ownership](https://docs.stripe.com/payments/customer-balance/funding-instructions/account-ownership-letter.md).

## Underpayments 

Your customer’s payment might be slightly less than the amount required to pay the invoice fully. This can be common with international wire transfers. Instead of handling this and similar situations manually, you can configure an underpayment threshold below which you consider it acceptable to automatically close the invoice and credit the customer the difference.

To configure this setting, go to **Settings** > **Billing** > [Invoices](https://dashboard.stripe.com/settings/billing/invoice). Under **Adjustments and reconciliation**, enable **Automatically write-off invoices**.

When you finalize an invoice, Stripe applies the customer’s existing cash balance if it can fully pay the invoice after accounting for this threshold. If the available balance is less than that amount, Stripe leaves the funds in the cash balance instead of partially applying them to the newly finalized invoice.

## Partial payments 

If your customer wants to pay an invoice with multiple payments, you can allow Stripe to automatically reconcile incoming bank transfer payments to open or past due invoices, even if the amount of the transfer doesn’t fully pay an invoice. We only attempt a partial reconciliation if your customer provides an invoice number in the transfer memo. For Connect invoices, Stripe doesn’t apply cash balance funds as partial payments. The customer’s available cash balance must cover the invoice’s full remaining amount before Stripe applies the funds.

This setting applies when an incoming bank transfer arrives. It doesn’t cause Stripe to partially apply an existing cash balance when you finalize a new invoice.

To configure this setting, go to **Settings** > **Billing** > [Invoices](https://dashboard.stripe.com/settings/billing/invoice). Under **Adjustments and reconciliation**, enable **Automatically reconcile partial bank transfer payments**.

## Payment instructions 

For each customer, Stripe generates a unique, virtual bank account number that can accept transfers in the currency of the invoice. The transfer instructions for this virtual bank account are visible to your customer on invoices.

The payment details Stripe creates are:

- **Unique**: No customers have the same account number.
- **Consistent**: A single customer consistently receives the same funding instructions across multiple invoices.
- **Currency-appropriate**: In countries where bank transfers are supported, Stripe generates local bank account information (for example, a UK account for customers in the UK).
- **Customer-localized**: Payment instructions shown on invoices respect [customer-preferred languages](https://docs.stripe.com/invoicing/customize.md#customer-language), so you can localize instructions for each customer.

In some countries, Stripe also provides you with a unique transfer reference number for your customer to include with each transfer to help match the transfer against outstanding payments. Some countries have limits on the number of virtual bank account numbers that you can create for free.

​​After a virtual bank account in Stripe receives a transfer, Stripe automatically reconciles the funds to open invoices and creates a payment to pay the invoice.

## Refund transfers 

You can refund completed payments directly to the customer’s bank account or to the customer balance on Stripe. If you enabled automatic reconciliation and you send funds to the customer balance, Stripe automatically attempts to reconcile the funds to open invoices.

## Test bank transfers 

You can [test an inbound transfer of funds](https://docs.stripe.com/payments/bank-transfers/accept-a-payment.md?payment-ui=direct-api#test-your-integration) in the Dashboard or with the Stripe CLI.

<!-- Source URL: https://docs.stripe.com/billing/revenue-recovery/smart-retries -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Automate payment retries

Automatically retry failed subscription and invoice payments to reduce involuntary churn.

Use Smart Retries to automatically retry failed subscription and invoice payments and help recover revenue. This includes subscriptions created with [payment links](https://docs.stripe.com/payment-links.md). We enable Smart Retries by default for new Stripe accounts. You can also create a [custom retry schedule](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#custom-retry-schedule).

Stripe doesn’t retry payments when:

- No payment method is available.
- The issuer returns a [hard decline code](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#non-retryable-decline-codes).
- The payment card is [India-issued](https://docs.stripe.com/india-recurring-payments.md).
- The Stripe *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) account has been disconnected.
- The payment method doesn’t support automatic retries, such as Cash App Pay or Amazon Pay. See [Retry local payment methods](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#direct-debit-retries).

## Configure retries

To configure retries in the Dashboard:

- **Subscriptions**: Go to **Billing** > **Revenue recovery** > [Retries](https://dashboard.stripe.com/revenue_recovery/retries).
- **One-time invoices**: Go to **Settings** > **Billing** > [Invoices](https://dashboard.stripe.com/settings/billing/invoice), then go to **Advanced invoicing features**.
- **Local payment methods**: Configure retries using payment method settings, not card retry settings. See [Local payment method retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#direct-debit-retries).

## Payment method ordering 

When retrying, Stripe uses the first available payment method in this list, in this order:

| Priority | Payment method | API attribute |
| --- | --- | --- |
| 1 | Subscription default payment method | [subscription.default_payment_method](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-default_payment_method) |
| 2 | Subscription default payment source | [subscription.default_source](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-default_source) |
| 3 | Customer default payment method | - [customer.invoice_settings.default_payment_method](https://docs.stripe.com/api/customers/object.md#customer_object-invoice_settings-default_payment_method) (for `Customer` objects) - [configuration.customer.billing.default_payment_method](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-customer-billing-default_payment_method) (for customer-configured `Account` objects) |
| 4 | (Legacy) Customer default payment source | [customer.default_source](https://docs.stripe.com/api/customers/object.md#customer_object-default_source) |

When you update payment methods after a failed payment attempt, update the field where the previous payment failed. For example, if a subscription has a `default_payment_method`, but you only update `customer.invoice_settings.default_payment_method`, Stripe continues to retry on the subscription’s `default_payment_method`.

## Smart Retries

Using AI, Smart Retries chooses the best times to retry failed payment attempts to increase the chance of successfully paying an invoice. The AI model behind Smart Retries uses time-dependent, dynamic signals, such as:

- The number of different devices that have presented a given payment method in the last *N* hours.
- The best time to pay (payments made for debit cards in certain countries might be slightly more successful at 12:01 am in local time zones).

Stripe uses this information to assess when to retry payments. We continuously learn from new purchaser behaviors and transactions, which provide for a more targeted approach over traditional rules-based payment retry logic. 

Smart Retries reattempts the charge according to your specifications for the number of retries and the maximum duration. You can set the Smart Retry policy to retry payment a specific number of times within a time period: 1 week, 2 weeks, 3 weeks, 1 month, or 2 months. For new Stripe accounts, Stripe enables Smart Retries by default and configures it for up to 8 retries within 2 weeks. You can also use [automations](https://docs.stripe.com/billing/automations.md) to create different retry policies for different customer segments.

You can override this behavior by [disabling Smart Retries](https://dashboard.stripe.com/revenue_recovery/retries) and defining your own custom retry rules. When Stripe schedules an automatic payment retry using Smart Retries or a custom retry schedule, the invoice’s [next_payment_attempt](https://docs.stripe.com/api/invoices/object.md#invoice_object-next_payment_attempt) attribute shows the scheduled retry time.

## Webhook events 

For both Smart Retries and custom retry schedules, Stripe reattempts the charge according to your specified schedule. Use the `invoice.payment_failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) to receive subscription payment failure events and retry attempt updates.

The [attempt_count](https://docs.stripe.com/api/invoices/object.md#invoice_object-attempt_count) attribute on the `invoice.payment_failed` webhook indicates how many attempts have been made so far. If a failure returns a *hard decline code* (A hard decline code means the issuing bank has rejected the transaction and you can't retry it), we can’t retry invoice payment without a new payment method. Retries continue to be scheduled, and [attempt_count](https://docs.stripe.com/api/invoices/object.md#invoice_object-attempt_count) continues to increment, but retries only execute after detecting a new payment method. Unexecuted retries don’t create a new [Charge](https://docs.stripe.com/api/charges.md).

The [next_payment_attempt](https://docs.stripe.com/api/invoices/object.md#invoice_object-next_payment_attempt) attribute on the invoice indicates the date when Stripe will attempt the next collection. For [automations](https://docs.stripe.com/billing/automations.md) users, [next_payment_attempt](https://docs.stripe.com/api/invoices/object.md#invoice_object-next_payment_attempt) is no longer set in `invoice.payment_failed` webhooks but is set in `invoice.updated` webhooks.

### Hard decline codes 

Stripe can’t automatically retry a payment if the card issuer returns any of these hard decline codes:

- `incorrect_number`
- `lost_card`
- `pickup_card`
- `stolen_card`
- `revocation_of_authorization`
- `revocation_of_all_authorizations`
- `authentication_required`
- `highest_risk_level`
- `transaction_not_allowed`

For these failures, the scheduled retries continue but the payment only executes if you obtain a new payment method.

## Custom retry schedule 

You can also modify the retry schedule with [custom rules](https://dashboard.stripe.com/revenue_recovery/retries). You can configure up to three retries, each with a specific number of days after the previous attempt.

You can use the [invoice.payment_failed](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#invoice-payment-failed-webhook) event to monitor subscription payment failure events and retry attempt updates. After a payment attempt on an invoice, its [next_payment_attempt](https://docs.stripe.com/api.md#invoice_object-next_payment_attempt) value is set using the current subscription settings in your Dashboard.

> When using automations, the [next_payment_attempt](https://docs.stripe.com/api/invoices/object.md#invoice_object-next_payment_attempt) attribute is no longer set in `invoice.payment_failed` webhooks but is set in `invoice.updated` webhooks.

If recovery fails, the subscription transitions according to your settings. The options are:

| Setting | Description |
| --- | --- |
| Cancel the subscription | The subscription changes to `canceled` after the maximum number of days defined in the retry schedule. |
| Mark the subscription as unpaid | The subscription changes to `unpaid` after the maximum number of days defined in the retry schedule. Invoices continue to be generated and stay in a draft state. |
| Leave the subscription past-due | The subscription remains `past_due` after the maximum number of days defined in the retry schedule. Invoices continue to be generated and charge the customer based on retry settings. |
| Pause the subscription | If the subscription is eligible, it changes to `paused`. Stripe doesn’t generate new subscription invoices until the subscription resumes. |

You can pause eligible subscriptions after the first renewal payment failure or after retries are exhausted. To learn about eligibility, retry behavior, billing effects, and resumption, see [Pause subscriptions after payment failure](https://docs.stripe.com/billing/revenue-recovery/smart-retries/pause-on-payment-failure.md).

After the final payment attempt, Stripe makes no further payment attempts. Changing your subscription settings only affects future retries.

## Retry local payment methods 

Stripe can automatically retry failed payments made with local payment methods. Use the **Local payment methods** section for [recurring subscription invoices](https://dashboard.stripe.com/revenue_recovery/retries), [one-off invoices](https://dashboard.stripe.com/settings/billing/invoices/general), or both, to turn on retries.

> If you enable local payment method retries, a payment can still fail. Stripe isn’t responsible for any losses if we don’t retry a payment made with a local payment method.

Local payment method retries use the payment method’s retry configuration, not the general card retry policy. If you haven’t enabled retries for the applicable payment method, Stripe doesn’t retry the payment.

Stripe doesn’t automatically retry failed payments made with some payment methods, such as Cash App Pay and Amazon Pay. For these payment methods, Stripe makes one payment attempt. If that attempt fails, the invoice and subscription immediately move to the outcome you set for when all retries fail. To keep retries available, ask customers to pay with a card or with a payment method in the following table.

For the payment methods listed below, Stripe can retry payments that fail because of insufficient funds. To configure automatic retries for local payment methods, use the corresponding settings in the following table.

| Local payment method | Maximum retries | Maximum retry period | Mandate requirements | [Release phase](https://docs.stripe.com/release-phases.md) |
| --- | --- | --- | --- | --- |
| ACH Direct Debit | 2 | 40 days | [ACH Direct Debit mandates](https://docs.stripe.com/payments/ach-direct-debit.md#mandates) | [General availability](https://docs.stripe.com/payments/ach-direct-debit.md#ach-debit-retries) |
| Canadian pre-authorized debit | 1 | 30 days | [Canadian pre-authorized debit mandates](https://docs.stripe.com/payments/acss-debit.md#mandates) | [General availability](https://docs.stripe.com/payments/acss-debit.md#acss-retries) |
| Australia BECS Direct Debit | 4 | 30 days | [AU BECS Direct Debit mandates](https://docs.stripe.com/payments/au-becs-debit.md#mandates) | [General availability](https://docs.stripe.com/payments/au-becs-debit.md#au-becs-retries) |
| Bacs Direct Debit | 2 | 30 days | [Bacs Direct Debit mandates](https://docs.stripe.com/payments/bacs-debit.md#mandates) | [General availability](https://docs.stripe.com/payments/bacs-debit.md#bacs-retries) |
| New Zealand BECS Direct Debit | 1 | 5 calendar days | [NZ BECS Direct Debit mandates](https://docs.stripe.com/payments/nz-bank-account.md#mandates) | [General availability](https://docs.stripe.com/payments/nz-bank-account.md#nz-becs-retries) |
| SEPA Direct Debit | 2 | 30 days | [SEPA Direct Debit mandates](https://docs.stripe.com/payments/sepa-debit.md) | [General availability](https://docs.stripe.com/payments/sepa-debit.md#sepa-debit-retries) |
| PayTo | 4 | 30 calendar days | [PayTo mandates](https://docs.stripe.com/payments/payto.md#mandates) | [General availability](https://docs.stripe.com/payments/payto.md#payto-retries) |

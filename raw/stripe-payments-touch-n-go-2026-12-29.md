<!-- Source URL: https://docs.stripe.com/payments/touch-n-go -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Touch 'n Go payments

Learn about Touch 'n Go, a payment method in Malaysia.

Touch 'n Go eWallet is a digital wallet in Malaysia that allows customers to make online and in-store payments using their mobile phones. Customers top up their wallet balance and use it to pay for everyday purchases, including food, shopping, and bills.

To pay, customers are redirected to Touch 'n Go to approve the payment, then back to your website.

#### Payment method properties

- **Customer locations**

  Typically Malaysia

- **Presentment currency**

  MYR

- **Payment confirmation**

  Customer-initiated

- **Payment method family**

  Wallet

- **Recurring payments**

  [Yes](https://docs.stripe.com/payments/touch-n-go.md#recurring-payments)

- **Payout timing**

  Standard payout timing applies

- **Connect support**

  Yes

- **Dispute support**

  [No](https://docs.stripe.com/payments/touch-n-go.md#disputes)

- **Manual capture support**

  No

- **Refunds / Partial refunds**

  [Yes / Yes](https://docs.stripe.com/payments/touch-n-go.md#refunds)

#### Business locations

Stripe accounts in the following countries can accept Touch 'n Go payments:

- MY
- US

#### Product support

- Connect
- Checkout
- Payment Links
- Elements
- Subscriptions
- Invoicing

### Use Touch 'n Go for payments in Malaysia.

Enter your email address to join the waitlist. We'll review your application and contact you if you're eligible.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/touch-n-go" \
  -d '{"email": "EMAIL", "preview": "touch_n_go_preview"}'
```

## Payment flow 

Here’s how a Touch 'n Go payment works from the customer’s perspective:

1. The customer selects Touch 'n Go at checkout on your website.
2. The customer is redirected to Touch 'n Go and approves the payment.
3. The customer is redirected back to your website.

## Get started 

To accept Touch 'n Go payments, follow [Accept a Touch 'n Go payment](https://docs.stripe.com/payments/touch-n-go/accept-a-payment.md).

## Recurring payments 

Touch 'n Go supports recurring payments through saved mandates. When a customer sets up a mandate, they authorize you to charge their Touch 'n Go account for future payments. You can then charge the customer *off session* (A payment is described as off-session if it occurs without the direct involvement of the customer, using previously-collected payment information), without a redirect.

Touch 'n Go supports `off_session` for `setup_future_usage` and for the SetupIntent `usage` parameter. It doesn’t support `on_session`, and returns an error if you use it.

To save a payment method while collecting an initial payment, see [Save payment details during a Touch 'n Go payment](https://docs.stripe.com/payments/touch-n-go/save-during-payment.md). To collect a mandate before charging your customer, see [Set up future Touch 'n Go payments](https://docs.stripe.com/payments/touch-n-go/set-up-future-payments.md).

## Transaction limits 

- One-time and recurring payments: 2 MYR to 9,999 MYR. If your account settles in a currency other than MYR, the amount must also convert to at least the [minimum charge amount](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts) for your settlement currency. For example, a business that settles in USD can’t accept less than the MYR equivalent of 0.50 USD.

Custom account limits can change these bounds.

## Refunds 

By default, you can refund all or part of a Touch 'n Go payment up to 365 days after the original payment. If Stripe has set a different refund window for your account, that window applies.

Create refunds from the Dashboard or with the [Refunds API](https://docs.stripe.com/api/refunds.md). Refunds are asynchronous: the Refund starts as `pending`. For accounts receiving `refund.updated` and `refund.failed` events, Stripe sends `refund.updated` when the refund succeeds and `refund.failed` if it fails. If your integration receives legacy refund events, listen for `charge.refund.updated` and check the Refund object’s `status` for `succeeded` or `failed`. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use [Stripe public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting. A failed refund returns the amount to your Stripe balance.

## Disputes 

Customers can’t dispute a Touch 'n Go payment or file a chargeback. Encourage your customers to contact you directly with any concerns about a payment. You can issue a full or partial refund.

## Payment details on the Charge 

For accounts with preview access, the `payment_method_details.touch_n_go` hash on the [Charge](https://docs.stripe.com/api/charges/object.md) includes the following attributes:

| Attribute | Description |
| --- | --- |
| `fingerprint` | A value you can use to check whether two payments used the same Touch 'n Go account. Don’t use a wallet fingerprint as proof of a customer’s identity. |
| `mandate` | The ID of the multi-use mandate generated by the PaymentIntent or SetupIntent. |

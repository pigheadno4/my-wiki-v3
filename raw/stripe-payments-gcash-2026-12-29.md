<!-- Source URL: https://docs.stripe.com/payments/gcash -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# GCash payments

Learn about GCash, a popular mobile wallet in the Philippines.

GCash is a popular mobile wallet in the Philippines. Customers maintain a balance in their GCash wallet and can use it to pay for online purchases.

To pay with GCash, customers follow a redirect to a hosted payment page and then to GCash, where they authenticate and confirm the payment. After confirming, they return to your website.
Payment method family: Wallets
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
### Join the preview for one-time GCash payments

Enter your email address to join the waitlist. We'll review your application and contact you if you're eligible.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/gcash" \
  -d '{"email": "EMAIL", "preview": "lpm_betas_preview"}'
```

## Eligibility and availability 

### Account eligibility
Business location: US
Business model: ✓ B2B, ✓ B2C
Stripe accounts in the following countries can accept GCash payments that settle in a supported currency.

AMER: [Preview] US

Customers in the following countries can use GCash.

APAC: [Preview] PH

### Payment support
Customer location: PH
Presentment currency: PHP
Cross-border payments: Supported
Transaction limits: Minimum amount: 50.00 PHP

Maximum amount: 100,000.00 PHP
## Capabilities 
Recurring payments: ✗ Not supported

Payment authorizations:
  ✗ Extended authorizations
  ✗ Flexible extended authorizations
  ✗ Incremental authorizations
  ✗ Decremental authorizations
  ✗ Reauthorizations

Payment captures:
  ✗ Manual capture
  ✗ Partial capture
  ✗ Multicapture
  ✗ Overcapture

Refunds:
  ✓ Full refunds
  ✓ Partial refunds
  Submission window: 1 year
  Processing time: 5 minutes

Disputes:
  ✗ Full disputes
  ✗ Partial disputes
### Refunds 

GCash requires that you submit a refund within 365 days from the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). This is the maximum the payment method allows. Your return policy determines what you offer customers.

Refunds for GCash payments are asynchronous and take up to 5 minutes to complete. You can’t cancel GCash refunds.

#### Refund process 

GCash refunds are never processed as reversals. GCash handles the refund directly and returns the funds to the customer’s original payment source, which is either their GCash balance or linked payment method. The customer sees the refund reflected in their GCash account or funding source.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe notifies you of the final status through a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting. When a refund succeeds, the [Refund object](https://docs.stripe.com/api/refunds/object.md) status changes to `succeeded`. If the refund fails, the status changes to `failed` and Stripe returns the amount to your Stripe balance. You must refund the customer using another method.

### Disputes 

GCash requires customers to authenticate payments directly with the GCash app, which reduces the risk of fraud and unrecognized transactions. As a result, GCash doesn’t support the standard dispute process—customers can’t file a chargeback, and funds are never withdrawn from your Stripe balance because of a dispute.

If a customer contacts GCash about a payment, they might be directed back to you. You can then issue a full or partial refund.

## Stripe product support 
Checkout UIs:
  ✓ Full page (Recommended)
  ✓ Payment Links
  ✓ Embedded form
  ✓ Payment Element
  ✗ Express Checkout Element
  ✗ Payment Method Messaging Element
  ✗ In-app payments

APIs:
  ✓ Checkout Sessions (Recommended)
  ✓ Payment Intents
  ✗ Payment Intents with setup_future_usage
  ✗ Setup Intents
  ✗ Off-session payments (Private preview)

Billing:
  ✗ Subscriptions
  ✗ Invoicing
  ✗ Customer Portal

Additional products:
  ✗ Managed Payments
  ✗ Radar
  ✗ Terminal
  ✓ Connect
## Customer experience 

#### 1. Select GCash

The customer selects GCash at checkout.

#### 2. Go to the payment page

The customer is redirected to a hosted payment page to start the payment.

#### 3. Authorize in GCash

On desktop, the customer scans the QR code with the GCash app. On mobile, the customer is redirected to the GCash app. The customer has 5 minutes to authenticate and confirm the payment.

#### 4. Return to your website

After confirming, the customer is automatically redirected back to your website and receives a confirmation from GCash.

### Statement descriptors 

GCash payments include a description that appears in the customer’s GCash transaction history. Stripe uses the first available value from the following:

1. The [`statement_descriptor`](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-statement_descriptor) on the payment
2. Your account’s [statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md)
3. Your account’s public business name

For [destination charges](https://docs.stripe.com/connect/destination-charges.md), Stripe uses the connected account’s statement descriptor and business name when you set [`on_behalf_of`](https://docs.stripe.com/connect/destination-charges.md#settlement-merchant). Otherwise, Stripe uses the platform’s.

## Enable GCash 

If you use Stripe front-end products, enable GCash in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure GCash as a payment method](https://docs.stripe.com/payments/gcash/accept-a-payment.md).

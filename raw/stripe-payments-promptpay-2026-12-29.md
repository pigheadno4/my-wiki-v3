<!-- Source URL: https://docs.stripe.com/payments/promptpay -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# PromptPay payments

Learn about PromptPay, a real-time payment method.

PromptPay is a real-time payment method in Thailand. Customers scan a QR code and authorize the payment in an app from a participating bank. Stripe confirms the payment immediately after the customer completes it.
Payment method family: Real-time payments
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
Pricing: https://stripe.com/th/pricing/local-payment-methods#promptpay
## Eligibility and availability 

### Account eligibility
Business location: TH
Business model: ✓ B2B, ✓ B2C
### Interested in accepting PromptPay as a US business?

PromptPay for US-based Stripe accounts is in private preview. Enter your email address to join the waitlist. We'll review your application and contact you if you're eligible.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/promptpay" \
  -d '{"email": "EMAIL", "preview": "boku_promptpay_preview"}'
```

Stripe accounts in the following countries can accept PromptPay payments that settle in a supported currency.

APAC: TH

Customers in the following countries can use PromptPay.

APAC: TH

### Payment support
Customer location: TH
Presentment currency: THB
Cross-border payments: Not supported
Transaction limits: Minimum amount: 10.00 THB

Maximum amount: 999,999.99 THB
### Transaction limits 

The table lists the default transaction limits for businesses in Thailand. Accounts with access to smaller payments can use a lower minimum. For businesses outside Thailand, the default limits are 20 THB to 699,999 THB.

The settlement currency can raise the effective minimum. Customers are also subject to the payment limits of their banking app.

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

Disputes:
  ✗ Full disputes
  ✗ Partial disputes
### Authorization and capture 

PromptPay captures payments automatically and doesn’t support manual capture.

### Refunds 

You can issue full or partial refunds from the [Dashboard](https://dashboard.stripe.com/payments) or with the [Refunds API](https://docs.stripe.com/api/refunds/create.md). How Stripe handles the refund depends on how the customer completed the original payment.

#### Tracking refunds 

For asynchronous refunds, Stripe sends a `refund.updated` or `refund.failed` event. When a refund succeeds, the [Refund object](https://docs.stripe.com/api/refunds/object.md) status changes to `succeeded`. If it fails, the status changes to `failed` and Stripe returns the amount to your Stripe balance.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing these events. If you restrict inbound traffic by IP address, allow [Stripe’s public IP addresses](https://docs.stripe.com/ips.md).

#### Asynchronous refunds 

Stripe processes refunds asynchronously for payments completed through a hosted redirect. See [Tracking refunds](https://docs.stripe.com/payments/promptpay.md#tracking-refunds) for how to confirm the outcome.

#### Bank account refunds 

For payments that use the `promptpay_display_qr_code` next action, Stripe emails the customer at the address provided when you confirmed the PaymentIntent and asks for their bank account number. The customer must provide the account number they paid from, or the refund might fail. Stripe processes the refund after receiving the account information.

### Disputes 

PromptPay doesn’t support the standard dispute process. Customers authenticate payments in their banking app, which reduces the risk of fraud or unrecognized payments. Stripe reviews unusual activity, such as unexpected or repeated payments, and might contact you or take other action.

## Stripe product support 
Checkout UIs:
  ✓ Full page (Recommended)
  ✓ Payment Links
  ✓ Embedded form
  ✓ Payment Element
  ✗ Express Checkout Element
  ✗ Payment Method Messaging Element
  ✓ In-app payments [1]

APIs:
  ✓ Checkout Sessions (Recommended)
  ✓ Payment Intents
  ✗ Payment Intents with setup_future_usage
  ✗ Setup Intents
  ✗ Off-session payments (Private preview)

Billing:
  ✓ Subscriptions [2]
  ✓ Invoicing
  ✗ Customer Portal

Additional products:
  ✗ Managed Payments
  ✗ Radar
  ✗ Terminal
  ✓ Connect

1. Only supports one-time payments.
2. Only supports send_invoice collection method.
### Other payment products 

You can accept PromptPay with [Checkout](https://docs.stripe.com/checkout/quickstart.md) in payment mode or with [Elements](https://docs.stripe.com/payments/quickstart.md). You can also add PromptPay to [Payment Links](https://docs.stripe.com/payment-links.md), [invoices](https://docs.stripe.com/invoicing/no-code-guide.md), and [subscription invoices](https://docs.stripe.com/billing/subscriptions/overview.md) in the Dashboard. For invoices and subscriptions, use the `send_invoice` [collection method](https://docs.stripe.com/api/invoices/object.md#invoice_object-collection_method).

### Recurring payments 

Customers must pay each invoice themselves. PromptPay doesn’t support saving a payment method or automatically charging future payments.

## Customer experience 

#### 1. Choose PromptPay

The customer selects PromptPay at checkout. Stripe displays a QR code.

#### 2. Scan the QR code

The customer scans the QR code in a participating banking app.

#### 3. Authorize the payment

The customer authorizes the payment in their banking app.

#### 4. Receive confirmation

The customer receives confirmation when the payment completes.

### Statement descriptors 

For Thai Stripe accounts, PromptPay doesn’t support custom statement descriptors and ignores the [statement_descriptor](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-statement_descriptor) field. Customers see `STRIPE PAYMENTS (THAILAND) LTD` in their banking app and on their bank statement, along with the payment amount and a unique reference code.

### Repeated payments 

Using the same QR code after a successful payment can result in another debit from the customer’s bank account. If Stripe receives excess funds, it credits your Stripe balance and notifies you. Refund your customer outside Stripe, for example with a check, cash, or store credit.

## Enable PromptPay 

If you use Stripe front-end products, enable PromptPay in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure PromptPay as a payment method](https://docs.stripe.com/payments/promptpay/accept-a-payment.md).

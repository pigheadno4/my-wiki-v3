<!-- Source URL: https://docs.stripe.com/payments/grabpay -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# GrabPay payments

A digital wallet and common payment method in Southeast Asia.

GrabPay is a digital wallet developed by Grab. Customers maintain a balance in their GrabPay wallet. To pay, customers are redirected to GrabPay, authenticate the transaction using a one-time password, and are then redirected back to your website.
Payment method family: Wallets
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
Pricing: https://stripe.com/undefined/pricing/local-payment-methods#grabpay
## Eligibility and availability 

### Account eligibility
Business location: MY, SG
Business model: ✓ B2B, ✓ B2C
### Prohibited and restricted businesses 

GrabPay follows Stripe’s prohibited and restricted business requirements for [Singapore](https://stripe.com/en-sg/restricted-businesses) and [Malaysia](https://stripe.com/en-my/restricted-businesses).

### GrabPay access restrictions 

If your GrabPay access is restricted or disabled, contact [Stripe support](https://support.stripe.com/contact/login) to ask whether the decision can be reviewed and what information, if any, you need to provide.

### Website and policy requirements 

Contact [Stripe support](https://support.stripe.com/contact/login) to ask whether any additional GrabPay-specific website or policy requirements apply to your business.

Stripe accounts in the following countries can accept GrabPay payments that settle in a supported currency.

APAC: MY, SG

Customers in the following countries can use GrabPay.

APAC: MY, SG

### Payment support
Customer location: MY, SG
Presentment currency: MYR, SGD
Cross-border payments: Not supported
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
  Submission window: 90 days
  Processing time: 5 minutes

Disputes:
  ✗ Full disputes
  ✗ Partial disputes
### Refunds 

You have up to 90 days from the original payment to submit a refund using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). This is the maximum the payment method allows—your return policy determines what you offer customers.

Refunds for GrabPay payments are asynchronous and take up to 5 minutes to complete. You can’t cancel GrabPay refunds.

#### Refund process 

GrabPay refunds are never processed as reversals. GrabPay handles the refund directly and returns the funds to the customer’s original payment source, which is either their GrabPay balance or linked payment method. The customer sees the refund reflected in their GrabPay account or funding source.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe sends a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event to notify you of the refund’s final status. Check the [Refund object](https://docs.stripe.com/api/refunds/object.md) status:

- `succeeded`: The refund succeeded.
- `failed`: Stripe returns the refund amount to your Stripe balance. You must refund the customer using another method.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting.

### Disputes 

GrabPay requires customers to authenticate payments directly with the GrabPay app, which reduces the risk of fraud and unrecognized transactions. As a result, GrabPay doesn’t support the standard dispute process—customers can’t file a chargeback, and funds are never withdrawn from your Stripe balance because of a dispute.

If a customer contacts GrabPay about a payment, they might be directed back to you. You can then issue a full or partial refund.

## Stripe product support 
Checkout UIs:
  ✓ Full page (Recommended)
  ✓ Payment Links
  ✓ Embedded form
  ✓ Payment Element
  ✗ Express Checkout Element
  ✗ Payment Method Messaging Element
  ✓ In-app payments

APIs:
  ✓ Checkout Sessions (Recommended)
  ✓ Payment Intents
  ✗ Payment Intents with setup_future_usage
  ✗ Setup Intents
  ✗ Off-session payments (Private preview)

Billing:
  ✗ Subscriptions
  ✓ Invoicing
  ✗ Customer Portal

Additional products:
  ✗ Managed Payments
  ✗ Radar
  ✗ Terminal
  ✓ Connect
## Branding guidelines 

Use the [branding guidelines](https://d37ugbyn3rpeym.cloudfront.net/docs/files/GrabPay_Online_Partners_Brand_Guidelines.pdf) provided by GrabPay when building your checkout page. Assets such as logos and buttons are available for download [as a ZIP file](https://d37ugbyn3rpeym.cloudfront.net/docs/files/GrabPay-Branding-Guidelines-with-Logos-and-Artworks.zip).

## Customer experience 

#### 1. Select GrabPay

The customer selects GrabPay at checkout.

#### 2. Authenticate the payment

On desktop and mobile, the customer is redirected to GrabPay in a browser or webview and authenticates with a one-time password. They must complete authentication within 15 minutes of inactivity; three incorrect one-time password attempts fail authentication.

#### 3. Complete the payment

The customer returns to the website or app through the configured return URL, URL scheme, or universal link, where the integration displays the PaymentIntent success or failure result.

### Transaction identifiers 

Stripe sends GrabPay a descriptor constructed from the merchant descriptor and payment descriptor. When both are present, Stripe sends `<merchant descriptor> - <payment descriptor>`. When neither is present, Stripe sends `STRIPE`. GrabPay doesn’t guarantee how this descriptor appears to the customer.

For [direct charges](https://docs.stripe.com/connect/direct-charges.md), the merchant statement descriptor comes from the connected account. For [destination charges](https://docs.stripe.com/connect/destination-charges.md) without `on_behalf_of`, it comes from the platform. When you specify `on_behalf_of` for a destination charge, it comes from the connected account. Learn more about [statement descriptors for connected accounts](https://docs.stripe.com/connect/statement-descriptors.md). Charge and PaymentIntent IDs are separate Stripe identifiers and aren’t the GrabPay transaction identifier.

To retrieve the GrabPay transaction identifier from a PaymentIntent, expand or retrieve its latest Charge and read `latest_charge.payment_method_details.grabpay.transaction_id`.

## Enable GrabPay 

If you use Stripe front-end products, enable GrabPay in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure GrabPay as a payment method](https://docs.stripe.com/payments/grabpay/accept-a-payment.md).

Check out the GrabPay [sample on GitHub](https://github.com/stripe-samples/accept-a-payment).

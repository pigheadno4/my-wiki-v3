<!-- Source URL: https://docs.stripe.com/payments/momo -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# MoMo payments

Learn about MoMo, a digital wallet payment method in Vietnam.

MoMo is a digital wallet in Vietnam that allows customers to make online and in-store payments using their mobile phones. Customers can top up their wallet balance from a linked bank account and use it to pay for everyday purchases, including food, shopping, and bills.
Payment method family: Wallets
Single-use or reusable: Reusable
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
### Interested in using MoMo for one-time and recurring payments in Vietnam?

Enter your email address to join the waitlist. We'll review your application and contact you if you're eligible.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/momo" \
  -d '{"email": "EMAIL", "preview": "momo_preview"}'
```

## Eligibility and availability 

### Account eligibility
Business location: US
Business model: ✓ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
Review the list of *merchant category codes* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) that are prohibited or restricted for MoMo.

- **Prohibited**: You can’t use this payment method with these MCCs.
- **Restricted**: You might be able to use this payment method with these MCCs, but you must provide additional information when you create the account.

| MCC | Description | Type |
| --- | --- | --- |
| 3429 | Description unavailable | Restricted |
| 4816 | Computer Network Services | Restricted |
| 4829 | Money Orders - Wire Transfers | Restricted |
| 5122 | Drugs, Drug Proprietaries, and Druggist Sundries | Restricted |
| 5169 | Chemicals and Allied Products (Not Elsewhere Classified) | Prohibited |
| 5815 | Digital Goods Media – Books, Movies, Music | Restricted |
| 5816 | Digital Goods – Games | Restricted |
| 5912 | Drug Stores and Pharmacies | Restricted |
| 5960 | Direct Marketing - Insurance Services | Restricted |
| 5962 | Direct Marketing - Travel | Restricted |
| 5966 | Direct Marketing - Outbound Telemarketing | Restricted |
| 5967 | Adult Content and Services | Prohibited |
| 5968 | Direct Marketing - Subscription | Restricted |
| 5993 | Cigar Stores and Stands | Prohibited |
| 5999 | Miscellaneous Specialty Retail | Prohibited |
| 6010 | Manual Cash Disburse | Restricted |
| 6011 | Financial Service | Restricted |
| 6012 | Financial Institutions | Restricted |
| 6051 | Cryptocurrency exchanges and wallets | Restricted |
| 6211 | Security Brokers and Dealers | Restricted |
| 6300 | Insurance Underwriting, Premiums | Restricted |
| 6381 | Description unavailable | Restricted |
| 6540 | Non-FI, Stored Value Card Purchase and Load | Restricted |
| 7273 | Dating and Escort Services | Prohibited |
| 7800 | Government-Owned Lotteries (US Region only) | Restricted |
| 7801 | Government Licensed On-line Casinos (On-Line Gambling) | Prohibited |
| 7802 | Government-Licensed Horse and Dog Racing | Prohibited |
| 7841 | Video Tape Rental Stores | Prohibited |
| 7994 | Video Game Arcades | Restricted |
| 7995 | Betting and Casino Gambling | Prohibited |
| 7999 | Miscellaneous Recreation Services | Prohibited |
| 8099 | Medical Services | Prohibited |
| 9406 | Government-Owned Lotteries (Non-US region) | Prohibited |

Stripe accounts in the following countries can accept MoMo payments that settle in a supported currency.

AMER: [Preview] US

Customers in the following countries can use MoMo.

APAC: [Preview] VN

### Payment support
Customer location: VN
Presentment currency: VND
Cross-border payments: Supported
Transaction limits: Minimum amount: 15,000 VND

Maximum amount: 12,000,000 VND
## Capabilities 
Recurring payments: ✓ Supported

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
### Decline codes 

When a MoMo payment fails, the PaymentIntent’s `last_payment_error.decline_code` indicates why.

| Decline code | Description | What to do |
| --- | --- | --- |
| `processing_error` | MoMo couldn’t collect funds from the customer’s funding source. | Ask the customer to try again later or use a different payment method. |
| `compliance_violation` | The customer’s MoMo account doesn’t pass MoMo’s compliance checks. | Ask the customer to contact MoMo or use a different payment method. |
| `not_permitted` | Restrictions the customer set on their MoMo account prevent the payment. | Ask the customer to review their MoMo account settings or use a different payment method. |
| `invalid_billing_agreement` | The customer revoked the MoMo authorization for future payments in the MoMo app. | Ask the customer to set up MoMo again. |

### Refunds 

MoMo requires that you submit a refund within 365 days from the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). This is the maximum the payment method allows. Your return policy determines what you offer customers.

Refunds for MoMo payments are asynchronous and take up to 5 minutes to complete. You can’t cancel MoMo refunds.

#### Refund process 

MoMo refunds are never processed as reversals. MoMo handles the refund directly and returns the funds to the customer’s original payment source, which is either their MoMo balance or linked payment method. The customer sees the refund reflected in their MoMo account or funding source.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe sends a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event to notify you of the refund’s final status. Check the [Refund object](https://docs.stripe.com/api/refunds/object.md) status:

- `succeeded`: The refund succeeded.
- `failed`: Stripe returns the refund amount to your Stripe balance. You must refund the customer using another method.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting.

### Disputes 

MoMo requires customers to authenticate payments directly with the MoMo app, which reduces the risk of fraud and unrecognized transactions. As a result, MoMo doesn’t support the standard dispute process—customers can’t file a chargeback, and funds are never withdrawn from your Stripe balance because of a dispute.

If a customer contacts MoMo about a payment, they might be directed back to you. You can then issue a full or partial refund.

### Mandates 

MoMo recurring payments use a multi-use mandate that authorizes you to charge the customer’s MoMo wallet for future off-session payments without redirecting them each time. The mandate remains active until it’s revoked.

#### What customers authorize 

The customer authorizes you to save their MoMo wallet and initiate future off-session payments.

#### Collect mandates 

Create a PaymentIntent with `setup_future_usage=off_session` or a SetupIntent. Stripe redirects the customer to a hosted page where they authorize future payments in the MoMo app. If you confirm on your server, provide `mandate_data` with the customer’s online acceptance details. After authorization, Stripe creates a multi-use Mandate and attaches a reusable MoMo PaymentMethod to the Customer. See [Save payment details during a MoMo payment](https://docs.stripe.com/payments/momo/save-during-payment.md).

#### Manage mandates 

Use the [Mandate API](https://docs.stripe.com/api/mandates/retrieve.md) to retrieve a MoMo Mandate. The Mandate ID is available on the Charge in `payment_method_details.momo.mandate`. Reuse the saved PaymentMethod for future off-session payments.

#### Cancel mandates 

To revoke the authorization, [detach the saved PaymentMethod](https://docs.stripe.com/api/payment_methods/detach.md). Stripe then sends a [mandate.updated](https://docs.stripe.com/api/events/types.md#event_types-mandate.updated) event, and the Mandate becomes inactive. Customers can also revoke the authorization in the MoMo app. Stripe isn’t notified when this happens, so the Mandate remains `active` in Stripe. Future off-session payments that use it fail, and the PaymentIntent’s `last_payment_error.decline_code` is `invalid_billing_agreement`. When this happens, ask the customer to set up MoMo again.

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
  ✓ Payment Intents with setup_future_usage
  ✓ Setup Intents
  ✓ Off-session payments (Private preview)

Billing:
  ✓ Subscriptions
  ✓ Invoicing
  ✓ Customer Portal

Additional products:
  ✗ Managed Payments
  ✓ Radar
  ✗ Terminal
  ✓ Connect
## Payment details on the Charge 

For accounts with preview access, the `payment_method_details.momo` hash on the [Charge](https://docs.stripe.com/api/charges/object.md) includes the following attributes:

| Attribute | Description |
| --- | --- |
| `fingerprint` | A value you can use to check whether two payments used the same MoMo account. Don’t use a wallet fingerprint as proof of a customer’s identity. |
| `mandate` | The ID of the multi-use mandate created by, or used to make, this payment. |

## Customer experience 

#### 1. Select MoMo

The customer selects MoMo at checkout.

#### 2. Open MoMo

The customer is redirected to a hosted authorization page. On mobile, the page opens the MoMo app. On desktop, the page displays a QR code that the customer scans with the MoMo app.

#### 3. Authorize the payment

The customer has 10 minutes to authenticate and confirm the payment in the MoMo app.

#### 4. Complete the payment

Stripe immediately reports the final result, and the customer receives a MoMo notification confirming the transaction. On mobile, the customer automatically returns to your website. On desktop, the hosted page redirects the customer to your website.

### Statement descriptors 

MoMo payments appear in the customer’s MoMo transaction history with a descriptor. Stripe uses the first available value:

1. The payment’s [statement_descriptor](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-statement_descriptor). If you use [Checkout](https://docs.stripe.com/payments/checkout.md) or [Payment Links](https://docs.stripe.com/payment-links.md), set `payment_intent_data.statement_descriptor`.
2. Your account’s [statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md).
3. Your business name.

For Connect payments, the descriptor and business name come from the account in `on_behalf_of` if you set it. Otherwise, they come from the account that creates the charge. Learn more about [statement descriptors for connected accounts](https://docs.stripe.com/connect/statement-descriptors.md).

## Enable MoMo 

If you use Stripe front-end products, enable MoMo in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure MoMo as a payment method](https://docs.stripe.com/payments/momo/accept-a-payment.md).

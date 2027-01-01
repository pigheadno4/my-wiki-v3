<!-- Source URL: https://docs.stripe.com/payments/bizum -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Bizum payments

Learn about Bizum, a real-time payment method in Spain.

Bizum is a real-time payment system in Spain. When making a payment with Bizum, the buyer enters the phone number they’ve registered with Bizum and authenticates and approves the payment in their bank’s app directly.
Payment method family: Real-time payments
Single-use or reusable: Single-use
Payment method activation: Approval required
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
Pricing: https://stripe.com/es-es/pricing/local-payment-methods#bizum
## Eligibility and availability 

### Account eligibility
Business location: AT, AU, BE, CA, CH, CZ, DE, DK, ES, FI, FR, GB, GR, HU, IE, IT, LT, LU, NL, NO, PL, PT, RO, SE, SG, SI, SK, US
Business model: ✗ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
### Additional requirements 

Make sure you comply with the following Bizum requirements *before* requesting access to Bizum as a payment method in the [Dashboard](https://dashboard.stripe.com/settings/payment_methods) or through the [capabilities API](https://docs.stripe.com/api/capabilities.md).

- **Companies**: Provide a valid tax identification number for your country using the [`company.tax_id`](https://docs.stripe.com/api/accounts/object.md#account_object-company-tax_id) field. Alternatively, you can provide a VAT ID using the [`company.vat_id`](https://docs.stripe.com/api/accounts/object.md#account_object-company-vat_id) field.
- **Individuals and sole proprietors**: Provide a valid personal identification number using the [`individual.id_number`](https://docs.stripe.com/api/persons/object.md#person_object-id_number) field.
  - **Spain**: Provide your [DNI](https://sede.policia.gob.es/dni-y-pasaporte/) (Documento Nacional de Identidad) or [NIE](https://sede.policia.gob.es/dni-y-pasaporte/) (Número de Identificación de Extranjero) if you are a foreign resident.
  - **Other supported countries**: Provide the standard personal identification number for your country.

You must also set the [`business_type`](https://docs.stripe.com/api/accounts/object.md#account_object-business_type) on your account.

If you use the Dashboard, you can provide these details in your [tax settings](https://dashboard.stripe.com/settings/taxation). After you request the Bizum capability, any outstanding requirements appear in your account status with a link to the relevant settings page.

> Bizum requires upfront onboarding approval before you can accept payments, and approval usually takes a few seconds but can take longer in rare cases. The Bizum payments capability stays in a `pending` state until compliance with Bizum onboarding requirements is verified. Contact [Stripe support](https://support.stripe.com/contact) if you’re unsure about your Bizum payments capability status.

Your account might be reviewed after activation to confirm eligibility. In addition to meeting the criteria above, you must also provide a website that meets the following requirements in addition to the [Stripe account activation requirements](https://support.stripe.com/questions/business-website-for-account-activation-faq):

- Must display the business registration number.

You can contact [Stripe support](https://support.stripe.com/) to appeal any Bizum capability restrictions.

Review the list of *merchant category codes* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) that are prohibited or restricted for Bizum.

- **Prohibited**: You can’t use this payment method with these MCCs.
- **Restricted**: You might be able to use this payment method with these MCCs, but you must provide additional information when you create the account.

| MCC | Description | Type |
| --- | --- | --- |
| 4829 | Money Orders - Wire Transfers | Prohibited |
| 5094 | Precious Stones and Metals, Watches and Jewelry | Prohibited |
| 5944 | Jewelry Stores, Watches, Clocks, and Silverware Stores | Prohibited |
| 5971 | Art Dealers and Galleries | Prohibited |
| 6012 | Financial Institutions | Prohibited |
| 6051 | Cryptocurrency exchanges and wallets | Prohibited |
| 6211 | Security Brokers and Dealers | Prohibited |
| 6540 | Non-FI, Stored Value Card Purchase and Load | Prohibited |
| 7012 | Timeshares | Prohibited |
| 7631 | Watch and Jewelry Repair | Prohibited |
| 7800 | Government-Owned Lotteries (US Region only) | Prohibited |
| 7801 | Government Licensed On-line Casinos (On-Line Gambling) | Prohibited |
| 7802 | Government-Licensed Horse and Dog Racing | Prohibited |
| 7995 | Betting and Casino Gambling | Prohibited |
| 8398 | Charitable and Social Service Organizations - Fundraising | Prohibited |
| 8651 | Political Organizations | Prohibited |
| 8661 | Religious Organizations | Prohibited |
| 9223 | Bail and Bond Payments | Prohibited |
| 9311 | Tax Payments - Government Agencies | Prohibited |

Stripe accounts in the following countries can accept Bizum payments that settle in a supported currency.

AMER: CA, US

EMEA: AT, BE, CH, CZ, DE, DK, ES, FI, FR, GB, GR, HU, IE, IT, LT, LU, NL, NO, PL, PT, RO, SE, SI, SK

APAC: AU, SG

Customers in the following countries can use Bizum.

EMEA: ES

### Payment support
Customer location: ES
Presentment currency: EUR
Cross-border payments: Supported
Transaction limits: Minimum amount: 0.50 EUR

Maximum amount: 5,000.00 EUR
Bizum supports cross-border payments from Spanish buyers to businesses in supported countries outside Spain.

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
  Submission window: 395 days
  Processing time: 5 minutes

Disputes:
  ✓ Full disputes
  ✓ Partial disputes
  Submission window: 120 days
### Refunds 

Bizum requires that you submit a refund within 395 days from the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). This is the maximum the payment method allows. Your return policy determines what you offer customers.

Refunds for Bizum payments are asynchronous and take up to 5 minutes to complete. You can’t cancel Bizum refunds.

#### Refund process 

Bizum returns the refund directly to the bank account linked to the buyer’s Bizum phone number.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe notifies you of the final status through a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting. When a refund succeeds, the [Refund object](https://docs.stripe.com/api/refunds/object.md) status changes to `succeeded`. If the refund fails, the status changes to `failed` and Stripe returns the amount to your Stripe balance. You must refund the customer using another method.

### Disputes 

Customers have up to 120 calendar days from the date of purchase to file Bizum disputes. Bizum payments can be disputed more than once. Each dispute is treated as an independent object, must be handled separately, and counts individually toward your dispute metrics.

#### Dispute process 

1. **Dispute opened**: The buyer’s bank reviews the case submitted by the buyer and opens a dispute on Bizum. Stripe withholds the disputed amount from your balance when notified of the dispute. You have 40 calendar days to submit evidence.
2. **Decision**: A final decision is issued within 90 calendar days of evidence submission.

#### Dispute notifications 

When Bizum disputes are opened, Stripe notifies you through:

- Email
- The [Stripe Dashboard](https://dashboard.stripe.com/disputes)
- A [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) event

The dispute reason is available in the Dashboard and in the `reason` field of the [Dispute object](https://docs.stripe.com/api/disputes/object.md). The evidence submission deadline is available in the Dashboard and in the `evidence_details.due_by` field of the Dispute object.

#### Responding to disputes 

You have 40 calendar days from dispute creation to submit evidence.

We request that you upload compelling evidence proving that you fulfilled the purchase order [using the Stripe Dashboard](https://docs.stripe.com/disputes/responding.md). This evidence can include the:

- Tracking ID
- Shipping date
- Record of purchase for intangible goods, such as IP address or email receipt
- Record of purchase for services or physical goods, such as phone number or proof of receipt
- Record of refund (for purchases you’ve already refunded)

You can submit evidence and manage Bizum disputes in the [Dashboard](https://dashboard.stripe.com/disputes) or programmatically using the [Disputes API](https://docs.stripe.com/api/disputes/update.md). In the Dashboard, on the **Needs Response** tab, click the disputed payment, then click **Counter dispute** to submit your evidence, or **Accept dispute** to accept the loss. To submit evidence through the API, upload supporting files using the [Files API](https://docs.stripe.com/api/files/create.md) and include the returned file IDs when you update the [Dispute Evidence object](https://docs.stripe.com/api/disputes/update.md).

#### Dispute outcomes 

If the dispute is resolved in your favor, Stripe returns the disputed amount to your Stripe balance.

If the dispute is resolved in the customer’s favor, the balance charge becomes permanent.

You can submit evidence only once for a Bizum dispute. Make sure to gather all necessary evidence before submitting because you can’t supplement it afterward.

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
  ✗ Invoicing
  ✗ Customer Portal

Additional products:
  ✗ Managed Payments
  ✓ Radar
  ✗ Terminal
  ✓ Connect
## Customer experience 

#### 1. Enter phone number

The buyer selects Bizum and enters the phone number registered with Bizum.

#### 2. Approve payment

The buyer receives a notification in their banking app and has 4 minutes to approve the payment.

#### 3. Complete payment

You receive immediate confirmation of the payment. On desktop, the merchant checkout page remains open throughout. On mobile, the buyer returns to the merchant page manually because Bizum doesn't automatically redirect them.

### Transaction identifiers 

The bank-statement format for Bizum payments varies by bank, but the configured statement descriptor is usually visible to the buyer.

Set [PaymentIntent.statement_descriptor](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-statement_descriptor) to customize the statement descriptor for a payment. If you don’t set a statement descriptor on the PaymentIntent, Stripe uses your account’s [statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md). For Connect payments, the [charge type](https://docs.stripe.com/connect/charges.md) determines whether Stripe uses the platform’s or connected account’s descriptor.

To retrieve the Bizum transaction ID, retrieve the [Charge](https://docs.stripe.com/api/charges/retrieve.md) referenced by [PaymentIntent.latest_charge](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-latest_charge) and read `payment_method_details.bizum.transaction_id` on the Charge.

## Enable Bizum 

If you use Stripe front-end products, enable Bizum in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure Bizum as a payment method](https://docs.stripe.com/payments/bizum/accept-a-payment.md).

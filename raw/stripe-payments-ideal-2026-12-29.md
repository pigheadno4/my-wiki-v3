<!-- Source URL: https://docs.stripe.com/payments/ideal -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# iDEAL | Wero payments

Learn about iDEAL | Wero, a common payment method in the Netherlands.

iDEAL | Wero (formerly iDEAL) is a Netherlands-based payment method that lets customers complete online transactions using their bank credentials. All major Dutch banks participate in Currence, the organization that operates iDEAL | Wero.
Payment method family: Bank redirects
Single-use or reusable: Reusable
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
Pricing: https://stripe.com/en-us/pricing/local-payment-methods#ideal-wero
[SEPA Direct Debit](https://docs.stripe.com/payments/sepa-debit.md) is used for [future payments](https://docs.stripe.com/payments/ideal/set-up-payment.md) with iDEAL | Wero. The SEPA Direct Debit `PaymentMethod` is created using the buyer’s bank account details coming from iDEAL | Wero.

Also be aware of an upcoming change to iDEAL branding.

> #### iDEAL to Wero migration
> 
> Wero [acquired iDEAL](https://ideal.nl/en/epi-successfully-completes-acquisition-of-ideal-and-payconiq-international). If you use iDEAL, you must:
> 
> - Rebrand your integration in the first quarter of 2026 to iDEAL | Wero.
> - Switch to [Wero](https://docs.stripe.com/payments/wero.md) in the course of 2026 and 2027 to continue accepting [bank redirects](https://docs.stripe.com/payments/bank-redirects.md) payments from customers in the Netherlands.
> 
> Read how to [migrate from iDEAL to Wero](https://support.stripe.com/questions/ideal-to-wero-migration).

## Eligibility and availability 

### Account eligibility
Business location: AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HK, HR, HU, IE, IT, JP, LI, LT, LU, LV, MT, MX, NL, NO, NZ, PL, PT, RO, SE, SG, SI, SK, US
Business model: ✓ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
### Prohibited and restricted business categories 

In addition to the industry and business categories listed in [Prohibited and restricted businesses](https://stripe.com/restricted-businesses), the following categories are prohibited or restricted from using iDEAL | Wero:

- Adult content, entertainment, and sex-related products and services
- Cannabis businesses, excluding cannabidiol (CBD)
- Non-fungible tokens (NFTs)
- Payment facilitators that process payments for sub-merchants
- Peer-to-peer money transfers
- Contracts for difference (CFDs)
- Weapons and firearms
- Donation-based crowdfunding
- Creator economy and live-streaming businesses
- Open-loop gaming
- Traders in precious metals or minerals
- Any business whose activities are prohibited by applicable law or regulation, including terrorist financing, human trafficking, illegal narcotics dealing, and shell banks

Your account might be reviewed after activation to confirm eligibility. In addition to meeting the criteria above, you must also provide a website that meets the following requirements in addition to the [Stripe account activation requirements](https://support.stripe.com/questions/business-website-for-account-activation-faq):

- If you're based in the Netherlands, your website must display your KvK (Chamber of Commerce) registration number. If you aren't based in the Netherlands, your website must display your registration number with the equivalent local official body.
- Must disclose if operating as a drop-shipping business.
- Must not engage in deceptive marketing or business practices.
- Provide at least 2 of the following:
  - Must clearly display a contact email address.
  - Must clearly display a contact phone number.
  - Must display a support website URL.
  - Must display a support postal or mailing address.

You can contact [Stripe support](https://support.stripe.com/) to appeal any iDEAL | Wero capability restrictions.

Stripe accounts in the following countries can accept iDEAL | Wero payments that settle in a supported currency.

AMER: CA, MX, US

EMEA: AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK

APAC: AU, HK, JP, NZ, SG

Customers in the following countries can use iDEAL | Wero.

EMEA: NL

### Payment support
Customer location: NL
Presentment currency: EUR
Cross-border payments: Supported
Transaction limits: Minimum amount: 0.01 EUR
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
  Submission window: 180 days
  Processing time: 7 days

Disputes:
  ✗ Full disputes
  ✗ Partial disputes
### Refunds 

You can issue full, partial, and multiple refunds for an iDEAL | Wero payment within 180 days of the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md), subject to the payment’s remaining refundable amount. Refunds can remain pending for up to 7 days. After 7 days, if Stripe receives no failure signal, the refund is considered successful. You can’t cancel an iDEAL | Wero refund after submitting it.

#### Refund process 

iDEAL | Wero refunds are always processed as a separate credit to the customer’s bank account. Unlike card payments, they’re never issued as a reversal. The refund isn’t explicitly labeled as a refund on the customer’s bank statement. Instead, it appears as a credit referencing the original payment’s statement descriptor. We recommend notifying your customer when you issue a refund so they can identify the incoming credit.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe sends a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event to notify you of the refund’s final status. Check the [Refund object](https://docs.stripe.com/api/refunds/object.md) status:

- `succeeded`: The refund succeeded.
- `failed`: Stripe returns the refund amount to your Stripe balance. You must refund the customer using another method.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting.

### Disputes 

iDEAL | Wero requires customers to authenticate payments directly with their bank, which reduces the risk of fraud and unrecognized transactions. As a result, iDEAL | Wero doesn’t support the standard dispute process—customers can’t file a chargeback through their bank, and funds are never withdrawn from your Stripe balance because of a dispute.

If a customer contacts their bank about a payment made with iDEAL | Wero, the bank directs them back to you. You can then issue a full or partial refund.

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
  ✓ Payment Intents with setup_future_usage
  ✓ Setup Intents
  ✓ Off-session payments (Private preview)

Billing:
  ✓ Subscriptions
  ✓ Invoicing
  ✗ Customer Portal

Additional products:
  ✗ Managed Payments
  ✓ Radar
  ✗ Terminal
  ✓ Connect
Off-session and subscription payments use the reusable SEPA Direct Debit PaymentMethod generated after iDEAL | Wero authentication; iDEAL | Wero doesn’t natively debit customers off-session.

### Recurring payments 

To save iDEAL | Wero details for future off-session or subscription payments, use iDEAL | Wero authentication to create a reusable SEPA Direct Debit PaymentMethod. See [Save iDEAL | Wero details for future payments](https://docs.stripe.com/payments/ideal/set-up-payment.md).

## Customer experience 

#### 1. Select iDEAL | Wero

The customer selects iDEAL | Wero on the merchant's checkout page and is redirected to iDEAL.

#### 2. Choose an authorization method

The customer can scan a QR code using their banking app, or select their bank and get redirected to their bank's app or website.

#### 3. Authorize the payment

The customer authenticates with their bank and authorizes the payment. The exact authentication experience depends on the bank.

#### 4. Return to checkout

After authorization, the customer is automatically returned to the merchant's checkout page, where the final payment result is displayed. Stripe immediately confirms whether the payment succeeded or failed.

### Statement descriptors 

Stripe sends a transaction description of up to 35 characters with each iDEAL | Wero payment. To customize this description, provide a [statement_descriptor](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-statement_descriptor) of up to 22 characters when you create the `PaymentIntent`. If you don’t provide one, Stripe uses the settlement merchant’s account-level statement descriptor or business name. The exact appearance on the customer’s bank statement can vary by bank.

Learn more about [statement descriptors](https://docs.stripe.com/get-started/account/statement-descriptors.md). For Connect payments, your charge configuration determines the settlement merchant whose descriptor is used. See [statement descriptors for connected accounts](https://docs.stripe.com/connect/statement-descriptors.md).

After a successful payment, you can find the iDEAL transaction ID in `payment_method_details.ideal.transaction_id` on the corresponding [Charge](https://docs.stripe.com/api/charges/object.md), Payment Attempt Record, or Payment Record.

## Enable iDEAL | Wero 

If you use Stripe front-end products, enable iDEAL | Wero in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure iDEAL | Wero as a payment method](https://docs.stripe.com/payments/ideal/accept-a-payment.md).

For Connect payments, the connected account’s name must identify its actual business, not the platform. Customers see this business name during iDEAL | Wero authorization. This is required for regulatory compliance and customer trust.

Explore the iDEAL | Wero [sample integration on GitHub](https://github.com/stripe-samples/accept-a-payment).

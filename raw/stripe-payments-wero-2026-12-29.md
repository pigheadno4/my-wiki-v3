<!-- Source URL: https://docs.stripe.com/payments/wero -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Wero payments

Learn about Wero, a pan-European payment method.

Wero is a pan-European payment method that lets customers make secure payments from their bank account. Customers authorize payments using the Wero app or a Wero-enabled banking app.
Payment method family: Real-time payments
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
## Eligibility and availability 

### Account eligibility
Business location: AT, BE, BG, CY, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IE, IS, IT, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK
Business model: ✗ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
### Unsupported businesses

In addition to the industry and business categories listed in [Prohibited and restricted businesses](https://stripe.com/restricted-businesses), Wero prohibits the following categories:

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

Stripe accounts in the following countries can accept Wero payments that settle in a supported currency.

EMEA: [Preview] AT, [Preview] BE, [Preview] BG, [Preview] CY, [Preview] CZ, [Preview] DE, [Preview] DK, [Preview] EE, [Preview] ES, [Preview] FI, [Preview] FR, [Preview] GR, [Preview] HR, [Preview] HU, [Preview] IE, [Preview] IS, [Preview] IT, [Preview] LI, [Preview] LT, [Preview] LU, [Preview] LV, [Preview] MT, [Preview] NL, [Preview] NO, [Preview] PL, [Preview] PT, [Preview] RO, [Preview] SE, [Preview] SI, [Preview] SK

Customers in the following countries can use Wero.

EMEA: BE, DE, FR, LU, NL

### Payment support
Customer location: BE, DE, FR, LU, NL
Presentment currency: EUR
Cross-border payments: Supported
Transaction limits: Minimum amount: 0.50 EUR

Maximum amount: 100,000.00 EUR
## Capabilities 
Recurring payments: ✗ Not supported

Payment authorizations:
  ✗ Extended authorizations
  ✗ Flexible extended authorizations
  ✗ Incremental authorizations
  ✗ Decremental authorizations
  ✗ Reauthorizations

Payment captures:
  ✓ Manual capture
  ✓ Partial capture
  ✗ Multicapture
  ✗ Overcapture

Refunds:
  ✓ Full refunds
  ✓ Partial refunds
  Submission window: 2 years
  Processing time: Typically within 10 seconds

Disputes:
  ✓ Full disputes
  ✓ Partial disputes
### Refunds 

You can refund Wero payments for up to 730 days after the original payment. Wero supports full, partial, and multiple refunds up to the original refundable amount. Wero processes refunds in real time, and customers typically see the funds within 10 seconds after Stripe processes the refund. You can’t cancel a Wero refund after submitting it.

#### Refund process 

Wero returns the funds to the same customer and bank used for the payment, but not necessarily to the same bank account.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe notifies you of the final status through a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting. When a refund succeeds, the [Refund object](https://docs.stripe.com/api/refunds/object.md) status changes to `succeeded`. If the refund fails, the status changes to `failed` and Stripe returns the amount to your Stripe balance. You must refund the customer using another method.

### Disputes 

Wero payments can be disputed more than once. Each dispute is treated as an independent object, must be handled separately, and counts individually toward your dispute metrics.

#### Dispute process 

Wero disputes are available for payments from supported Wero banks, and availability can vary by the customer’s bank. Wero disputes begin as [inquiries](https://docs.stripe.com/disputes/how-disputes-work.md#inquiries). Customers can open a standard inquiry within 120 calendar days of the Wero transaction date. For certain business categories and purchase or refund complaints covered by Wero’s scheme rules, customers can open an inquiry within 120 days of delivery, up to 540 days after the original payment.

You have 7 days to respond to the customer’s request, and the customer has 7 days to respond to you. You and the customer can discuss a resolution for up to 30 days. If you agree to issue a refund or resend goods, you have 7 days to fulfill the solution. When escalation becomes available, the customer has 14 calendar days to request a formal chargeback.

The customer’s bank has 30 calendar days to approve or reject the chargeback request. If it approves the request, Stripe withholds the disputed amount and a dispute fee. You then have 20 calendar days to respond through Stripe.

#### Dispute notifications 

When Wero disputes are opened, Stripe notifies you through:

- Email
- The [Stripe Dashboard](https://dashboard.stripe.com/disputes)
- A [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) event

The dispute reason is available in the Dashboard and in the `reason` field of the [Dispute object](https://docs.stripe.com/api/disputes/object.md). The evidence submission deadline is available in the Dashboard and in the `evidence_details.due_by` field of the Dispute object.

#### Responding to disputes 

Stripe notifies you when a response is required. You can submit one set of evidence during the inquiry stage and another set during the formal chargeback stage. Gather all relevant evidence before each submission because you can’t supplement that stage’s evidence afterward.

Submit and manage evidence in the [Dashboard](https://dashboard.stripe.com/disputes) or through the [Disputes API](https://docs.stripe.com/api/disputes/update.md). Evidence can include proof of delivery, purchase records, customer communications, and records of any refund already issued.

#### Dispute outcomes 

If the dispute is resolved in your favor, Stripe returns the disputed amount to your Stripe balance. If it’s resolved in the customer’s favor, the balance charge becomes permanent. Stripe charges a dispute fee for all disputes that have escalated to a chargeback, regardless of the final outcome.

You can’t appeal a lost Wero dispute or proceed through arbitration.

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
  ✓ Radar
  ✗ Terminal
  ✓ Connect
## Customer experience 

#### 1. Select Wero

The customer selects Wero at checkout. Stripe redirects them to Wero's authentication page.

#### 2. Authorize the payment

On desktop, the customer scans the displayed QR code using the Wero app or a Wero-enabled banking app while the browser waits. On mobile, the customer selects one of these apps and is redirected to it to authorize the payment.

#### 3. Complete the payment

After authorization, Wero confirms the payment immediately and the customer returns to your site, which displays the payment result.

### Statement descriptors 

A Wero payment appears on the customer’s bank statement with an originator reference and EPI capture ID followed by your statement descriptor. EPI might also append the beneficiary’s IBAN. Some banking apps truncate the displayed statement text, so your descriptor might not be visible to the customer.

You can set a 5–22 character descriptor for each payment using [`PaymentIntent.statement_descriptor`](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-statement_descriptor). If you don’t provide one, Stripe uses your account-level statement descriptor. For Payment Links created through the API, use [`payment_intent_data.statement_descriptor`](https://docs.stripe.com/api/payment-link/create.md#create_payment_link-payment_intent_data-statement_descriptor).

For Connect payments, see [Statement descriptors for connected accounts](https://docs.stripe.com/connect/statement-descriptors.md).

## Enable Wero 

If you use Stripe front-end products, enable Wero in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure Wero as a payment method](https://docs.stripe.com/payments/wero/accept-a-payment.md).

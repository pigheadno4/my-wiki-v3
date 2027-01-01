<!-- Source URL: https://docs.stripe.com/payments/nz-bank-account -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# New Zealand BECS Direct Debit payments

Learn how to accept New Zealand BECS Direct Debit payments.

Stripe users in New Zealand can accept New Zealand BECS Direct Debit payments directly from customers with a New Zealand bank account.

You must collect the customer’s bank account information and a mandate authorizing them to debit the account. Stripe can collect this information and mandate on behalf of your business.
Payment method family: Bank debits
Single-use or reusable: Reusable
Payment method activation: Approval required
Payment confirmation timing: Delayed
Settlement timing: Up to 2 business days (T+2)
Pricing: https://stripe.com/nz/pricing/local-payment-methods#new-zealand-becs-direct-debit
## Eligibility and availability 

### Account eligibility
Business location: NZ
Business model: ✓ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
Stripe’s [Prohibited and restricted businesses](https://stripe.com/restricted-businesses) list applies to New Zealand BECS Direct Debit, which also has additional restrictions. [View prohibited and restricted business categories](https://docs.stripe.com/payments/nz-bank-account.md#prohibited-and-restricted-business-categories).

Your account might be reviewed after activation to confirm eligibility. While New Zealand BECS Direct Debit doesn’t enforce any additional website requirements, make sure that you provide a website that meets the [Stripe account activation requirements](https://support.stripe.com/questions/business-website-for-account-activation-faq). You can contact [Stripe support](https://support.stripe.com/) to appeal any New Zealand BECS Direct Debit capability restrictions.

### Verification requirements 

Using New Zealand BECS Direct Debit requires you to complete additional [identity verification](https://support.stripe.com/questions/common-questions-about-stripe-identity#how-verification-works) steps. We prompt you to complete these steps after you request access from the [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods). If you require further assistance, [contact Stripe support](https://support.stripe.com/contact).

In addition to the industry and business categories listed in [Prohibited and restricted businesses](https://stripe.com/restricted-businesses), the following MCCs and business categories are prohibited or restricted from using New Zealand BECS Direct Debit.

The **MCC / ToS** column shows a *merchant category code* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) or **ToS** for a business category covered by the terms of service.

- **Prohibited**: You can’t use this payment method with these MCCs or business categories.
- **Restricted**: You might be able to use this payment method with these MCCs or business categories, but you must provide additional information when you create the account.

| MCC / ToS | Description | Type |
| --- | --- | --- |
| 5094 | Precious Stones and Metals, Watches and Jewelry | Prohibited |
| 5816 | Digital Goods – Games | Prohibited |
| 5932 | Antique Shops | Prohibited |
| 5933 | Pawn Shops | Prohibited |
| 5944 | Jewelry Stores, Watches, Clocks, and Silverware Stores | Prohibited |
| 5967 | Adult Content and Services | Prohibited |
| 5972 | Stamp and Coin Stores | Prohibited |
| 7801 | Government Licensed On-line Casinos (On-Line Gambling) | Prohibited |
| 7994 | Video Game Arcades | Prohibited |
| 7995 | Betting and Casino Gambling | Prohibited |
| ToS | Sexually oriented dating websites, sexual accessories, and non-human sex toys | Prohibited |
| ToS | Payment aggregators that aren’t integrated with Stripe Connect | Prohibited |
| ToS | Marketing alcohol to people below the legal purchase age | Prohibited |
| ToS | Functional firearms, harmful ammunition, weapon components and launchers, disguised or special-opening knives, machetes, swords that aren’t replicas, pepper spray, stun guns, and nunchaku | Prohibited |
| ToS | Products intended to evade or mask drug tests, and drug purity tests or devices | Prohibited |
| ToS | First-party non-fungible token (NFT) sales | Prohibited |
| ToS | Concentration accounts | Prohibited |
| ToS | Physical products intended to circumvent rights-protection mechanisms | Prohibited |
| ToS | Non-registered nonprofit fundraising: direct accounts with a charitable purpose or with neither a charitable purpose nor a reward; connected accounts with neither a purpose nor a reward | Prohibited |
| ToS | Political organizations | Prohibited |
| ToS | Events or services that might include marijuana or cannabidiol (CBD) products | Prohibited |
| ToS | Phone unlocking services | Prohibited |
| ToS | Sale of endangered or threatened animals or plants | Prohibited |
| ToS | Content creation platforms | Restricted |
| ToS | Direct and connected accounts asking for donations rather than tips for content | Restricted |
| ToS | Direct and connected accounts soliciting tips without an underlying piece of content | Restricted |
| ToS | High-value goods, precious metals and gemstones, and cross-border sales of jewelry or low-value precious metals and gemstones | Restricted |

Stripe accounts in the following countries can accept New Zealand BECS Direct Debit payments that settle in a supported currency.

APAC: NZ

Customers in the following countries can use New Zealand BECS Direct Debit.

APAC: NZ

### Payment support
Customer location: NZ
Presentment currency: NZD
Cross-border payments: Not supported
Transaction limits: Minimum amount: 0.50 NZD

Scheme maximum: 999,999,999.99 NZD; account limits also apply
### Transaction limits 

The maximum transaction amount in the Payment support table is the scheme maximum, not your account’s processing limit. Stripe applies separate per-transaction and weekly volume limits to your account.

- The default per-transaction limit is 10,000 NZD.
- The initial weekly volume limit is 10,000 NZD across your New Zealand BECS Direct Debit payments. This limit increases as you build a history of successful payments.

Your account’s limits can differ based on approval status and any limit increases. Payments must stay within both your applicable per-transaction and weekly volume limits, even when the payment amount is below the scheme maximum. If you need higher limits, [contact Stripe support](https://support.stripe.com/contact).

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
  Submission window: 90 days
  Processing time: Typically 3–5 business days

Disputes:
  ✓ Full disputes
  ✗ Partial disputes
### Refunds 

Refunds for New Zealand BECS Direct Debit must be submitted within 90 days of the original payment. Refunds typically take 3–5 business days to process. If you accidentally debit your customer, contact them immediately to help avoid a payment dispute.

You can’t cancel a New Zealand BECS Direct Debit refund. If the charge fails, Stripe cancels the pending refund because the customer’s bank account was never debited.

#### Refund process 

You initiate a full or partial refund through Stripe using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). Stripe sends it as a separate credit to the customer’s bank account, not as a reversal.

The credit isn’t explicitly labeled as a refund on the customer’s bank statement. Instead, it references the original payment’s statement descriptor. Notify your customer when you issue a refund so they can identify the credit. Follow the [duplicate-credit guidelines](https://docs.stripe.com/payments/nz-bank-account.md#avoid-duplicate-credits) before issuing a refund for a payment that the customer might also dispute with their bank.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe notifies you of the final status through a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event. When a refund succeeds, the [Refund object](https://docs.stripe.com/api/refunds/object.md) status changes to `succeeded`. If the refund fails, the status changes to `failed`. If the customer was debited, Stripe returns the refund amount to your Stripe balance and you must refund the customer using another method.

#### Avoid duplicate credits 

To reduce the risk of a double credit:

- Confirm with your customer that you’re processing the refund so they don’t independently file a dispute with their bank.
- Tell your customer the expected three- to five-business-day processing time.
- Issue the refund through Stripe only after the original payment has fully settled.

> Issuing a refund doesn’t prevent a dispute from being processed. A customer can still file a dispute with their bank after receiving a refund, resulting in a double credit against you.

### Disputes 

#### Dispute process 

A customer can dispute a New Zealand BECS Direct Debit payment for up to 9 months from the date of the first payment if they aren’t reasonably satisfied that the Direct Debit Authority authorizes the debit. A customer can also dispute an individual payment for up to 120 days after that payment if you didn’t send the pre-debit notification, or if the notification’s amount or date differs from the debit. New Zealand BECS Direct Debit disputes are for the full payment amount.

Stripe doesn’t publish a fixed timeframe between a customer contacting their bank and Stripe receiving or creating the dispute.

#### Dispute notifications 

When a dispute is created, Stripe sends a [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) webhook event. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before acting on events.

To review a dispute, open the disputed payment in the [Dashboard](https://dashboard.stripe.com/disputes) and view **Dispute details**. The reported reason is also available in the `Dispute` object’s [reason](https://docs.stripe.com/api/disputes/object.md#dispute_object-reason) property, including in the object sent with the `charge.dispute.created` event. This property identifies the reported reason category, not necessarily a detailed explanation from the customer.

#### Responding to disputes 

You can’t submit evidence or counter a New Zealand BECS Direct Debit dispute through the Dashboard or [Disputes API](https://docs.stripe.com/api/disputes.md). There isn’t a merchant appeal stage for these payment disputes. Contact your customer directly if you want to resolve the situation.

There is no merchant evidence-response deadline because there is no merchant evidence-submission stage for disputes visible to you.

#### Dispute outcomes 

If the customer’s bank rules in the customer’s favor and requests a return of funds, Stripe immediately removes the funds from your Stripe account. A dispute fee applies.

For disputes visible to you, the bank’s dispute decision is final and non-appealable. There isn’t a merchant-win stage for these payment disputes. If you reach an arrangement with your customer and they agree to return the funds, they must make a new payment.

> If you proactively issue your customer a refund while the customer’s bank also initiates the dispute process, your customer might receive two credits for the same transaction. To avoid this, see the [refund guidelines](https://docs.stripe.com/payments/nz-bank-account.md#refunds).

### Mandates 

During the payment process, you must collect authorization for Stripe to debit the customer’s account on their behalf. New Zealand BECS Direct Debit calls this authorization a Direct Debit Authority, or DDA.

#### What customers authorize 

The customer authorizes Stripe to debit their bank account under a Direct Debit Authority.

#### Collect mandates 

Checkout and the Payment Element display the New Zealand BECS Direct Debit Service Terms and Conditions and collect the customer’s acceptance. If your integration doesn’t use Stripe-hosted mandate collection, you must separately display these terms and confirm the customer’s acceptance.

#### Manage mandates 

For a mandate created by a SetupIntent, read the mandate ID from `SetupIntent.mandate`, then retrieve it with `GET /v1/mandates/{id}`. You can view the mandate on the transaction’s details page in the Dashboard.

#### Cancel mandates 

Customers can cancel a Direct Debit Authority by contacting their bank or your business. To inactivate the associated mandate in Stripe, detach the PaymentMethod. Establish a new mandate before accepting further payments under a new authorization.

#### Direct Debit Authority terms 

Follow the [mandate collection instructions](https://docs.stripe.com/payments/nz-bank-account/accept-a-payment.md#web-collect-details) for the required authorization language and acceptance requirements. The authority is subject to the [New Zealand BECS Direct Debit Service Terms and Conditions](https://stripe.com/nz/legal/nzbecs-customer-dd-service-terms).

#### Mandate events 

| Event name | Description |
| --- | --- |
| `mandate.updated` | Occurs whenever the customer cancels a mandate or because of a permanent debit failure. The `status` property changes to `inactive`. |

You can see the events in your Dashboard, but you should still set up a [webhook endpoint](https://docs.stripe.com/webhooks.md).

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
  ✗ Off-session payments (Private preview)

Billing:
  ✓ Subscriptions
  ✓ Invoicing
  ✓ Customer Portal

Additional products:
  ✗ Managed Payments
  ✗ Radar
  ✗ Terminal
  ✓ Connect
### Integration guides 

Follow the guide for the integration or Stripe product you use:

- [Checkout quickstart](https://docs.stripe.com/checkout/quickstart.md)
- [Elements quickstart](https://docs.stripe.com/payments/quickstart.md)
- [Invoicing](https://docs.stripe.com/invoicing/no-code-guide.md)
- [Payment Links](https://docs.stripe.com/payment-links.md)
- [Subscriptions](https://docs.stripe.com/billing/subscriptions/overview.md)
- [Manually configure New Zealand BECS Direct Debit as a payment](https://docs.stripe.com/payments/nz-bank-account/accept-a-payment.md)
- [Save New Zealand BECS Direct Debit details for future payments](https://docs.stripe.com/payments/nz-bank-account/set-up-payment.md)
- [Migrate from another processor](https://docs.stripe.com/payments/nz-bank-account/migrate-from-another-processor.md)

## Timing 

The following timing applies to New Zealand BECS Direct Debit payments.

With New Zealand BECS Direct Debit, it can take several business days for funds to become available in your Stripe balance. The number of business days it takes for funds to become available is called the settlement timing. Payments are generally submitted on the same day that they’re created, but are processed on the following business day if they’re created on a non-business day or after the cutoff time.

You can access the `expected_debit_date` for New Zealand BECS Direct Debit under [payment_method_details](https://docs.stripe.com/api/charges/object.md#charge_object-payment_method_details) for [Charges](https://docs.stripe.com/api/charges/object.md). This is an estimated date of when the funds might be debited. This estimate isn’t guaranteed and the actual date might vary. This information is available in API responses and in [charge.updated](https://docs.stripe.com/api/events/types.md#event_types-charge.updated), [charge.succeeded](https://docs.stripe.com/api/events/types.md#event_types-charge.succeeded), and [charge.failed](https://docs.stripe.com/api/events/types.md#event_types-charge.failed) webhook events when the debit date can be determined.

The following table describes the settlement timings for New Zealand BECS Direct Debit payments that Stripe offers. `T+x` refers to `x` business days after submission, which might differ from the payment creation date.

| Settlement type | Payment Success | Funds Available | Cutoff time |
| --- | --- | --- | --- |
| Standard Settlement | T+2 at 00:00 UTC | T+2 at 00:00 UTC | 18:20 Pacific/Auckland |

## Mandate confirmation and debit notification emails 

You must notify your customer by email within 5 days after collecting a mandate, and notify your customer of each debit no later than the day it occurs. By default, Stripe sends the mandate confirmation immediately and automatically sends the debit notifications.

If you want to turn off Stripe emails for New Zealand bank account payments and send your own emails to your customers, contact [Stripe support](https://support.stripe.com/contact) for assistance.

### Mandate confirmation emails 

Stripe sends this email immediately after collecting a mandate, which is within the required 5 days. It contains all relevant details of the mandate, including:

- The date of the mandate confirmation
- A statement that Stripe New Zealand Limited (authorization code 3143978) acts on your behalf to arrange for the funds to be debited
- A statement that the direct debit is subject to the [New Zealand BECS Direct Debit Service Terms and Conditions](https://stripe.com/nz/legal/nzbecs-customer-dd-service-terms), and the terms and conditions of the customer’s own bank for accepting direct debits
- The name of the customer’s bank
- The customer’s bank account number
- The name of the customer’s bank account
- The name of the authorised signatory for the customer’s bank account (if different from the customer’s bank account name)
- Your contact information, including address, email, and a phone number

If creating the PaymentMethod and collecting the mandate using a PaymentIntent, this happens immediately after successful confirmation. 

If collecting the mandate using a SetupIntent, this happens immediately after the SetupIntent succeeds. 

### Pre-debit notification emails 

Stripe sends this email immediately after every successful PaymentIntent confirmation. It contains all relevant details of the payment, including:

- The amount of the payment
- A statement that the debit from the customer’s account will be made by Stripe New Zealand Limited (authorization code 3143978)
- The date we debit their account
- A statement that the transaction may appear on the customer’s bank statement as “Stripe New Zealand Limited”
- Your contact information, including address, email, and a phone number

## Billing retries 

Enable [Direct Debit retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#direct-debit-retries) to have Stripe automatically retry failed Direct Debit payments caused by insufficient funds. You can turn on retries for [recurring subscription invoices](https://dashboard.stripe.com/revenue_recovery/retries), [one-off invoices](https://dashboard.stripe.com/settings/billing/invoices/general), or both.

Stripe can automatically retry each failed NZ BECS Direct Debit payment a maximum of 1 time, no more than 5 calendar days after the original payment attempt. These limits differ from card retries because NZ BECS Direct Debit payments are asynchronous and can take several business days to complete.

Debit failure fees aren’t charged for retry attempts that we initiate automatically.

## Customer experience 

#### 1. Choose New Zealand BECS Direct Debit

The customer selects New Zealand BECS Direct Debit at checkout.

#### 2. Enter bank details and authorize the debit

The customer provides their name, email address, and New Zealand bank account details, then accepts the Direct Debit Authority.

#### 3. Receive submission confirmation

Checkout confirms that the debit has been submitted for processing. The payment is not yet confirmed successful.

#### 4. Receive the payment result

The business confirms the final result after Stripe reports that the payment succeeded or failed.

### Authorization and payment confirmation 

In the standard flow on desktop and mobile browsers, customers enter their bank details and accept the Direct Debit Authority (DDA) on your page with the Payment Element or on Stripe’s page with hosted Checkout. Neither flow requires a redirect to a bank’s website or app.

After submission, show the payment as processing. Use [webhooks](https://docs.stripe.com/payments/payment-intents/verifying-status.md#webhooks) to update the customer when Stripe [later reports](https://docs.stripe.com/payments/nz-bank-account.md#timing) success or failure.

By default, Stripe emails customers a [mandate confirmation and a notification for each debit](https://docs.stripe.com/payments/nz-bank-account.md#mandate-confirmation-and-debit-notification-emails). These emails aren’t payment-success receipts.

### Transaction identifiers 

New Zealand BECS Direct Debit payments may appear on your customer’s bank statement using the payment’s statement descriptor or as “Stripe New Zealand Limited.”

You can specify a statement descriptor for an individual payment or configure an account-level statement descriptor. Stripe uses the first 12 characters. If neither is provided, Stripe falls back to your business name, then “Stripe.” A descriptor specified for an individual payment takes precedence.

For Connect, the charge type determines which account supplies the business name and default descriptor:

| Charge type | Account |
| --- | --- |
| Direct charge | Connected account |
| Destination charge | Platform |
| Separate charge and transfer | Platform |
| Destination charge with `on_behalf_of` | Platform |
| Separate charge and transfer with `on_behalf_of` | Platform |

Unlike other charge types, a destination charge or separate charge and transfer uses the platform’s default statement descriptor or business-name fallback even when you set `on_behalf_of`.

[Learn more about statement descriptors with Connect](https://docs.stripe.com/connect/statement-descriptors.md).

## Enable New Zealand BECS Direct Debit 

If you use Stripe front-end products, enable New Zealand BECS Direct Debit in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure New Zealand BECS Direct Debit as a payment method](https://docs.stripe.com/payments/nz-bank-account/accept-a-payment.md).

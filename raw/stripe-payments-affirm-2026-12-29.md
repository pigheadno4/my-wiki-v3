<!-- Source URL: https://docs.stripe.com/payments/affirm -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Affirm payments

Offer your US, Canadian, and United Kingdom customers flexible financing while getting paid upfront with Affirm.

[Affirm](https://www.affirm.com/) is a popular payment method in the US, Canada, and the United Kingdom that gives your customers a way to split purchases over a series of payments. Pay in 4 interest-free installments or in monthly installments of up to 36 months.
Payment method family: Buy now, pay later
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Up to 2 business days (T+2)
Pricing: https://stripe.com/en-us/pricing/local-payment-methods#affirm
## Eligibility and availability 

### Account eligibility
Business location: CA, US
Private preview business location: GB
Business model: ✗ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
The following categories are prohibited from using Affirm in all countries or are subject to additional requirements.

- Business to business services
- Home improvement services, including contractors and special trade contractors
- Titled goods and auto loans, including entire cars, boats, and other motor vehicles (parts and services allowed)
- Professional services (including legal, consulting, and accounting)
- NFTs
- Pre-orders

Healthcare services are approved to use Affirm, however they’re subject to additional requirements. For the complete list of prohibited businesses and additional requirements, see [the Affirm Payment Terms](https://stripe.com/legal/affirm).

Your account might be reviewed after activation to confirm eligibility. In addition to meeting the criteria above, you must also provide a website that meets the following requirements in addition to the [Stripe account activation requirements](https://support.stripe.com/questions/business-website-for-account-activation-faq):

- Must be publicly accessible.
- Must display pricing in the local currency of the customer.

You can contact [Stripe support](https://support.stripe.com/) to appeal any Affirm capability restrictions.

Review the list of *merchant category codes* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) that are prohibited or restricted for Affirm.

- **Prohibited**: You can’t use this payment method with these MCCs.
- **Restricted**: You might be able to use this payment method with these MCCs, but you must provide additional information when you create the account.

MCC requirements vary by the country where your business is based. Countries with identical requirements share a table.

**Business countries:** Canada, United States.

| MCC | Description | Type |
| --- | --- | --- |
| 0780 | Landscaping Services | Restricted |
| 1520 | General Services | Restricted |
| 1711 | Heating, Plumbing, A/C | Restricted |
| 1731 | Electrical Services | Restricted |
| 1740 | Masonry, Stonework, and Plaster | Restricted |
| 1750 | Carpentry Services | Restricted |
| 1761 | Roofing and Siding, Sheet Metal | Restricted |
| 1771 | Concrete Work Services | Restricted |
| 1799 | Special Trade Services | Restricted |
| 4723 | TUI Travel - Germany | Prohibited |
| 4761 | OTA and Travel Package | Prohibited |
| 4815 | Description unavailable | Prohibited |
| 4829 | Money Orders - Wire Transfers | Prohibited |
| 4900 | Utilities | Prohibited |
| 5021 | Office and Commercial Furniture | Prohibited |
| 5046 | Commercial Equipment (Not Elsewhere Classified) | Prohibited |
| 5047 | Medical, Dental, Ophthalmic, and Hospital Equipment and Supplies | Prohibited |
| 5131 | Piece Goods, Notions, and Other Dry Goods | Prohibited |
| 5137 | Men’s Women’s and Children’s Uniforms and Commercial Clothing | Prohibited |
| 5139 | Commercial Footwear | Prohibited |
| 5172 | Petroleum and Petroleum Products | Prohibited |
| 5262 | Marketplaces | Restricted |
| 5271 | Mobile Home Dealers | Restricted |
| 5542 | Automated Fuel Dispensers | Prohibited |
| 5551 | Boat Dealers | Restricted |
| 5552 | Electric Vehicle Charging | Prohibited |
| 5561 | Motorcycle Shops and Dealers | Restricted |
| 5571 | Motorcycle Shops and Dealers | Restricted |
| 5592 | Motor Homes Dealers | Restricted |
| 5598 | Snowmobile Dealers | Restricted |
| 5723 | Description unavailable | Prohibited |
| 5933 | Pawn Shops | Prohibited |
| 5935 | Wrecking and Salvage Yards | Prohibited |
| 5960 | Direct Marketing - Insurance Services | Prohibited |
| 5961 | Description unavailable | Restricted |
| 5963 | Door-To-Door Sales | Restricted |
| 5964 | Direct Marketing - Catalog Merchant | Restricted |
| 5966 | Direct Marketing - Outbound Telemarketing | Prohibited |
| 5967 | Adult Content and Services | Prohibited |
| 5968 | Direct Marketing - Subscription | Restricted |
| 5969 | Direct Marketing - Other | Prohibited |
| 5972 | Stamp and Coin Stores | Prohibited |
| 5983 | Fuel Dealers (Non Automotive) | Prohibited |
| 5993 | Cigar Stores and Stands | Prohibited |
| 6010 | Manual Cash Disburse | Prohibited |
| 6011 | Financial Service | Prohibited |
| 6012 | Financial Institutions | Prohibited |
| 6050 | Quasi Cash - Financial Institutions | Prohibited |
| 6051 | Cryptocurrency exchanges and wallets | Prohibited |
| 6211 | Security Brokers and Dealers | Prohibited |
| 6300 | Insurance Underwriting, Premiums | Prohibited |
| 6381 | Description unavailable | Prohibited |
| 6399 | Description unavailable | Prohibited |
| 6529–6538 | Description unavailable | Prohibited |
| 6540 | Non-FI, Stored Value Card Purchase and Load | Prohibited |
| 7276 | Tax Preparation Services | Restricted |
| 7277 | Counseling Services | Restricted |
| 7297 | Massage Parlors | Restricted |
| 7311 | Advertising Services | Prohibited |
| 7321 | Credit Reporting Agencies | Prohibited |
| 7322 | Financial Service | Prohibited |
| 7332 | Description unavailable | Prohibited |
| 7333 | Commercial Photography, Art and Graphics | Prohibited |
| 7361 | Employment and Temp Agencies | Prohibited |
| 7372 | Computer Programming | Prohibited |
| 7375 | Information Retrieval Services | Prohibited |
| 7392 | Consulting, Public Relations | Prohibited |
| 7393 | Detective Agencies | Prohibited |
| 7399 | Miscellaneous Business Services | Prohibited |
| 7511 | Truck Stops | Prohibited |
| 7524 | Description unavailable | Prohibited |
| 7778 | Description unavailable | Prohibited |
| 7800 | Government-Owned Lotteries (US Region only) | Prohibited |
| 7801 | Government Licensed On-line Casinos (On-Line Gambling) | Prohibited |
| 7802 | Government-Licensed Horse and Dog Racing | Prohibited |
| 7829 | Picture and Video Production | Prohibited |
| 7995 | Betting and Casino Gambling | Prohibited |
| 8111 | Legal Services, Attorneys | Restricted |
| 8220 | Colleges, Universities | Prohibited |
| 8241 | Correspondence Schools | Restricted |
| 8244 | Business and Secretarial Schools | Restricted |
| 8249 | Vocational and Trade Schools | Restricted |
| 8299 | Educational Services | Restricted |
| 8398 | Charitable and Social Service Organizations - Fundraising | Prohibited |
| 8651 | Political Organizations | Prohibited |
| 8661 | Religious Organizations | Prohibited |
| 8699 | Membership Organizations | Prohibited |
| 8734 | Testing Laboratories | Restricted |
| 8911 | Architectural and Surveying Services | Restricted |
| 8931 | Accounting and Bookkeeping Services | Restricted |
| 9211 | Court Costs | Prohibited |
| 9222 | Fines - Government Administrative Entities | Prohibited |
| 9223 | Bail and Bond Payments | Prohibited |
| 9311 | Tax Payments - Government Agencies | Prohibited |
| 9399 | Government Services (Not Elsewhere Classified) | Prohibited |
| 9401 | Description unavailable | Prohibited |
| 9402 | Postal Services - Government Only | Prohibited |
| 9405 | US Federal Govt Agencies or Departments | Prohibited |
| 9406 | Government-Owned Lotteries (Non-US region) | Prohibited |
| 9700–9701 | Description unavailable | Prohibited |
| 9702 | Emergency Services (GCAS) | Prohibited |
| 9751–9752 | Description unavailable | Prohibited |
| 9754 | Gambling - Horse and Dog Racing, State Lottery | Prohibited |
| 9950 | Intra-Company Purchases | Prohibited |

**Business countries:** United Kingdom (Preview).

| MCC | Description | Type |
| --- | --- | --- |
| 0780 | Landscaping Services | Restricted |
| 1520 | General Services | Restricted |
| 1711 | Heating, Plumbing, A/C | Restricted |
| 1731 | Electrical Services | Restricted |
| 1740 | Masonry, Stonework, and Plaster | Restricted |
| 1750 | Carpentry Services | Restricted |
| 1761 | Roofing and Siding, Sheet Metal | Restricted |
| 1771 | Concrete Work Services | Restricted |
| 1799 | Special Trade Services | Restricted |
| 4119 | Ambulance Services | Restricted |
| 4723 | TUI Travel - Germany | Prohibited |
| 4761 | OTA and Travel Package | Prohibited |
| 4815 | Description unavailable | Prohibited |
| 4829 | Money Orders - Wire Transfers | Prohibited |
| 4900 | Utilities | Prohibited |
| 5021 | Office and Commercial Furniture | Prohibited |
| 5046 | Commercial Equipment (Not Elsewhere Classified) | Prohibited |
| 5047 | Medical, Dental, Ophthalmic, and Hospital Equipment and Supplies | Prohibited |
| 5122 | Drugs, Drug Proprietaries, and Druggist Sundries | Restricted |
| 5131 | Piece Goods, Notions, and Other Dry Goods | Prohibited |
| 5137 | Men’s Women’s and Children’s Uniforms and Commercial Clothing | Prohibited |
| 5139 | Commercial Footwear | Prohibited |
| 5172 | Petroleum and Petroleum Products | Prohibited |
| 5262 | Marketplaces | Restricted |
| 5271 | Mobile Home Dealers | Restricted |
| 5542 | Automated Fuel Dispensers | Prohibited |
| 5551 | Boat Dealers | Restricted |
| 5552 | Electric Vehicle Charging | Prohibited |
| 5561 | Motorcycle Shops and Dealers | Restricted |
| 5571 | Motorcycle Shops and Dealers | Restricted |
| 5592 | Motor Homes Dealers | Restricted |
| 5598 | Snowmobile Dealers | Restricted |
| 5723 | Description unavailable | Prohibited |
| 5912 | Drug Stores and Pharmacies | Restricted |
| 5933 | Pawn Shops | Prohibited |
| 5935 | Wrecking and Salvage Yards | Prohibited |
| 5960 | Direct Marketing - Insurance Services | Prohibited |
| 5961 | Description unavailable | Restricted |
| 5963 | Door-To-Door Sales | Restricted |
| 5964 | Direct Marketing - Catalog Merchant | Restricted |
| 5966 | Direct Marketing - Outbound Telemarketing | Prohibited |
| 5967 | Adult Content and Services | Prohibited |
| 5968 | Direct Marketing - Subscription | Restricted |
| 5969 | Direct Marketing - Other | Prohibited |
| 5972 | Stamp and Coin Stores | Prohibited |
| 5983 | Fuel Dealers (Non Automotive) | Prohibited |
| 5993 | Cigar Stores and Stands | Prohibited |
| 6010 | Manual Cash Disburse | Prohibited |
| 6011 | Financial Service | Prohibited |
| 6012 | Financial Institutions | Prohibited |
| 6050 | Quasi Cash - Financial Institutions | Prohibited |
| 6051 | Cryptocurrency exchanges and wallets | Prohibited |
| 6211 | Security Brokers and Dealers | Prohibited |
| 6300 | Insurance Underwriting, Premiums | Prohibited |
| 6381 | Description unavailable | Prohibited |
| 6399 | Description unavailable | Prohibited |
| 6529–6538 | Description unavailable | Prohibited |
| 6540 | Non-FI, Stored Value Card Purchase and Load | Prohibited |
| 7217 | Carpet and Upholstery Cleaning | Restricted |
| 7276 | Tax Preparation Services | Restricted |
| 7277 | Counseling Services | Restricted |
| 7297 | Massage Parlors | Restricted |
| 7311 | Advertising Services | Prohibited |
| 7321 | Credit Reporting Agencies | Prohibited |
| 7322 | Financial Service | Prohibited |
| 7332 | Description unavailable | Prohibited |
| 7333 | Commercial Photography, Art and Graphics | Prohibited |
| 7342 | Exterminating Services | Restricted |
| 7361 | Employment and Temp Agencies | Prohibited |
| 7372 | Computer Programming | Prohibited |
| 7375 | Information Retrieval Services | Prohibited |
| 7392 | Consulting, Public Relations | Prohibited |
| 7393 | Detective Agencies | Prohibited |
| 7399 | Miscellaneous Business Services | Prohibited |
| 7511 | Truck Stops | Prohibited |
| 7524 | Description unavailable | Prohibited |
| 7623 | A/C, Refrigeration Repair | Restricted |
| 7692 | Welding Repair | Restricted |
| 7778 | Description unavailable | Prohibited |
| 7800 | Government-Owned Lotteries (US Region only) | Prohibited |
| 7801 | Government Licensed On-line Casinos (On-Line Gambling) | Prohibited |
| 7802 | Government-Licensed Horse and Dog Racing | Prohibited |
| 7829 | Picture and Video Production | Prohibited |
| 7995 | Betting and Casino Gambling | Prohibited |
| 8011 | Doctors | Restricted |
| 8021 | Dentists and Orthodontists | Restricted |
| 8031 | Osteopaths | Restricted |
| 8041 | Chiropractors | Restricted |
| 8042 | Optometrists, Ophthalmologist | Restricted |
| 8043 | Opticians, Eyeglasses | Restricted |
| 8049 | Chiropodists, Podiatrists | Restricted |
| 8050 | Nursing and Personal Care | Restricted |
| 8062 | Hospitals | Restricted |
| 8071 | Medical and Dental Labs | Restricted |
| 8099 | Medical Services | Restricted |
| 8111 | Legal Services, Attorneys | Restricted |
| 8211 | Elementary, Secondary Schools | Restricted |
| 8220 | Colleges, Universities | Prohibited |
| 8241 | Correspondence Schools | Restricted |
| 8244 | Business and Secretarial Schools | Restricted |
| 8249 | Vocational and Trade Schools | Restricted |
| 8299 | Educational Services | Restricted |
| 8398 | Charitable and Social Service Organizations - Fundraising | Prohibited |
| 8651 | Political Organizations | Prohibited |
| 8661 | Religious Organizations | Prohibited |
| 8699 | Membership Organizations | Prohibited |
| 8734 | Testing Laboratories | Restricted |
| 8911 | Architectural and Surveying Services | Restricted |
| 8931 | Accounting and Bookkeeping Services | Restricted |
| 8999 | Professional Services | Restricted |
| 9211 | Court Costs | Prohibited |
| 9222 | Fines - Government Administrative Entities | Prohibited |
| 9223 | Bail and Bond Payments | Prohibited |
| 9311 | Tax Payments - Government Agencies | Prohibited |
| 9399 | Government Services (Not Elsewhere Classified) | Prohibited |
| 9401 | Description unavailable | Prohibited |
| 9402 | Postal Services - Government Only | Prohibited |
| 9405 | US Federal Govt Agencies or Departments | Prohibited |
| 9406 | Government-Owned Lotteries (Non-US region) | Prohibited |
| 9700–9701 | Description unavailable | Prohibited |
| 9702 | Emergency Services (GCAS) | Prohibited |
| 9751–9752 | Description unavailable | Prohibited |
| 9754 | Gambling - Horse and Dog Racing, State Lottery | Prohibited |
| 9950 | Intra-Company Purchases | Prohibited |

Stripe accounts in the following countries can accept Affirm payments that settle in a supported currency.

AMER: CA, US

EMEA: [Preview] GB

Customers in the following countries can use Affirm.

AMER: CA, US

EMEA: [Preview] GB

### Payment support
Customer location: CA, US
Private preview customer location: GB
Presentment currency: CAD, USD
Private preview presentment currency: GBP
Cross-border payments: Not supported
Transaction limits: Minimum amount: 35.00 USD

Maximum amount: 30,000.00 USD
> Affirm only supports domestic transactions, meaning you can only sell to customers in the same country as your business. If you’re using [Dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md), Stripe handles a customer’s payment method eligibility automatically. If you use [payment_method_types](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-payment_method_types), you must either configure your integration so that it only presents Affirm to eligible customers, or use dynamic payment methods.

### Payment options

### US

| Payment option | Description | Amount range |
| --- | --- | --- |
| Pay in 30 | Single payment in 30 days, interest-free | USD&nbsp;35–USD&nbsp;50 |
| Pay in 4 | 4 interest-free biweekly payments | USD&nbsp;50–USD&nbsp;500 |
| Monthly installments | 3 to 36 months, which might include interest | USD&nbsp;100–USD&nbsp;30,000 |

### GB

| Payment option | Description | Amount range |
| --- | --- | --- |
| Pay in 3 | 3 interest-free biweekly payments | GBP&nbsp;50–GBP&nbsp;500 |
| Monthly installments | 3 to 36 months, which might include interest | GBP&nbsp;100–GBP&nbsp;30,000 |

### CA

| Payment option | Description | Amount range |
| --- | --- | --- |
| Pay in 4 | 4 interest-free biweekly payments | CAD&nbsp;50–CAD&nbsp;500 |
| Monthly installments | 3 to 36 months, which might include interest | CAD&nbsp;100–CAD&nbsp;30,000 |

### Financing packages 

Depending on the cart order size, Affirm presents customers with Pay in 30, Pay in 4, or monthly installment offers. Term lengths and cart ranges are determined by Affirm and might change at their discretion. Regardless of the underlying payment option selected, Stripe makes the full amount of the funds (minus fees) available to you upfront and Affirm collects the purchase amount from your customer, who repays Affirm directly.

Affirm supports two *financing packages* (A payment method configuration on your Stripe account that sets the Affirm payment option terms for your customers): Standard and Enhanced. By default, businesses get the Standard financing package. Businesses with Stripe Dashboard access can view or change their financing package on the [Payment methods settings page](https://dashboard.stripe.com/login?redirect=%2Fsettings%2Fpayment_methods), except for connected accounts and platforms. Financing packages are identical across the available countries.

#### Direct businesses

| Payment option | Transaction amountlimits | Standard | Enhanced |
| --- | --- | --- | --- |
| Pay in 30 | 35-49.99 | Available in the US only | Available in the US only |
| Pay in 4 | 50-499.99 | Available (Pay in 3 in the UK) | Available (Pay in 3 in the UK) |
| 0% APR monthly installments | Varies by package and term | - 3 months: 500-699.99 - 6 months: 700-30,000 | - 3 months: 500-699.99 - 6 months: 100-30,000 - 12 months: 700-30,000 |
| Interest-bearing monthly installments | 100-30,000 overallvaries by term | - 6 months: 100-699.99 - 12 months: 100-30,000 - 18 months: 700-1,699.99 - 36 months: 1,700-30,000 | - 12 months: 100-699.99 - 18 months: 700-1,699.99 - 36 months: 1,700-30,000 |

#### Platforms

| Payment option | Transaction amountlimits | Standard |
| --- | --- | --- |
| Pay in 4 | 50-249.99 | Available (Pay in 3 in the UK) |
| Interest-bearing monthly installments | 100-30,000 overallvaries by term | - 6 months: 100-699.99 - 12 months: 100-30,000 - 18 months: 700-1,699.99 - 36 months: 1,700-30,000 |

Unless otherwise specified, amounts are in USD, CAD, or GBP, depending on the market.

Rates vary from 10% to 36% APR, subject to eligibility. For example, an 800 USD purchase might cost 72.12 USD per month over 12 months at 15% APR. See the [Affirm lending terms](https://affirm.com/disclosures) for details.

### Customer country filtering 

Customer country filtering applies when you enable a dynamic payment method on the Payment Element or Checkout Session. Affirm only displays as a payment method option if the customer’s country is supported.

We determine the customer’s country in the following priority order:

1. Shipping address country: The two-letter country code, not the full name of the country.
2. Geocoded country: The country based on the client-side IP address.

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
  ✗ Partial capture
  ✗ Multicapture
  ✗ Overcapture

Refunds:
  ✓ Full refunds
  ✓ Partial refunds
  Submission window: 120 days
  Processing time: 2 days

Disputes:
  ✓ Full disputes
  ✗ Partial disputes
  Submission window: 120 days
### Refunds 

Affirm requires that you submit a refund within 120 days from the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). This is the maximum the payment method allows. Your return policy determines what you offer customers.

Refunds for Affirm payments are asynchronous and take up to 2 days to complete. You can’t cancel Affirm refunds.

#### Refund process 

Affirm refunds are never processed as reversals. When you issue a refund, Affirm cancels any remaining scheduled payments and returns any amounts the customer has already paid, minus any interest paid. The customer sees the update reflected in their Affirm account.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe sends a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event to notify you of the refund’s final status. Check the [Refund object](https://docs.stripe.com/api/refunds/object.md) status:

- `succeeded`: The refund succeeded.
- `failed`: Stripe returns the refund amount to your Stripe balance. You must refund the customer using another method.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting.

### Disputes 

Customers have up to 120 calendar days from the date of purchase to file Affirm disputes. Affirm payments can be disputed more than once. Each dispute is treated as an independent object, must be handled separately, and counts individually toward your dispute metrics.

#### Dispute process 

1. **Dispute opened**: Affirm opens a dispute. Stripe immediately withholds the disputed amount from your balance. You have 15 calendar days to submit evidence.
2. **Decision**: Affirm reviews your evidence and issues a final decision within 60 calendar days of dispute creation.

#### Dispute notifications 

When Affirm disputes are opened, Stripe notifies you through:

- Email
- The [Stripe Dashboard](https://dashboard.stripe.com/disputes)
- A [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) event

Find the dispute reason and evidence submission deadline in the Dashboard. In the API, see `reason` and `evidence_details.due_by` on the [Dispute object](https://docs.stripe.com/api/disputes/object.md), respectively.

#### Responding to disputes 

You have 15 calendar days from dispute creation to submit evidence.

We request that you upload compelling evidence proving that you fulfilled the purchase order [using the Stripe Dashboard](https://docs.stripe.com/disputes/responding.md). This evidence can include the:

- Tracking ID
- Shipping date
- Record of purchase for intangible goods, such as IP address or email receipt
- Record of purchase for services or physical goods, such as phone number or proof of receipt
- Record of refund (for purchases you’ve already refunded)

You can submit evidence and manage Affirm disputes in the [Dashboard](https://dashboard.stripe.com/disputes) or through the [Disputes API](https://docs.stripe.com/api/disputes/update.md).

- **Dashboard**: On the [Disputes page](https://dashboard.stripe.com/disputes), open the **Needs response** tab and select the disputed payment. Click **Counter dispute** to submit evidence, or **Accept dispute** to accept the loss.
- **API**: [Upload supporting files](https://docs.stripe.com/api/files/create.md), then include the returned file IDs in the `evidence` parameter when you [update the dispute](https://docs.stripe.com/api/disputes/update.md).

#### Dispute outcomes 

If Affirm resolves the dispute in your favor, Stripe returns the disputed amount to your Stripe balance.

If they rule in favor of the customer, the balance charge becomes permanent.

#### Fraud and liability 

Customers must authenticate Affirm payments by logging into their Affirm account. This requirement helps reduce the risk of fraud or unrecognized payments. While Affirm covers losses incurred from customer fraud, Stripe might contact you on behalf of Affirm and request to stop or pause shipment before any losses are incurred. Comply promptly with these requests.

## Stripe product support 
Checkout UIs:
  ✓ Full page (Recommended)
  ✓ Payment Links
  ✓ Embedded form
  ✓ Payment Element
  ✗ Express Checkout Element
  ✓ Payment Method Messaging Element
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
  ✓ Customer Portal

Additional products:
  ✗ Managed Payments
  ✗ Radar
  ✓ Terminal
  ✓ Connect
### Affirm branding 

Use the [Payment Method Messaging Element](https://docs.stripe.com/elements/payment-method-messaging.md) on your site to let customers know that you offer Affirm ahead of checkout. You must comply with Affirm’s [marketing compliance guides](https://docs.affirm.com/developers/docs/compliance_and_guidelines) and use the Affirm [guide](https://businesshub.affirm.com/hc/en-us/articles/10653174159636-Affirm-Marketing-Compliance-Guides) that relates to the Affirm payment options you offer your customers.

## Customer experience 

#### 1. Select payment method

The customer selects Affirm at checkout.

#### 2. Redirect to Affirm

On desktop, the customer is redirected to Affirm site, where they create or log in to their account. On mobile, the customer is redirected to the Affirm app if they have it installed, or the Affirm site.

#### 3. Select a plan and authorize

The customer selects a payment plan and accepts the terms of the repayment plan within 12 hours.

#### 4. Payment Complete

The customer is returned to your site after the payment is authorized. Affirm collects repayment directly from the customer over time.

### Customer emails 

After a customer uses Affirm to make a purchase, Affirm emails the customer with updates. These updates include information about the following events:

- Affirm confirms or denies a loan. Affirm sends these updates when the PaymentIntent succeeds or when Affirm denies the loan.
- A [refund](https://docs.stripe.com/refunds.md) completes.
- A payment is canceled, which results in Affirm canceling the loan.
- The customer completes a payment as part of the payment plan.

Affirm only sends email updates about Affirm’s loan issuance to your customer. Continue to separately send emails related to the purchase such as order confirmation and shipping updates.

### Transaction identifiers 

After a customer completes an Affirm payment, the transactions that appear on the customer’s bank statement shows *Affirm* along with a merchant identifier that Affirm derives from your registered business information or the statement descriptor suffix you configured.

Set a custom [statement descriptor](https://docs.stripe.com/payments/payment-intents.md#dynamic-statement-descriptor) on the PaymentIntent before confirming the payment. If you don’t set one, the descriptor defaults to the [account level statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md). For connect scenarios, learn more about how [statement descriptors are set with Connect](https://docs.stripe.com/connect/statement-descriptors.md).

After the payment completes, expand `latest_charge` on the PaymentIntent to retrieve the Affirm transaction ID from `latest_charge.payment_method_details.affirm.transaction_id`. Share it with customers to help them locate the payment in their Affirm account or when contacting Affirm support.

## Enable Affirm 

If you use Stripe front-end products, enable Affirm in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure Affirm as a payment method](https://docs.stripe.com/payments/affirm/accept-a-payment.md).

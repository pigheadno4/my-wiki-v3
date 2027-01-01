<!-- Source URL: https://docs.stripe.com/payments/alipay -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Alipay payments

Learn about Alipay, a digital wallet popular with customers from China.

Alipay is a digital wallet in China that has more than a billion active users worldwide. Alipay users can pay on the web or a mobile device using login credentials or their Alipay app.
Payment method family: Wallets
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
Pricing: https://stripe.com/en-us/pricing/local-payment-methods#alipay
## Eligibility and availability 

### Account eligibility
Business location: AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HK, HR, HU, IE, IT, JP, LI, LT, LU, LV, MT, MY, NL, NO, NZ, PT, RO, SE, SG, SI, SK, US
Business model: ✓ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
### Website requirements 

To use Alipay, provide a website or business URL that accurately represents your business. Customers should be able to understand what you sell and how to make a purchase.

#### Represent your business clearly

Your website must:

- Show your business name and relevant business content.
- Accurately describe your products or services.
- Include meaningful information, not placeholder, random, or nonsensical content.
- Use a URL associated with your business.
- Avoid unexpected redirects to an unrelated domain or business.
- Use content, layout, and structure that make sense for your industry and business model.

#### Keep your website accessible and operational

Alipay reviewers need to access and evaluate your website. Your website must:

- Load without a password or login.
- Avoid errors such as 404, 403, or 500 responses.
- Include more than an “Under construction” or “Coming soon” page.
- Be free of access problems such as an expired domain or browser security warning.
- Give customers enough complete and accurate information to understand your business.

Alipay reviewers might use a VPN to visit your website. Make your website broadly accessible whenever possible.

#### Provide a clear path to purchase

Customers must be able to understand what you sell and take a clear, functional next step toward a transaction.

For standard products that customers usually buy online, such as apparel, accessories, or consumer goods, your website should generally include a working cart or checkout.

You don’t need a traditional online checkout if your products or services require a quote, consultation, customization, eligibility review, contract, or invoice. In these cases, your website must:

- Clearly identify your products or services.
- Explain the offering in enough detail for customers to understand it.
- Include a prominent, working action such as **Request a quote**, **Request pricing**, **Place an order**, **Book a consultation**, or **Contact sales**.
- Collect the information needed to start the purchase process, or explain how customers can provide it.
- Give customers a reasonable path from their inquiry to an order, invoice, payment link, bank transfer, or other stated payment method.

A contact form, business email address, phone number, WhatsApp account, or similar contact method can support a valid purchase flow if your website clearly presents it as the way to start an order or receive an invoice. Contact details alone don’t make an empty or non-commercial website acceptable.

#### Social media and other sales channels

A social media profile or other non-standard sales channel can be accepted if it clearly explains:

- What your business sells.
- How customers place an order.
- How customers complete payment.

Customers should be able to understand the transaction without guessing what your business does. A generic social media profile, blog, directory, or information page without meaningful business and transaction details isn’t acceptable.

#### Maintain website quality

Your website must not include:

- Frequent spelling or grammar errors that make your business difficult to understand.
- Placeholder or nonsensical text.
- Only a landing page with no meaningful business information.
- Products or services with no practical way to start a purchase.
- A generic contact or social media link with no stated transaction purpose.

#### Follow business restrictions 

Your business and the products or services shown on your website must comply with [Stripe’s Prohibited and Restricted Businesses policy](https://stripe.com/restricted-businesses) and [Alipay’s prohibited-business requirements](https://stripe.com/legal/alipay).

If your website doesn’t meet these requirements, Stripe might ask you to update it or provide a different business URL.

You must also meet the [Stripe account activation requirements](https://support.stripe.com/questions/business-website-for-account-activation-faq). Stripe might review your account after activation to confirm eligibility. To appeal Alipay capability restrictions, [contact Stripe support](https://support.stripe.com/).

Review the list of *merchant category codes* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) that are prohibited or restricted for Alipay.

- **Prohibited**: You can’t use this payment method with these MCCs.
- **Restricted**: You might be able to use this payment method with these MCCs, but you must provide additional information when you create the account.

| MCC | Description | Type |
| --- | --- | --- |
| 4829 | Money Orders - Wire Transfers | Prohibited |
| 6012 | Financial Institutions | Prohibited |
| 6300 | Insurance Underwriting, Premiums | Prohibited |
| 6513 | Real Estate Agents and Managers - Rentals | Prohibited |
| 7012 | Timeshares | Prohibited |
| 7800 | Government-Owned Lotteries (US Region only) | Prohibited |
| 7995 | Betting and Casino Gambling | Prohibited |
| 8398 | Charitable and Social Service Organizations - Fundraising | Prohibited |
| 8651 | Political Organizations | Prohibited |
| 8661 | Religious Organizations | Prohibited |

Stripe accounts in the following countries can accept Alipay payments that settle in a supported currency.

AMER: CA, US

EMEA: AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PT, RO, SE, SI, SK

APAC: AU, HK, JP, MY, NZ, SG

Customers in the following countries can use Alipay.

APAC: CN

### Payment support
Customer location: CN
Presentment currency: AUD, CAD, CHF, CNY, EUR, GBP, HKD, JPY, MYR, NZD, SGD, USD
Cross-border payments: Supported
Transaction limits: Minimum amount: 0.50 USD

Maximum amount: 999,999.99 USD
## Supported currencies

Your account must have a bank account for one of the following currencies. You can create Alipay payments in the currencies that map to your country. The default local currency for Alipay is `cny` and customers also see their purchase amount in `cny`.

| Currency | Country |
| --- | --- |
| `cny` | Any country |
| `aud` | Australia |
| `cad` | Canada |
| `chf` | Switzerland |
| `eur` | Austria, Belgium, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, Switzerland |
| `gbp` | Gibraltar, United Kingdom |
| `hkd` | Hong Kong |
| `jpy` | Japan |
| `myr` | Malaysia |
| `nzd` | New Zealand |
| `sgd` | Singapore |
| `usd` | Austria, Belgium, Bulgaria, Canada, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Gibraltar, Greece, Hong Kong, Hungary, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Portugal, Romania, Singapore, Slovakia, Slovenia, Spain, Sweden, United Kingdom, United States |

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

Alipay requires that you submit a refund within 90 days from the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). This is the maximum the payment method allows. Your return policy determines what you offer customers.

Refunds for Alipay payments are asynchronous and take up to 5 minutes to complete. You can’t cancel Alipay refunds.

#### Refund process 

Alipay refunds are never processed as reversals. Alipay handles the refund directly and returns the funds to the customer’s original payment source, which is either their Alipay balance or linked payment method. The customer sees the refund reflected in their Alipay account or funding source.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe sends a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event to notify you of the refund’s final status. Check the [Refund object](https://docs.stripe.com/api/refunds/object.md) status:

- `succeeded`: The refund succeeded.
- `failed`: Stripe returns the refund amount to your Stripe balance. You must refund the customer using another method.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting.

### Disputes 

Alipay requires customers to authenticate payments directly with the Alipay app, which reduces the risk of fraud and unrecognized transactions. As a result, Alipay doesn’t support the standard dispute process—customers can’t file a chargeback, and funds are never withdrawn from your Stripe balance because of a dispute.

If a customer contacts Alipay about a payment, they might be directed back to you. You can then issue a full or partial refund.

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
  ✓ Radar
  ✗ Terminal
  ✓ Connect
Checkout and the Hosted Invoice Page support one-time Alipay payments.

### Recurring payments 

Recurring payments through Invoicing, Checkout subscription or setup mode, and saving Alipay details for future payments require access to the Alipay recurring payments private preview. Access is invite-only and requires individual approval from Alipay. To request access, [contact Stripe Support](https://support.stripe.com/contact/email?topic=payment_apis).

## Customer experience 

#### 1. Select Alipay

The customer selects Alipay at checkout.

#### 2. Open Alipay

On mobile, the customer continues in the Alipay app or mobile website. On desktop, the customer signs in to Alipay or scans the displayed QR code with the Alipay app.

#### 3. Authorize the payment

The customer reviews the amount and exchange rate, then authorizes the payment in Alipay within 5 minutes.

#### 4. Return to the merchant

After the payment succeeds, the customer returns to the merchant page and sees the completed payment.

### Statement descriptors 

Stripe sends Alipay a merchant name and an order description as separate fields. When you provide a statement descriptor for the payment, Stripe uses it as the order description. Otherwise, Stripe uses your account-level statement descriptor.

Alipay controls how these fields appear in the customer’s Alipay transaction history and might localize, shorten, reformat, or omit them. Stripe doesn’t combine the fields into a fixed descriptor such as `ALIPAY*MERCHANT`.

Stripe can’t guarantee the descriptor shown by a linked bank or card issuer. That funding transaction occurs between the customer, Alipay, and the issuer, and might display Alipay, an Alipay processing entity, merchant information supplied by Alipay, or an issuer-specific value. Don’t promise that your Stripe legal name or statement descriptor will appear verbatim on the customer’s funding-source statement.

For Connect integrations, see [statement descriptors with Connect](https://docs.stripe.com/connect/statement-descriptors.md).

To reconcile an Alipay payment with Alipay’s records, expand or retrieve the PaymentIntent’s `latest_charge`, then read:

```text
payment_intent.latest_charge.payment_method_details.alipay.transaction_id
```

## Enable Alipay 

If you use Stripe front-end products, enable Alipay in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure Alipay as a payment method](https://docs.stripe.com/payments/alipay/accept-a-payment.md).

Alipay supports destination charges and separate charges and transfers. Connected accounts with standard Dashboard access can enable Alipay in the Dashboard.

For connected accounts without standard Dashboard access, the platform must request the `alipay_payments` capability. Requesting this capability through the API is in private preview. Before creating direct charges or using `on_behalf_of`, [contact Stripe Support](https://support.stripe.com/contact/email?topic=payment_apis) to request access.

<!-- Source URL: https://docs.stripe.com/payments/vipps -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Vipps payments

Learn about Vipps, a mobile wallet used by customers in Norway.

> Vipps is available in public preview for customer-authorized, one-time payments. Recurring payments and subscriptions aren’t included in this preview.

Vipps is a Norwegian mobile payment app. Customers select Vipps at checkout and authorize the payment in the Vipps app. Depending on the integration and device, authorization can involve a redirect to a Vipps-hosted page or the Vipps app. Stripe immediately reports whether the payment succeeded or failed.

You can accept Vipps on the [Hosted Invoice Page](https://docs.stripe.com/invoicing/hosted-invoice-page.md) for one-off invoices. Customers authorize each invoice payment in Vipps. Automatic off-session collection and the Customer Portal aren’t supported.

> #### Multicapture
> 
> With Vipps multicapture, you can capture a payment multiple times against a single authorization, such as when you fulfill separate shipments. Contact [Stripe support](https://support.stripe.com) to request access to the private preview.
Payment method family: Wallets
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
To accept Vipps payments, follow the [integration guide](https://docs.stripe.com/payments/vipps/accept-a-payment.md).

## Eligibility and availability 

### Account eligibility
Business location: AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HK, HR, HU, IE, IT, JP, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SG, SI, SK, US
Business model: ✗ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
### Restricted business categories 

In addition to Stripe’s [prohibited and restricted businesses](https://stripe.com/restricted-businesses), the following categories are specifically prohibited from using Vipps:

- Cryptocurrency exchanges and wallets
- Stock trade
- Gambling
- Betting
- Bonds
- Money transfers
- Debt collection
- Multi-level marketing and pyramid schemes

For more information about Vipps eligibility for your account, review your [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods) in the Dashboard. Review the [Vipps terms and conditions](https://vippsmobilepay.com/en-NO/terms-and-conditions) and [Vipps prohibited products and services](https://vippsmobilepay.com/en-NO/prohibited-services) for the provider’s current requirements.

Review the list of *merchant category codes* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) that are prohibited or restricted for Vipps.

- **Prohibited**: You can’t use this payment method with these MCCs.
- **Restricted**: You might be able to use this payment method with these MCCs, but you must provide additional information when you create the account.

| MCC | Description | Type |
| --- | --- | --- |
| 4829 | Money Orders - Wire Transfers | Prohibited |
| 6050 | Quasi Cash - Financial Institutions | Prohibited |
| 6051 | Cryptocurrency exchanges and wallets | Prohibited |
| 6211 | Security Brokers and Dealers | Prohibited |
| 6529–6530 | Description unavailable | Prohibited |
| 6534 | Description unavailable | Prohibited |
| 7321 | Credit Reporting Agencies | Prohibited |
| 7801 | Government Licensed On-line Casinos (On-Line Gambling) | Prohibited |
| 7995 | Betting and Casino Gambling | Prohibited |
| 9222 | Fines - Government Administrative Entities | Prohibited |
| 9223 | Bail and Bond Payments | Prohibited |
| 9754 | Gambling - Horse and Dog Racing, State Lottery | Prohibited |

Stripe accounts in the following countries can accept Vipps payments that settle in a supported currency.

AMER: [Preview] CA, [Preview] US

EMEA: [Preview] AT, [Preview] BE, [Preview] BG, [Preview] CH, [Preview] CY, [Preview] CZ, [Preview] DE, [Preview] DK, [Preview] EE, [Preview] ES, [Preview] FI, [Preview] FR, [Preview] GB, [Preview] GR, [Preview] HR, [Preview] HU, [Preview] IE, [Preview] IT, [Preview] LI, [Preview] LT, [Preview] LU, [Preview] LV, [Preview] MT, [Preview] NL, [Preview] NO, [Preview] PL, [Preview] PT, [Preview] RO, [Preview] SE, [Preview] SI, [Preview] SK

APAC: [Preview] AU, [Preview] HK, [Preview] JP, [Preview] SG

Customers in the following countries can use Vipps.

EMEA: NO

### Payment support
Customer location: NO
Presentment currency: DKK, EUR, GBP, NOK, SEK, USD
Cross-border payments: Supported
Transaction limits: Minimum amount depends on the settlement currency.
The minimum charge amount depends on your payout bank account’s settlement currency. For example, payments that settle in NOK must be at least 3.00 NOK. If Stripe converts the payment, the converted amount must meet the settlement currency’s minimum. See [minimum and maximum charge amounts](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts).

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
  ✗ Overcapture

Refunds:
  ✓ Full refunds
  ✓ Partial refunds

Disputes:
  ✓ Full disputes
  ✗ Partial disputes
### Refunds 

You can issue full, partial, and multiple refunds for a Vipps payment through the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). Vipps processes refunds almost immediately. The time for the refund to appear on the customer’s card depends on their bank.

If a card-funded Vipps refund is still eligible for cancellation under Stripe’s card-refund rules, you can cancel it in the Dashboard before it reaches the customer. Eligibility depends on the card refund’s settlement state and is available only for a short period.

#### Refund process 

When you submit a Vipps refund, Stripe sends the refund request to the underlying card network. Vipps doesn’t move the refunded funds. If the refund succeeds, the card network returns the funds to the card that funded the Vipps payment.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe sends a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event to notify you of the refund’s final status. Check the [Refund object](https://docs.stripe.com/api/refunds/object.md) status:

- `succeeded`: The refund succeeded.
- `failed`: Stripe returns the refund amount to your Stripe balance. You must refund the customer using another method.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting.

### Disputes 

Vipps payments can be disputed more than once. Each dispute is treated as an independent object, must be handled separately, and counts individually toward your dispute metrics.

#### Dispute process 

Vipps disputes are processed through the card network for the card that funded the payment. The disputed amount, any applicable dispute fee, the customer’s filing window, the evidence deadline, and the decision timing depend on the individual dispute. Review the case in the [Dashboard](https://dashboard.stripe.com/disputes) or retrieve the [Dispute object](https://docs.stripe.com/api/disputes/object.md) for the authoritative amount, fee, status, and deadlines.

#### Dispute notifications 

When Vipps disputes are opened, Stripe notifies you through:

- Email
- The [Stripe Dashboard](https://dashboard.stripe.com/disputes)
- A [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) event

Find the dispute reason and evidence submission deadline in the Dashboard. In the API, see `reason` and `evidence_details.due_by` on the [Dispute object](https://docs.stripe.com/api/disputes/object.md), respectively.

#### Responding to disputes 

Respond and submit evidence through Stripe’s [standard card-dispute process](https://docs.stripe.com/disputes/responding.md). Use the case-specific deadline shown in the Dashboard or in `evidence_details.due_by` on the [Dispute object](https://docs.stripe.com/api/disputes/object.md). Don’t rely on a fixed response period.

#### Dispute outcomes 

The outcome and decision timing are case-specific. If the dispute is resolved in your favor, Stripe returns the disputed amount according to the case outcome. If the customer prevails, the balance debit becomes permanent. Any applicable dispute fee is handled according to the merchant’s Stripe pricing arrangement. Stripe doesn’t support appeals for closed Vipps disputes.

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
  ✓ Subscriptions [1]
  ✓ Invoicing
  ✗ Customer Portal

Additional products:
  ✗ Managed Payments
  ✗ Radar
  ✗ Terminal
  ✓ Connect

1. Only supports send_invoice collection method.
Checkout doesn’t support Vipps in subscription mode or setup mode. Payment Links supports Vipps for one-time payment links created in the [Dashboard or with the API](https://docs.stripe.com/payment-links/create.md).

### BankAxept support 

Stripe doesn’t support the BankAxept card network. If a customer pays with a BankAxept-branded card, Stripe processes the payment on the Visa and Mastercard networks instead.

### Connect 

You can use [Stripe Connect](https://docs.stripe.com/connect/how-connect-works.md) with Vipps to process [direct charges](https://docs.stripe.com/connect/direct-charges.md), [destination charges](https://docs.stripe.com/connect/destination-charges.md), and [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md).

Connected accounts with access to the full Stripe Dashboard can enable Vipps in their [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods). To check whether a connected account has enabled Vipps, inspect `capabilities.vipps_payments` in the [Accounts API or webhooks](https://docs.stripe.com/api/accounts/object.md#account_object-capabilities-vipps_payments) and confirm that it’s `active`.

For connected accounts without full Stripe Dashboard access, see [enable payment methods for your connected accounts](https://docs.stripe.com/connect/account-capabilities.md). The connected account’s name is the name customers see during checkout and in the Vipps app.

## Fees 

Because Vipps payments use underlying card transactions, you pay Stripe’s standard card-processing fees and applicable taxes. Stripe deducts those amounts from each successful transaction.

The Vipps transaction surcharge isn’t deducted from the individual payment. Stripe aggregates these surcharges, bills them daily, and deducts the amount from your [Stripe balance](https://dashboard.stripe.com/balance).

Vipps fees appear as a separate entry on your monthly tax invoice. You can find monthly invoices in the [Dashboard](https://dashboard.stripe.com/settings/documents).

## Branding 

Your customer’s Vipps app displays the icon configured in your [Branding settings](https://docs.stripe.com/get-started/account/branding.md). If you haven’t configured an icon, the app displays a default icon instead.

## Customer experience 

#### 1. Select Vipps

The customer selects Vipps at checkout. With the Direct API integration, redirect the customer to the URL in next_action.redirect_to_url.url to authorize the payment.

#### 2. Enter a phone number

On desktop, a Vipps-hosted page prompts the customer to enter the phone number associated with their Vipps account. On mobile, the authorization URL can open the Vipps app directly.

#### 3. Authorize in Vipps

The customer approves the payment in the Vipps app. On desktop, the customer uses the app on their mobile device to approve the payment.

#### 4. Show the final result

After authorization, the customer returns to the integration's return_url. Stripe reports whether the payment succeeded or failed, and your integration displays the payment result.

### Statement descriptors 

Vipps payments use card statement descriptors. If you set `statement_descriptor` without `statement_descriptor_suffix`, Stripe uses that value for the underlying card transaction. Stripe can prepend your account’s descriptor when required by your account configuration or card-network rules. If you don’t provide a payment-specific descriptor, Stripe uses your account’s descriptor.

To append payment-specific text to your account’s shortened descriptor, use `statement_descriptor_suffix`. The complete card descriptor can contain up to 22 characters. Card issuers can truncate, reformat, or display business information differently.

Configure your account-level descriptor by following the [statement descriptor guidance](https://docs.stripe.com/get-started/account/statement-descriptors.md). If you use Connect, review [statement descriptors with Connect](https://docs.stripe.com/connect/statement-descriptors.md).

To find the order reference displayed to the customer in the Vipps app, retrieve the latest Charge associated with the PaymentIntent and read `payment_method_details.vipps.reference`. This order reference isn’t the provider transaction ID.

## Enable Vipps 

If you use Stripe front-end products, enable Vipps in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure Vipps as a payment method](https://docs.stripe.com/payments/vipps/accept-a-payment.md).

<!-- Source URL: https://docs.stripe.com/payments/mondu -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Mondu payments

Let your business customers pay in 30 days.

With [Mondu](https://www.mondu.ai/), your business customers can pay by invoice in 30 days. At checkout, customers go to Mondu’s website for a credit check and authorize the payment there. You get payment confirmation immediately and receive payouts on your standard payout schedule.
Payment method family: Buy now, pay later
Single-use or reusable: Single-use
Payment method activation: Immediate, subject to review
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
## Eligibility and availability 

To accept Mondu, your business must have access to the private preview and sell to other businesses.

### Account eligibility
Business location: AT, BE, CH, DE, DK, ES, FI, FR, GB, IT, NL, NO, PL, SE
Business model: ✓ B2B, ✗ B2C
Business category: View list of prohibited and restricted business categories
### Interested in getting early access to Mondu?

To learn more or get early access, enter your email address below. We'll work with you to determine your eligibility and add you to the waitlist if you qualify.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/mondu" \
  -d '{"email": "EMAIL", "preview": "monduinviteonly_preview"}'
```

To accept Mondu, your website must display a privacy policy. You must also meet the [Stripe account activation requirements](https://support.stripe.com/questions/business-website-for-account-activation-faq).

Stripe might review your account after activation to confirm eligibility.

You can contact [Stripe support](https://support.stripe.com/) to appeal any Mondu capability restrictions.

### Business locations and restrictions 

Check [which currencies you can accept in your business location](https://docs.stripe.com/payments/mondu.md#supported-currencies). Stripe’s [prohibited and restricted business rules](https://stripe.com/restricted-businesses) also apply. Mondu can prohibit other business categories.

### Buyer locations

Customers can use Mondu from the following countries in the corresponding currencies:

| Payment currency | Buyer locations |
| --- | --- |
| EUR | Austria, Belgium, Czech Republic, Denmark, Finland, France, Germany, Greece, Hungary, Ireland, Italy, the Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Spain, Sweden |
| GBP | United Kingdom (England and Wales only) |
| CHF | Switzerland |

Review the list of *merchant category codes* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) that are prohibited or restricted for Mondu.

- **Prohibited**: You can’t use this payment method with these MCCs.
- **Restricted**: You might be able to use this payment method with these MCCs, but you must provide additional information when you create the account.

| MCC | Description | Type |
| --- | --- | --- |
| 0780 | Landscaping Services | Prohibited |
| 1731 | Electrical Services | Prohibited |
| 1771 | Concrete Work Services | Prohibited |
| 2791 | Typesetting, Plate Making, and Related Services | Prohibited |
| 4011 | Railroads | Prohibited |
| 4111 | Commuter Transport, Ferries | Prohibited |
| 4112 | Passenger Railways | Prohibited |
| 4119 | Ambulance Services | Prohibited |
| 4121 | Taxicabs and Limousines | Prohibited |
| 4131 | Bus Lines | Prohibited |
| 4214 | Motor Freight Carriers and Trucking | Prohibited |
| 4215 | Courier Services | Prohibited |
| 4411 | Cruise Lines | Prohibited |
| 4457 | Boat Rentals and Leases | Prohibited |
| 4511 | Airlines, Air Carriers | Prohibited |
| 4582 | Airports, Flying Fields | Prohibited |
| 4723 | TUI Travel - Germany | Prohibited |
| 4784 | Tolls and Bridge Fees | Prohibited |
| 4814 | Telecommunication Services | Prohibited |
| 4816 | Computer Network Services | Prohibited |
| 4821 | Telegraph Services | Prohibited |
| 4829 | Money Orders - Wire Transfers | Prohibited |
| 4899 | Cable, Satellite, and Other Pay Television and Radio | Prohibited |
| 4900 | Utilities | Prohibited |
| 5013 | Motor Vehicle Supplies and New Parts | Prohibited |
| 5122 | Drugs, Drug Proprietaries, and Druggist Sundries | Prohibited |
| 5169 | Chemicals and Allied Products (Not Elsewhere Classified) | Prohibited |
| 5172 | Petroleum and Petroleum Products | Prohibited |
| 5271 | Mobile Home Dealers | Prohibited |
| 5521 | Car and Truck Dealers (Used Only) | Prohibited |
| 5551 | Boat Dealers | Prohibited |
| 5552 | Electric Vehicle Charging | Prohibited |
| 5561 | Motorcycle Shops, Dealers | Prohibited |
| 5571 | Motorcycle Shops and Dealers | Prohibited |
| 5592 | Motor Homes Dealers | Prohibited |
| 5598 | Snowmobile Dealers | Prohibited |
| 5599 | Miscellaneous Auto Dealers | Prohibited |
| 5681 | Furriers and Fur Shops | Prohibited |
| 5697 | Tailors, Alterations | Prohibited |
| 5912 | Drug Stores and Pharmacies | Prohibited |
| 5933 | Pawn Shops | Prohibited |
| 5935 | Wrecking and Salvage Yards | Prohibited |
| 5937 | Antique Reproductions | Prohibited |
| 5946 | Camera and Photographic Supply Stores | Prohibited |
| 5947 | Gift, Card, Novelty, and Souvenir Shops | Prohibited |
| 5960 | Direct Marketing - Insurance Services | Prohibited |
| 5962 | Direct Marketing - Travel | Prohibited |
| 5963 | Door-To-Door Sales | Prohibited |
| 5964 | Direct Marketing - Catalog Merchant | Prohibited |
| 5965 | Direct Marketing - Combination Catalog and Retail Merchant | Prohibited |
| 5967 | Adult Content and Services | Prohibited |
| 5968 | Direct Marketing - Subscription | Prohibited |
| 5972 | Stamp and Coin Stores | Prohibited |
| 5973 | Religious Goods Stores | Prohibited |
| 5976 | Orthopedic Goods - Prosthetic Devices | Prohibited |
| 5983 | Fuel Dealers (Non Automotive) | Prohibited |
| 5993 | Cigar Stores and Stands | Prohibited |
| 6010 | Manual Cash Disburse | Prohibited |
| 6011 | Financial Service | Prohibited |
| 6051 | Cryptocurrency exchanges and wallets | Prohibited |
| 6399 | Description unavailable | Prohibited |
| 6540 | Non-FI, Stored Value Card Purchase and Load | Prohibited |
| 7012 | Timeshares | Prohibited |
| 7033 | Trailer Parks, Campgrounds | Prohibited |
| 7210 | Laundry, Cleaning Services | Prohibited |
| 7211 | Laundries | Prohibited |
| 7217 | Carpet and Upholstery Cleaning | Prohibited |
| 7251 | Shoe Repair and Hat Cleaning | Prohibited |
| 7261 | Funeral Services, Crematories | Prohibited |
| 7273 | Dating and Escort Services | Prohibited |
| 7278 | Buying and Shopping Services | Prohibited |
| 7296 | Clothing Rental | Prohibited |
| 7321 | Credit Reporting Agencies | Prohibited |
| 7338 | Quick Copy, Repro, and Blueprint | Prohibited |
| 7342 | Exterminating Services | Prohibited |
| 7349 | Cleaning and Maintenance | Prohibited |
| 7375 | Information Retrieval Services | Prohibited |
| 7393 | Detective Agencies | Prohibited |
| 7394 | Equipment Rental | Prohibited |
| 7395 | Photo Developing | Prohibited |
| 7513 | Truck and Utility Trailer Rentals | Prohibited |
| 7519 | Recreational Vehicle Rentals | Prohibited |
| 7523 | Parking Lots, Garages | Prohibited |
| 7531 | Auto Body Repair Shops | Prohibited |
| 7534 | Tire Retreading and Repair | Prohibited |
| 7535 | Auto Paint Shops | Prohibited |
| 7542 | Car Washes | Prohibited |
| 7549 | Towing Services | Prohibited |
| 7623 | A/C, Refrigeration Repair | Prohibited |
| 7629 | Small Appliance Repair | Prohibited |
| 7631 | Watch and Jewelry Repair | Prohibited |
| 7699 | Miscellaneous Repair Shops | Prohibited |
| 7800 | Government-Owned Lotteries (US Region only) | Prohibited |
| 7801 | Government Licensed On-line Casinos (On-Line Gambling) | Prohibited |
| 7802 | Government-Licensed Horse and Dog Racing | Prohibited |
| 7832 | Motion Picture Theaters | Prohibited |
| 7841 | Video Tape Rental Stores | Prohibited |
| 7932 | Billiard and Pool Establishments | Prohibited |
| 7933 | Bowling Alleys | Prohibited |
| 7941 | Sports Clubs and Fields | Prohibited |
| 7994 | Video Game Arcades | Prohibited |
| 7995 | Betting and Casino Gambling | Prohibited |
| 7998 | Aquariums | Prohibited |
| 8031 | Osteopaths | Prohibited |
| 8042 | Optometrists, Ophthalmologist | Prohibited |
| 8043 | Opticians, Eyeglasses | Prohibited |
| 8049 | Chiropodists, Podiatrists | Prohibited |
| 8050 | Nursing and Personal Care | Prohibited |
| 8651 | Political Organizations | Prohibited |
| 8675 | Automobile Associations | Prohibited |
| 9211 | Court Costs | Prohibited |
| 9222 | Fines - Government Administrative Entities | Prohibited |
| 9223 | Bail and Bond Payments | Prohibited |
| 9399 | Government Services (Not Elsewhere Classified) | Prohibited |
| 9406 | Government-Owned Lotteries (Non-US region) | Prohibited |
| 9702 | Emergency Services (GCAS) | Prohibited |
| 9950 | Intra-Company Purchases | Prohibited |

Stripe accounts in the following countries can accept Mondu payments that settle in a supported currency.

EMEA: [Preview] AT, [Preview] BE, [Preview] CH, [Preview] DE, [Preview] DK, [Preview] ES, [Preview] FI, [Preview] FR, [Preview] GB, [Preview] IT, [Preview] NL, [Preview] NO, [Preview] PL, [Preview] SE

### Payment support

|  |
| **Presentment currencies** | CHF (Preview), EUR (Preview), GBP (Preview) |
| **Transaction limits** | Minimum amount: 0.50 in EUR, CHF, or GBPMaximum amount: 19,999.99 in EUR, CHF, or GBP |

### Currencies by business location 

Your business location determines which currencies you can accept. The default currency for Mondu is EUR.

| Payment currency | Business locations |
| --- | --- |
| EUR | Austria, Belgium, Denmark, Finland, France, Germany, Italy, the Netherlands, Norway, Poland, Spain, Sweden, Switzerland |
| CHF | Switzerland |
| GBP | United Kingdom |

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
  Submission window: 180 days
  Processing time: 5 minutes

Disputes:
  ✓ Full disputes
  ✗ Partial disputes
  Submission window: 120 days
### Refunds 

Mondu supports full and partial refunds up to 180 days after the purchase. Refunds are asynchronous and take up to 5 minutes to complete.

#### Tracking refunds 

Check the refund status on the payment in the Stripe Dashboard, or [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status`.

Stripe notifies you when a refund succeeds or fails through `refund.updated` or `refund.failed` webhook events. [Verify the webhook signature](https://docs.stripe.com/webhooks.md#verify-events) before acting on the event. Check the `status` of the [Refund object](https://docs.stripe.com/api/refunds/object.md):

- `succeeded`: The refund is complete.
- `failed`: Stripe returns the amount to your Stripe balance. Arrange another way to refund your customer.

### Disputes 

Customers have up to 120 calendar days from the date of purchase to file Mondu disputes.

#### Dispute process 

1. Customers have up to 120 calendar days from the purchase date to file a dispute. Reasons include suspected fraud, a duplicate payment, or a difference between the order total and the amount charged.
2. Stripe notifies you and withholds the disputed amount from your Stripe balance.
3. You [submit evidence](https://docs.stripe.com/payments/mondu.md#responding-to-disputes) within 15 calendar days of the dispute opening.
4. Mondu reviews the case and decides the [outcome](https://docs.stripe.com/payments/mondu.md#dispute-outcomes). You can’t appeal Mondu’s decision through Stripe’s dispute process.

#### Dispute notifications 

After a customer initiates a dispute, Stripe notifies you through:

- Email
- The Stripe Dashboard
- A `charge.dispute.created` event, if your integration receives webhooks. [Verify the webhook signature](https://docs.stripe.com/webhooks.md#verify-events) before acting on the event.

Open the dispute in the Stripe Dashboard to see the reason, or check the `reason` field on the [Dispute object](https://docs.stripe.com/api/disputes/object.md).

#### Responding to disputes 

You have 15 calendar days from the opening of the dispute to submit evidence. For the exact deadline, check the dispute in the Dashboard or read `evidence_details.due_by` on the [Dispute object](https://docs.stripe.com/api/disputes/object.md#dispute_object-evidence_details-due_by).

Submit evidence that you fulfilled or refunded the order through the [Dashboard](https://docs.stripe.com/disputes/responding.md) or the [API](https://docs.stripe.com/disputes/api.md). Evidence can include:

- Tracking ID
- Shipping date
- Record of purchase for intangible goods, such as an IP address or email receipt
- Record of purchase for services or physical goods, such as a phone number or proof of receipt
- Record of refund for a purchase you’ve already refunded

Include relevant details the customer provided at checkout so Mondu can match your evidence to the disputed order.

#### Dispute outcomes 

If Mondu decides in your favor, Stripe returns the disputed amount to your Stripe balance. If Mondu decides in the customer’s favor, the customer keeps the disputed amount. You can’t appeal Mondu’s decision through Stripe’s dispute process.

## Stripe product support 
Checkout UIs:
  ✗ Full page
  ✗ Payment Links
  ✗ Embedded form
  ✗ Payment Element
  ✗ Express Checkout Element
  ✗ Payment Method Messaging Element
  ✗ In-app payments

APIs:
  ✓ Checkout Sessions (Recommended)
  ✗ Payment Intents
  ✗ Payment Intents with setup_future_usage
  ✗ Setup Intents
  ✗ Off-session payments (Private preview)

Billing:
  ✗ Subscriptions
  ✗ Invoicing
  ✗ Customer Portal

Additional products:
  ✗ Managed Payments
  ✗ Radar
  ✗ Terminal
  ✗ Connect
### Integration guides

Choose a guide based on whether you already accept payments with Stripe.

#### Add Mondu to an existing integration 

[Enable Mondu](https://docs.stripe.com/payments/mondu.md#enablement), then follow the guide for your integration:

- [Accept Mondu with Checkout](https://docs.stripe.com/payments/mondu/accept-a-payment.md?payment-ui=checkout)
- [Accept Mondu with Elements](https://docs.stripe.com/payments/mondu/accept-a-payment.md?payment-ui=elements&api-integration=checkout)

#### Start a new integration 

- [Checkout quickstart](https://docs.stripe.com/checkout/quickstart.md)
- [Elements quickstart](https://docs.stripe.com/payments/quickstart.md)
- [Payment Links](https://docs.stripe.com/payment-links.md)

## Customer experience 

#### 1. Select Mondu

Customers select Mondu at checkout.

#### 2. Redirect to Mondu

Customers continue to Mondu’s website in their desktop or mobile browser. They don’t need a Mondu app.

#### 3. Authorize payment

Customers provide any missing business details and authorize the payment. They have about one hour before the payment attempt expires.

#### 4. Return to the confirmation page

With Stripe-hosted Checkout, customers return to the [confirmation page you configure](/payments/checkout/custom-success-page#success-url) after a successful payment. Use this page to show customers an order confirmation with their order details.

### Payment confirmation 

Mondu is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) payment method.

You get [immediate notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) of whether the payment succeeded or failed.

## Enable Mondu 

If you use Stripe front-end products, enable Mondu in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure Mondu as a payment method](https://docs.stripe.com/payments/mondu/accept-a-payment.md).

<!-- Source URL: https://docs.stripe.com/payments/upi -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# UPI payments

Learn about UPI, a common payment method in India.

UPI is a real-time payment system developed by the National Payments Corporation of India. UPI works by instantly transferring funds between two bank accounts.

Customers use their preferred banking or wallet app to authenticate and approve payments. On desktop, customers scan a QR code using their UPI app. On mobile, customers are redirected to their UPI app to complete the payment.

UPI supports both one-time payments and recurring payments through e-mandates (also known as [UPI AutoPay](https://docs.stripe.com/payments/upi/upi-autopay.md)). For recurring payments, customers authorize a mandate in their UPI app, which allows you to charge them automatically for future payments within the mandate terms.
Payment method family: Real-time payments
Single-use or reusable: Reusable
Payment method activation: Immediate
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
Pricing: https://stripe.com/en-us/pricing/local-payment-methods#upi
One-time payments and payments with a saved payment method when the customer is present confirm immediately. Off-session and recurring payments confirm asynchronously. Before a subsequent [UPI AutoPay](https://docs.stripe.com/payments/upi/upi-autopay.md) charge, Stripe or its payment partner sends a pre-debit notification and waits at least 24 hours before attempting the payment.

## Eligibility and availability 

### Account eligibility
Business location: AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SG, SI, SK, US
Business model: ✓ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
Review the list of *merchant category codes* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) that are prohibited or restricted for UPI.

- **Prohibited**: You can’t use this payment method with these MCCs.
- **Restricted**: You might be able to use this payment method with these MCCs, but you must provide additional information when you create the account.

| MCC | Description | Type |
| --- | --- | --- |
| 0742 | Veterinary Services | Restricted |
| 0763 | Agricultural Cooperative | Prohibited |
| 0780 | Landscaping Services | Restricted |
| 1520 | General Services | Restricted |
| 1711 | Heating, Plumbing, A/C | Prohibited |
| 1740 | Masonry, Stonework, and Plaster | Restricted |
| 1750 | Carpentry Services | Prohibited |
| 1761 | Roofing and Siding, Sheet Metal | Restricted |
| 1771 | Concrete Work Services | Restricted |
| 1799 | Special Trade Services | Restricted |
| 2741 | Miscellaneous Publishing and Printing | Restricted |
| 2791 | Typesetting, Plate Making, and Related Services | Restricted |
| 2842 | Specialty Cleaning | Restricted |
| 3357 | Hertz Car Rental | Restricted |
| 3390 | Dollar Rent-A-Car | Prohibited |
| 3395 | Thrifty Car Rental | Prohibited |
| 3509 | Marriott | Restricted |
| 4011 | Railroads | Restricted |
| 4111 | Commuter Transport, Ferries | Restricted |
| 4112 | Passenger Railways | Restricted |
| 4119 | Ambulance Services | Restricted |
| 4121 | Taxicabs and Limousines | Restricted |
| 4131 | Bus Lines | Restricted |
| 4214 | Motor Freight Carriers and Trucking | Restricted |
| 4225 | Public Warehousing and Storage | Restricted |
| 4411 | Cruise Lines | Restricted |
| 4457 | Boat Rentals and Leases | Restricted |
| 4468 | Marinas, Service and Supplies | Restricted |
| 4511 | Airlines, Air Carriers | Restricted |
| 4582 | Airports, Flying Fields | Restricted |
| 4722 | Travel Agencies, Tour Operators | Restricted |
| 4789 | Transportation Services (Not Elsewhere Classified) | Restricted |
| 4812 | Telecommunication Equipment and Telephone Sales | Restricted |
| 4814 | Telecommunication Services | Restricted |
| 4816 | Computer Network Services | Restricted |
| 4821 | Telegraph Services | Restricted |
| 4829 | Money Orders - Wire Transfers | Prohibited |
| 4899 | Cable, Satellite, and Other Pay Television and Radio | Restricted |
| 4900 | Utilities | Restricted |
| 5039 | Construction Materials (Not Elsewhere Classified) | Restricted |
| 5046 | Commercial Equipment (Not Elsewhere Classified) | Restricted |
| 5047 | Medical, Dental, Ophthalmic, and Hospital Equipment and Supplies | Restricted |
| 5051 | Metal Service Centers | Restricted |
| 5074 | Plumbing, Heating Equipment, and Supplies | Restricted |
| 5085 | Industrial Supplies (Not Elsewhere Classified) | Restricted |
| 5094 | Precious Stones and Metals, Watches and Jewelry | Restricted |
| 5099 | Durable Goods (Not Elsewhere Classified) | Restricted |
| 5122 | Drugs, Drug Proprietaries, and Druggist Sundries | Prohibited |
| 5131 | Piece Goods, Notions, and Other Dry Goods | Restricted |
| 5169 | Chemicals and Allied Products (Not Elsewhere Classified) | Prohibited |
| 5172 | Petroleum and Petroleum Products | Prohibited |
| 5193 | Florists Supplies, Nursery Stock, and Flowers | Restricted |
| 5199 | Nondurable Goods (Not Elsewhere Classified) | Restricted |
| 5211 | Lumber, Building Materials Stores | Restricted |
| 5231 | Glass, Paint, and Wallpaper Stores | Restricted |
| 5261 | Nurseries, Lawn and Garden Supply Stores | Restricted |
| 5271 | Mobile Home Dealers | Restricted |
| 5300 | Wholesale Clubs | Restricted |
| 5309 | Duty Free Stores | Restricted |
| 5310 | Discount Stores | Restricted |
| 5311 | Department Stores | Restricted |
| 5331 | Variety Stores | Restricted |
| 5399 | Miscellaneous General Merchandise | Restricted |
| 5411 | Grocery Stores, Supermarkets | Restricted |
| 5422 | Freezer and Locker Meat Provisioners | Prohibited |
| 5451 | Dairy Products Stores | Restricted |
| 5462 | Bakeries | Restricted |
| 5499 | Miscellaneous Food Stores | Restricted |
| 5521 | Car and Truck Dealers (Used Only) | Restricted |
| 5541 | Service Stations | Restricted |
| 5542 | Automated Fuel Dispensers | Restricted |
| 5551 | Boat Dealers | Restricted |
| 5552 | Electric Vehicle Charging | Prohibited |
| 5592 | Motor Homes Dealers | Restricted |
| 5598 | Snowmobile Dealers | Restricted |
| 5599 | Miscellaneous Auto Dealers | Restricted |
| 5651 | Family Clothing Stores | Restricted |
| 5681 | Furriers and Fur Shops | Restricted |
| 5697 | Tailors, Alterations | Restricted |
| 5698 | Wig and Toupee Stores | Restricted |
| 5699 | Miscellaneous Apparel and Accessory Shops | Restricted |
| 5713 | Floor Covering Stores | Restricted |
| 5718 | Fireplace, Fireplace Screens, and Accessories Stores | Restricted |
| 5719 | Miscellaneous Home Furnishing Specialty Stores | Restricted |
| 5735 | Record Stores | Restricted |
| 5811 | Caterers | Restricted |
| 5812 | Eating Places, Restaurants | Restricted |
| 5813 | Drinking Places | Restricted |
| 5814 | Fast Food Restaurants | Restricted |
| 5816 | Digital Goods – Games | Restricted |
| 5912 | Drug Stores and Pharmacies | Prohibited |
| 5921 | Package Stores-Beer, Wine, and Liquor | Prohibited |
| 5931 | Used Merchandise and Secondhand Stores | Restricted |
| 5932 | Antique Shops | Restricted |
| 5933 | Pawn Shops | Restricted |
| 5935 | Wrecking and Salvage Yards | Restricted |
| 5937 | Antique Reproductions | Restricted |
| 5944 | Jewelry Stores, Watches, Clocks, and Silverware Stores | Restricted |
| 5945 | Hobby, Toy, and Game Shops | Restricted |
| 5947 | Gift, Card, Novelty, and Souvenir Shops | Restricted |
| 5950 | Glassware, Crystal Stores | Restricted |
| 5960 | Direct Marketing - Insurance Services | Prohibited |
| 5965 | Direct Marketing - Combination Catalog and Retail Merchant | Prohibited |
| 5966 | Direct Marketing - Outbound Telemarketing | Restricted |
| 5968 | Direct Marketing - Subscription | Restricted |
| 5969 | Direct Marketing - Other | Restricted |
| 5971 | Art Dealers and Galleries | Restricted |
| 5973 | Religious Goods Stores | Restricted |
| 5976 | Orthopedic Goods - Prosthetic Devices | Restricted |
| 5983 | Fuel Dealers (Non Automotive) | Prohibited |
| 5992 | Florists | Restricted |
| 5993 | Cigar Stores and Stands | Prohibited |
| 5994 | News Dealers and Newsstands | Restricted |
| 5995 | Pet Shops, Pet Food, and Supplies | Restricted |
| 5996 | Swimming Pools Sales | Prohibited |
| 5998 | Tent and Awning Shops | Restricted |
| 5999 | Miscellaneous Specialty Retail | Restricted |
| 6012 | Financial Institutions | Restricted |
| 6050 | Quasi Cash - Financial Institutions | Prohibited |
| 6051 | Cryptocurrency exchanges and wallets | Prohibited |
| 6211 | Security Brokers and Dealers | Restricted |
| 6300 | Insurance Underwriting, Premiums | Restricted |
| 6513 | Real Estate Agents and Managers - Rentals | Restricted |
| 6540 | Non-FI, Stored Value Card Purchase and Load | Prohibited |
| 7011 | Hotels, Motels, and Resorts | Restricted |
| 7032 | Sporting and Recreation Camps | Restricted |
| 7033 | Trailer Parks, Campgrounds | Restricted |
| 7210 | Laundry, Cleaning Services | Restricted |
| 7211 | Laundries | Restricted |
| 7216 | Dry Cleaners | Restricted |
| 7217 | Carpet and Upholstery Cleaning | Restricted |
| 7221 | Photographic Studios | Restricted |
| 7230 | Barber and Beauty Shops | Restricted |
| 7261 | Funeral Services, Crematories | Prohibited |
| 7273 | Dating and Escort Services | Restricted |
| 7296 | Clothing Rental | Restricted |
| 7297 | Massage Parlors | Restricted |
| 7298 | Health and Beauty Spas | Restricted |
| 7299 | Miscellaneous General Services | Restricted |
| 7321 | Credit Reporting Agencies | Restricted |
| 7322 | Financial Service | Prohibited |
| 7338 | Quick Copy, Repro, and Blueprint | Restricted |
| 7342 | Exterminating Services | Restricted |
| 7361 | Employment and Temp Agencies | Restricted |
| 7393 | Detective Agencies | Restricted |
| 7394 | Equipment Rental | Restricted |
| 7395 | Photo Developing | Restricted |
| 7399 | Miscellaneous Business Services | Restricted |
| 7512 | Car Rental Agencies | Restricted |
| 7513 | Truck and Utility Trailer Rentals | Restricted |
| 7519 | Recreational Vehicle Rentals | Restricted |
| 7523 | Parking Lots, Garages | Restricted |
| 7534 | Tire Retreading and Repair | Restricted |
| 7535 | Auto Paint Shops | Restricted |
| 7538 | Auto Service Shops | Restricted |
| 7542 | Car Washes | Restricted |
| 7549 | Towing Services | Restricted |
| 7622 | Electronics Repair Shops | Restricted |
| 7623 | A/C, Refrigeration Repair | Restricted |
| 7629 | Small Appliance Repair | Restricted |
| 7631 | Watch and Jewelry Repair | Restricted |
| 7641 | Furniture Repair, Refinishing | Restricted |
| 7692 | Welding Repair | Restricted |
| 7699 | Miscellaneous Repair Shops | Restricted |
| 7829 | Picture and Video Production | Restricted |
| 7832 | Motion Picture Theaters | Restricted |
| 7841 | Video Tape Rental Stores | Restricted |
| 7911 | Dance Hall, Studios, Schools | Restricted |
| 7922 | Theatrical Ticket Agencies | Restricted |
| 7929 | Bands, Orchestras | Restricted |
| 7932 | Billiard and Pool Establishments | Restricted |
| 7933 | Bowling Alleys | Restricted |
| 7941 | Sports Clubs and Fields | Restricted |
| 7991 | Tourist Attractions and Exhibits | Restricted |
| 7992 | Golf Courses - Public | Restricted |
| 7993 | Video Amusement Game Supplies | Restricted |
| 7994 | Video Game Arcades | Restricted |
| 7996 | Amusement Parks and Carnivals | Restricted |
| 7997 | Country Clubs | Restricted |
| 7998 | Aquariums | Restricted |
| 7999 | Miscellaneous Recreation Services | Restricted |
| 8011 | Doctors | Restricted |
| 8031 | Osteopaths | Restricted |
| 8041 | Chiropractors | Restricted |
| 8049 | Chiropodists, Podiatrists | Restricted |
| 8050 | Nursing and Personal Care | Restricted |
| 8062 | Hospitals | Restricted |
| 8071 | Medical and Dental Labs | Restricted |
| 8099 | Medical Services | Restricted |
| 8111 | Legal Services, Attorneys | Restricted |
| 8211 | Elementary, Secondary Schools | Restricted |
| 8220 | Colleges, Universities | Restricted |
| 8241 | Correspondence Schools | Restricted |
| 8244 | Business and Secretarial Schools | Restricted |
| 8249 | Vocational and Trade Schools | Restricted |
| 8351 | Child Care Services | Restricted |
| 8398 | Charitable and Social Service Organizations - Fundraising | Restricted |
| 8641 | Civic, Social, Fraternal Associations | Restricted |
| 8651 | Political Organizations | Prohibited |
| 8661 | Religious Organizations | Prohibited |
| 8675 | Automobile Associations | Restricted |
| 8699 | Membership Organizations | Restricted |
| 8734 | Testing Laboratories | Restricted |
| 8999 | Professional Services | Restricted |
| 9222 | Fines - Government Administrative Entities | Prohibited |
| 9311 | Tax Payments - Government Agencies | Prohibited |
| 9399 | Government Services (Not Elsewhere Classified) | Prohibited |

Stripe accounts in the following countries can accept UPI payments that settle in a supported currency.

AMER: CA, US

EMEA: AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK

APAC: AU, SG

Customers in the following countries can use UPI.

APAC: IN

### Payment support
Customer location: IN
Presentment currency: INR
Cross-border payments: Supported
Transaction limits: Minimum amount: 1.00 INR

Maximum amount: 100,000.00 INR
UPI AutoPay recurring payments are limited to 15,000 INR per automatic charge. Learn more about [UPI AutoPay](https://docs.stripe.com/payments/upi/upi-autopay.md).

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
  Submission window: 60 days
  Processing time: 7 business days

Disputes:
  ✓ Full disputes
  ✗ Partial disputes
  Submission window: 90 days
### Refunds 

UPI requires that you submit a refund within 60 days from the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). This is the maximum the payment method allows. Your return policy determines what you offer customers.

Refunds for UPI payments are asynchronous and take up to 7 business days to complete. You can’t cancel UPI refunds.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe sends a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event to notify you of the refund’s final status. Check the [Refund object](https://docs.stripe.com/api/refunds/object.md) status:

- `succeeded`: The refund succeeded.
- `failed`: Stripe returns the refund amount to your Stripe balance. You must refund the customer using another method.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events came from Stripe. You can also use Stripe’s [public IP addresses](https://docs.stripe.com/ips.md) for network allowlisting.

### Disputes 

Customers have up to 90 calendar days from the date of purchase to file UPI disputes.

#### Dispute process 

1. **Dispute opened**: The customer opens a dispute through their bank. Stripe immediately withholds the disputed amount from your balance. You have 7 calendar days to submit evidence.
2. **Decision**: The customer’s bank reviews your evidence and issues a final decision within 30 calendar days of dispute creation.

#### Dispute notifications 

When UPI disputes are opened, Stripe notifies you through:

- Email
- The [Stripe Dashboard](https://dashboard.stripe.com/disputes)
- A [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) event

Find the dispute reason and evidence submission deadline in the Dashboard. In the API, see `reason` and `evidence_details.due_by` on the [Dispute object](https://docs.stripe.com/api/disputes/object.md), respectively.

#### Responding to disputes 

You have 7 calendar days from dispute creation to submit evidence.

For UPI disputes, submit all evidence in a single response. Relevant evidence can include timestamped service logs, delivery confirmation or proof of delivery, screenshots, access or email records, user-interaction logs, and the terms shown on your website.

You can submit evidence and manage UPI disputes in the [Dashboard](https://dashboard.stripe.com/disputes) or through the [Disputes API](https://docs.stripe.com/api/disputes/update.md).

- **Dashboard**: On the [Disputes page](https://dashboard.stripe.com/disputes), open the **Needs response** tab and select the disputed payment. Click **Counter dispute** to submit evidence, or **Accept dispute** to accept the loss.
- **API**: [Upload supporting files](https://docs.stripe.com/api/files/create.md), then include the returned file IDs in the `evidence` parameter when you [update the dispute](https://docs.stripe.com/api/disputes/update.md).

#### Dispute outcomes 

If the dispute is resolved in your favor, Stripe returns the disputed amount to your Stripe balance.

If the dispute is resolved in the customer’s favor, the balance charge becomes permanent.

You can submit evidence only once for a UPI dispute. Make sure to gather all necessary evidence before submitting because you can’t supplement it afterward.

### Mandates 

UPI supports recurring payments through e-mandates, also known as [UPI AutoPay](https://docs.stripe.com/payments/upi/upi-autopay.md). The buyer authorizes the mandate in their UPI app, allowing you to initiate future charges within the mandate terms.

#### What customers authorize 

The buyer authorizes recurring UPI debits up to the mandate amount and through its configured end date. UPI AutoPay payments are limited to 15,000 INR per automatic charge.

#### Collect mandates 

The buyer reviews and authorizes the mandate in their UPI app using their UPI PIN. UPI provides the standard authorization language. You can set `payment_method_options[upi][mandate_options][description]` to control the description the buyer sees during approval. Before a subsequent charge, Stripe or its payment partner handles the required pre-debit notification and waits at least 24 hours before attempting the payment.

#### Manage mandates 

Retrieve the [Mandate object](https://docs.stripe.com/api/mandates/object.md) and inspect `payment_method_details.upi` for UPI-specific details. The UPI hash can include `description` (the text shown to the customer), `amount_type` (`fixed` for an exact charge amount or `maximum` for an upper limit), `amount` (the authorized amount for future payments), and `end_date` (the mandate’s expiration timestamp). These fields are optional and might be absent on older mandates. Saved UPI PaymentMethods are visible in the Dashboard, but UPI mandate details aren’t currently shown there. Detaching a PaymentMethod and revoking its UPI mandate are independent—detaching the PaymentMethod doesn’t cancel or revoke the mandate.

#### Cancel mandates 

You can’t cancel a UPI mandate on the buyer’s behalf. To stop future use, don’t initiate additional charges. The buyer can cancel the mandate at any time in their UPI app. Stripe then sends a `mandate.updated` webhook event with the Mandate object’s `status` set to `inactive`.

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
## Customer experience 

#### 1. Choose UPI

The customer selects UPI in Checkout or the Payment Element.

#### 2. Open the UPI authorization flow

On desktop, the checkout page displays a QR code that the customer scans with their UPI app while the page remains open and waits for authorization. On mobile, the customer selects a UPI app and switches to it.

#### 3. Authorize the payment

The customer reviews the payment and enters their UPI PIN in the app. Customers have 5 minutes to complete the payment request on desktop or mobile.

#### 4. See payment status

After authorization, Stripe finalizes the payment. The desktop checkout page updates, and a mobile customer returns automatically to the checkout page, which displays the payment status. If the payment request expires, Stripe sends a `payment_intent.payment_failed` event.

### Statement descriptors 

UPI requires the buyer to always be shown the official legal name of the business they’re purchasing from. The buyer’s UPI app includes this legal business name in the transaction information it displays.

Most UPI apps display the statement descriptor set on the PaymentIntent. However, the exact format, placement, and combination of the legal business name and statement descriptor vary between UPI apps.

You can configure your account-level [statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md) in the Dashboard. For an individual UPI payment, you can provide `statement_descriptor` on the PaymentIntent to override the account-level descriptor.

For Connect destination charges without `on_behalf_of`, the UPI payment uses the platform’s statement descriptor. When you specify `on_behalf_of`, it uses the connected account’s statement descriptor. This selection doesn’t change UPI’s requirement to show the official legal name of the business the buyer is purchasing from.

## Enable UPI 

If you use Stripe front-end products, enable UPI in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure UPI as a payment method](https://docs.stripe.com/payments/upi/accept-a-payment.md).

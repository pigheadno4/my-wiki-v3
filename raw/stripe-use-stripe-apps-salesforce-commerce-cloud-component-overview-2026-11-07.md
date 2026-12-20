<!-- Source URL: https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/component-overview -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Install the Stripe app for Salesforce B2C Commerce Shopfront architecture

Learn about the Stripe app for Salesforce B2C Commerce Shopfront reference architecture.

Stripe [Payment Element](https://docs.stripe.com/payments/payment-element.md) modifies the default Commerce Cloud credit card collection and processing by using Stripe.js, a JavaScript library, to securely tokenize credit card data. Payments are then processed using the tokenized data, instead of raw credit card information.

During checkout, the cartridge creates a PaymentIntent for any new cards or alternate payment methods that a customer enters. This tokenized data generates a Stripe Charge at the point of purchase.

## Stripe.js

When customers enter credit card or other payment information on the storefront, Stripe.js tokenizes it in interactions between Stripe and the client (browser). Unmasked credit card data is therefore never sent to the Commerce Cloud servers.

## Stripe PaymentIntent

The [PaymentIntent](https://docs.stripe.com/api/payment_intents.md) workflow guides you through the process of collecting a payment from your customer. A PaymentIntent transitions through [multiple statuses](https://docs.stripe.com/payments/paymentintents/lifecycle.md) throughout its lifetime as it interfaces with Stripe.js to perform authentication flows and creates, at most, one successful charge.

The system creates a Stripe Charge (authorize or capture, based on Business Manager configuration) from a successfully created and submitted Basket. All Stripe Charges are created against a Stripe payment source.

## AVS auto-fail transactions

Site administrators can select from a variety of AVS statuses to auto fail an order. If the Stripe charge returns any of the selected statuses for either `address_line1_check` or `address_zip_check`, the order auto-fails and the Stripe charge reversed. You can also manage these settings in the Stripe Dashboard.

## Compatibility

Available since Commerce Cloud Platform Release 16.8, SFRA version 4.4. The cartridge is available for installation on storefronts that support both controller and SFRA SiteGenesis implementations.

## Privacy

Commerce Cloud doesn’t store any unmasked credit card data. The cartridge tokenizes all payment data within direct client-to-Stripe communications and obscures any sensitive credit card data before it arrives on the Commerce Cloud servers. Similarly, all credit card data that Commerce Cloud retrieves from the Stripe servers is either masked, tokenized, or both.

## See also

- [Install and configure](https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/implementation-guide.md)
- [User guide](https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/user-guide.md)

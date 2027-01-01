<!-- Source URL: https://docs.stripe.com/payments/jaywan -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Jaywan

Accept Jaywan debit card payments in the United Arab Emirates.

Jaywan is a domestic debit card network in the United Arab Emirates. Stripe supports online payments with Jaywan cards for eligible businesses in the UAE.

#### Payment method properties

- **Customer locations**

  United Arab Emirates

- **Presentment currency**

  AED

- **Payment method family**

  Cards

- **Payment method type**

  Debit and prepaid cards

- **Recurring payments**

  Yes

- **Payout timing**

  Standard payout timing applies

- **Connect support**

  Yes

- **Manual capture support**

  Yes

- **Multicapture support**

  No

- **Refunds and partial refunds**

  Yes

#### Business locations

Stripe accounts in the following country can accept Jaywan payments:

- AE

#### Product support

- Connect
- Checkout
- Payment Links
- Subscriptions
- Invoicing
- Elements

## Availability

Jaywan payments are available in private preview to selected Stripe businesses in the United Arab Emirates.

> Stripe is rolling out Jaywan support over time, and we aren’t accepting access requests during the preview.  If you have questions about eligibility, contact your Stripe account team.

## Accept Jaywan payments

If Stripe enables your account for the private preview, and your integration already [accepts card payments](https://docs.stripe.com/payments/accept-a-payment.md), you can accept Jaywan payments through your existing card integration. You don’t need to add a separate payment method integration.

## Identify Jaywan payments

To identify which network processed a payment, inspect the [Charge](https://docs.stripe.com/api/charges/object.md)’s [payment_method_details.card.network](https://docs.stripe.com/api/charges/object.md#charge_object-payment_method_details-card-network) property. A value of `jaywan` means Stripe processed the payment over the Jaywan network.

## Limitations

The Jaywan private preview has the following limitations:

- Stripe Terminal and other card-present payments aren’t supported.

## See also

- [Accept a payment](https://docs.stripe.com/payments/accept-a-payment.md)
- [Cards](https://docs.stripe.com/payments/cards.md)

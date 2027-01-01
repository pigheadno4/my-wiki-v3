<!-- Source URL: https://docs.stripe.com/payments/mx-installments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Mexico installments (meses sin intereses)

Learn about credit card payments using an installment plan.

Installments (meses sin intereses) are a type of credit card payment in Mexico that allows customers to split purchases over multiple billing statements. You receive the full amount (minus a fee) as if it were a normal charge, and the customer’s bank handles collecting the money over time.

Stripe supports installment payments for Stripe Mexico accounts using the Payment Intents and Payment Methods APIs, Checkout, Invoicing, Payment Element, Payment Links, and Terminal.

#### Payment method properties

- **Card issuing country**

  Mexico

- **Presentment currency**

  MXN

- **Payment confirmation**

  Customer-initiated

- **Payment method family**

  Cards

- **Recurring payments**

  Yes

- **Payout timing**

  Standard payout timing applies

- **Connect support**

  [Yes](https://docs.stripe.com/payments/mx-installments.md#connect-compatibility)

- **Dispute support**

  Yes

- **Manual capture support**

  Yes

- **Refunds / Partial refunds**

  Yes / yes

#### Business locations

Stripe accounts in Mexico can accept Mexico installment payments:

## Get started

Get started with accepting [installments](https://docs.stripe.com/payments/meses-sin-intereses/accept-a-payment.md).

## User experience 

In a [Stripe-hosted payment UI](https://docs.stripe.com/payments/meses-sin-intereses/accept-a-payment.md?platform=web&ui=checkout), the option to pay in installments only displays after a user enters a supported card number. Use a [test card number](https://docs.stripe.com/payments/meses-sin-intereses/accept-a-payment.md#testing) to test the functionality in the [Checkout Demo](https://checkout.stripe.dev/checkout). If you’ve built a custom payment UI using the [direct API](https://docs.stripe.com/payments/meses-sin-intereses/accept-a-payment.md?platform=web&ui=direct-api), we recommend you similarly collect the card number first, then display any available installment plans.

## Connect 

You can use [Stripe Connect](https://docs.stripe.com/connect/how-connect-works.md) with installments to process payments on behalf of connected accounts. As a platform, you can set the default installment configuration for your connected accounts in Mexico. Standard connected accounts can override these settings in the Dashboard.

## Connectors and plugins 

A variety of connectors and plugins that integrate with Stripe also support installments. These connectors provide no-code and low-code solutions for accepting a wide range of local payment methods using Stripe, including installments.

For example, the [latest version of the Stripe app for Adobe Commerce](https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/install.md#upgrade) has built-in support for accepting payments with installments. For information regarding setup instructions and features for specific plugins, contact the plugin developers directly.

If you use a plugin that doesn’t yet support installments, you can [contact our support team](https://support.stripe.com/) to let us know, and we’ll do our best to see if we can enable installments for that plugin.

## Fees 

When you accept a payment with installments, an additional fee is added to the standard credit card transaction fee. The fee varies according to the number of installments, or months, applied to the transaction. See [Mexico installment pricing](https://stripe.com/en-mx/pricing/local-payment-methods) for current fees.

| **Installment Plan Duration** | **Default Minimum Transaction Amount** |
| --- | --- |
| 3 months | 300.00 MXN |
| 6 months | 600.00 MXN |
| 9 months | 900.00 MXN |
| 12 months | 1,200.00 MXN |
| 18 months | 1,800.00 MXN |
| 24 months | 2,400.00 MXN |

## Requirements 

There are restrictions on which transactions and cards can use meses sin intereses. You don’t need to implement these rules yourself. Stripe automatically determines meses sin intereses eligibility after you set up the payment method.

- Stripe only supports installments for Stripe Mexico accounts.
- The payment method must be a credit card issued in Mexico.
- The card must be a consumer card–installments don’t support corporate cards.
- The card must be issued by one of our [supported issuers](https://docs.stripe.com/payments/mx-installments.md#supported-cards).
- The currency value must be MXN (pesos).
- The total payment amount must be above a [minimum transaction amount](https://docs.stripe.com/payments/mx-installments.md#fees). Stripe provides a minimum transaction amount based on the number of months in the plan selected. You can specify which installment plans you want to enable and define your own custom minimum and maximum transaction amounts by [configuring custom installment settings](https://docs.stripe.com/payments/meses-sin-intereses/accept-a-payment.md#custom-settings) in the Dashboard.

## Supported cards 

You can accept payments in Installments on cards from the following issuers:

**3, 6, 9, 12, 18, 24 monthly plans**

- American Express
- BBVA
- Nubank

**3, 6, 9, 12, 18 monthly plans**

- Afirme
- Banamex
- BanBajío
- Banca Mifel
- Banco Azteca
- Banco Invex
- Banco Multiva
- Banjercito
- Banorte
- Banregio
- Caja Morelia Valladolid
- CrediClub
- Efevoo Pay
- Falabella
- Hey Banco
- HSBC
- Inbursa
- Klar
- Konfio
- Liverpool
- NanoPay
- RappiCard
- Santander
- Scotiabank
- Suburbia

**3, 6, 9, 12 monthly plans**

- Banco Plata
- Bancoppel
- Didi
- Inbursa
- MercadoPago
- Revolut
- Stori
- Ualá

<!-- Source URL: https://docs.stripe.com/connect/embed-payment-method-settings -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Embed the payment methods settings component

Embed a payment methods settings component into your website.

After you integrate with [dynamic payment methods](https://docs.stripe.com/connect/manage-payment-methods.md), you can embed the payment methods settings component into your website to allow your users to manage their payment methods without the need to access the Stripe Dashboard.

The component uses the [Payment Method Configurations](https://docs.stripe.com/connect/multiple-payment-method-configurations.md) and [Account Capabilities](https://docs.stripe.com/connect/account-capabilities.md) APIs to capture your connected accounts’ payment method setting preferences. The component is a low-code, customizable alternative to building a custom payment method settings UI for your connected accounts.

## Enable dynamic payment methods

Follow the steps in [Manage payment methods for connected accounts](https://docs.stripe.com/connect/manage-payment-methods.md).

## Integrate with Connect embedded components

Learn more about embedded components and how to [integrate with Payment Method configurations](https://docs.stripe.com/connect/supported-embedded-components/payment-method-settings.md).

## Have your connected accounts enable payment methods

Your connected accounts can use the component to enable payment methods and provide compliance information without the need to access the Stripe Dashboard. If a connected account needs to provide additional compliance information to use a payment method, the component prompts them for the information and collects it up-front.

> We support the following payment methods in the embedded component:
> 
> - ACH Direct Debit
> - Affirm
> - Afterpay / Clearpay
> - Alipay
> - Amazon Pay
> - Apple Pay
> - Australia BECS Direct Debit
> - Bacs Direct Debit
> - Bancontact
> - BLIK
> - Boleto
> - Bizum
> - Canadian pre-authorized debits
> - Cards
> - Cartes Bancaires
> - Cash App Pay
> - EPS
> - FPX
> - Google Pay
> - GrabPay
> - iDEAL | Wero
> - JCB
> - Kakao Pay
> - Klarna
> - Konbini
> - Korean cards
> - Link
> - MobilePay
> - Multibanco
> - Naver Pay
> - NZ BECS Direct Debit
> - OXXO
> - PAYCO
> - Pay by Bank
> - PayNow
> - Pix
> - PromptPay
> - Przelewy24
> - Revolut Pay
> - Samsung Pay
> - Satispay
> - Scalapay
> - SEPA Direct Debit
> - TWINT
> - UPI
> - WeChat Pay
> - Zip

## See also

- [Connect integration guide](https://docs.stripe.com/connect/charges.md)
- [Manage payment methods for connected accounts](https://docs.stripe.com/connect/manage-payment-methods.md)

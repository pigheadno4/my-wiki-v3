<!-- Source URL: https://docs.stripe.com/payments/pay-by-bank -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Pay by Bank payments

Offer your customers in the UK and Europe the option to pay directly from their bank account.

Pay by Bank is a single-use payment method that allows customers to pay directly from their bank account instead of using a card.

Pay by Bank runs on banking infrastructure and takes advantage of [open banking APIs](https://www.openbanking.org.uk/what-is-open-banking). When a customer chooses Pay by Bank, they first select their bank and then approve the payment on their bank’s mobile app or web portal.

Pay by Bank is available by default for payments between 0.50 GBP and 10,000 GBP. If you want to accept Pay by Bank payments over that amount, contact us using the form at [Stripe support](https://support.stripe.com).

#### Payment method properties

- **Customer locations**

  (Generally available) Finland, Ireland, United Kingdom

  (Private preview) Belgium, France, Germany

  [Supported banks](https://docs.stripe.com/payments/pay-by-bank.md#supported-banks)

- **Presentment currency**

  EUR, GBP

- **Payment confirmation**

  Customer-initiated

- **Payment method family**

  Real-time payments

- **Recurring payments**

  [Private preview](https://docs.stripe.com/payments/pay-by-bank.md#recurring)

- **Payout timing**

  Standard payout timing applies

- **Connect support**

  [Yes](https://docs.stripe.com/payments/pay-by-bank.md#connect)

- **Dispute support**

  [No](https://docs.stripe.com/payments/pay-by-bank.md#disputes)

- **Manual capture support**

  No

- **Refunds / Partial refunds**

  [Yes / Yes](https://docs.stripe.com/payments/pay-by-bank.md#refunds)

## Sign up 

Pay by Bank for customers with bank accounts in Belgium, France, and Germany is in private preview. Request access to accept payments from these customers.

#### Business locations

Stripe accounts in the following countries can accept Pay by Bank payments with GBP and EUR currency settlement.

- AT
- AU
- BE
- BG
- CA
- CH
- CY
- CZ
- DE
- DK
- EE
- ES
- FI
- FR
- GB
- GR
- HK
- HR
- HU
- IE
- IT
- JP
- LI
- LT
- LU
- LV
- MT
- NL
- NO
- PL
- PT
- RO
- SE
- SG
- SI
- SK
- US

#### Product support

- Connect
- Payment Links
- Checkout1

- Elements2

1Not supported when using Checkout in subscription mode.2Express Checkout Element doesn’t support Pay by Bank.

> #### Availability
> 
> Customer location refers to the country where the customer’s bank account is held. Customers with UK bank accounts pay in GBP, while customers with bank accounts in the listed European countries pay in EUR. Belgium, France, and Germany require private-preview access. Your Stripe account must also be in a supported [business location](https://docs.stripe.com/payments/pay-by-bank.md?pm-info=business-locations).

### Interested in getting access to Pay by Bank in France and Germany?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/pay-by-bank" \
  -d '{"email": "EMAIL", "preview": "pay_by_bank_beta_preview"}'
```

## Supported banks 

Customers can pay with the following banks if their bank account is held in the listed country. Accounts with the same bank in other countries aren’t supported. At checkout, customers see the banks available for their payment.

### United Kingdom

- Bank of Scotland
- Barclays
- Coutts
- Danske Bank
- first direct
- Halifax
- HSBC
- Lloyds
- Monzo
- Nationwide
- NatWest
- Revolut
- Royal Bank of Scotland
- Santander
- TSB
- Ulster Bank

### Finland

- Aktia
- Ålandsbanken
- Danske Bank
- Nordea
- Oma SP
- OP
- Revolut
- S-Pankki
- Säästöpankki

### Ireland

- Bank of Ireland
- PTSB
- Revolut

### Belgium (Private preview)

- Argenta
- Belfius
- BNP Paribas Fortis
- CBC
- Fintro
- Hello bank!
- ING
- KBC
- KBC Brussels
- Revolut

### France (Private preview)

- Banque De Savoie
- Banque Populaire
- BNP Paribas
- BoursoBank
- Caisse d’Epargne
- CIC
- Crédit Agricole
- Crédit Mutuel
- Crédit Mutuel de Bretagne
- Crédit Mutuel du Sud Ouest
- Fortuneo
- Hello bank!
- La Banque Postale
- LCL
- Monabanq
- Revolut
- Société Générale

### Germany (Private preview)

- Comdirect
- Commerzbank
- Deutsche Bank
- DKB
- ING
- Postbank
- Revolut
- Santander
- Sparkasse
- Targo Bank
- Volksbanken Raiffeisenbanken

## Payment flow 
![](https://b.stripecdn.com/docs-statics-srv/assets/checkout.4af16ecfd4f0a3f4044c56d6100c4a42.svg)

Customer selects Pay by Bank at checkout
![](https://b.stripecdn.com/docs-statics-srv/assets/select-bank.8f253f020c5c5bd6f81ef281739fe9e2.svg)

Customer chooses bank and gets redirected
![](https://b.stripecdn.com/docs-statics-srv/assets/redirect.f6e6ccf58078e0a25815560086204c24.svg)

Customer enters account credentials
![](https://b.stripecdn.com/docs-statics-srv/assets/pincode-sms.d10a5a14a3a7e5d3c00942531f9143cd.svg)

Customer completes authorization process
![](https://b.stripecdn.com/docs-statics-srv/assets/redirect-success.740e23b33b6f52a746e8ec50285e2805.svg)

Customer is notified that payment is complete
![](https://b.stripecdn.com/docs-statics-srv/assets/success.1ee3b6d34d944693e654e84f6d1be9f3.svg)

Customer returns back to business’s site for payment confirmation

## Get started 

You don’t have to integrate Pay by Bank and other payment methods individually. If you use our front-end products, Stripe automatically determines the most relevant payment methods to display. Go to the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods) and enable Pay by Bank. To get started with one of our hosted UIs, follow a quickstart:

- [Checkout](https://docs.stripe.com/checkout/quickstart.md): Our prebuilt, hosted checkout page.
- [Elements](https://docs.stripe.com/payments/quickstart.md): Our drop-in UI components.

If you prefer to manually list payment methods, learn how to [manually configure Pay by Bank as a payment](https://docs.stripe.com/payments/pay-by-bank/accept-a-payment.md).

## Refunds

You can refund Pay by Bank payments for up to 730 days (2 years) after the original payment. You can refund part of the original payment or the entire amount of the original payment. Refunds are free of charge but the processing fees for the original payment are non-refundable.

Stripe sends the refund back to the same bank account that initiated the payment. We notify you of the final refund status using the `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event. When a refund succeeds, the status of the [Refund](https://docs.stripe.com/api/refunds/object.md) object transitions to `succeeded`.

A refund can fail if the customer’s bank can’t process it correctly (for example, the bank account is closed). If a refund fails, the status of the Refund object transitions to `failed`. We’ll return the amount of the refund to your Stripe balance. You’ll then need to arrange an alternative way of providing your customer with a refund.

## Disputes

Pay by Bank payments have a low risk of fraud or unrecognized payments because the customer must authenticate the payment in their banking app. As a result, no dispute process exists that can result in a chargeback and funds being withdrawn from your Stripe account simply due to a failure to provide adequate goods or services.

## Handling late bank transfers

Occasionally, a Pay by Bank payment can be authorized, but Stripe doesn’t receive the funds from the customer’s bank within the expected settlement window. When this happens, the payment fails with the error code `payment_method_provider_timeout`.

In the rare event that the customer’s funds arrive after the payment has already failed, Stripe automatically returns the funds to the customer.

## Pay by Bank Recurring (Private preview) 

Pay by Bank Recurring is now available in private. It combines an initial Pay by Bank payment with a [Bacs Direct Debit](https://docs.stripe.com/payments/bacs-debit.md) mandate for recurring payments.

During the private preview, you can use Pay by Bank Recurring with Stripe Elements, Checkout, Invoicing, Subscriptions, and Payment Links. You can also use it with the Payment Intents API and the Setup Intents API.

**Benefits**

- **Instant first payment**: Confirm the initial payment immediately, saving 7 business days compared to Bacs Direct Debit.
- **Faster payouts**: Receive the initial payout within 3 business days, saving 4 business days.
- **Fewer disputes**: The initial payment is strongly authenticated and can’t be disputed.
- **Instant bank verification**: Verify account ownership and the account holder’s name immediately.

Sign in to Stripe to request access to the Pay by Bank Recurring private preview.

## Connect

You can use [Stripe Connect](https://docs.stripe.com/connect/how-connect-works.md) with Pay by Bank to process payments on behalf of a connected account. Connect users can use Pay by Bank with the following charge types:

- [Direct](https://docs.stripe.com/connect/direct-charges.md)
- [Destination](https://docs.stripe.com/connect/destination-charges.md)
- [Separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md)

### Enable Pay by Bank for connected accounts that use the Stripe Dashboard

Connected accounts that use the Stripe Dashboard can enable Pay by Bank in their [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods) in the Dashboard. To check which accounts have enabled Pay by Bank, use the `capabilities` hash in our [accounts webhooks or APIs](https://docs.stripe.com/api/accounts/object.md#account_object-capabilities-pay_by_bank_payments) to see if the `pay_by_bank_payments` capability is set to `active`.

### Enable Pay by Bank for connected accounts that use the Express Dashboard or a dashboard that isn’t hosted by Stripe

To onboard connected accounts that use the Express Dashboard or a dashboard that isn’t hosted by Stripe, request the `pay_by_bank_payments` capability using the [Capabilities API](https://docs.stripe.com/api/capabilities.md) For more details, follow the instructions to [enable payment methods for your connected accounts](https://docs.stripe.com/connect/account-capabilities.md).

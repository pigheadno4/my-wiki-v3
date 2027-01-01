<!-- Source URL: https://developer.paypal.com/payment-methods.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Payment methods
description: Review supported alternative payment methods, including iDEAL and
  Bancontact, with country, currency, and refund details.
---

# Payment methods (/payment-methods)



Choose which alternative payment methods to offer by comparing their types, behaviors, and supported countries and currencies.

With payment methods, buyers across the globe can pay with their bank accounts, wallets, and other local payment methods. For example, a buyer in the Netherlands might want to pay using iDEAL, which more than half of buyers in the Netherlands use for online purchases. A buyer in Belgium on the same website might want to pay using Bancontact, a popular payment method there.

Integrate payment methods so you can:

* Present the payment methods that you want to offer.
* Customize the experience for collecting buyer information.
* Check out buyers who pay with a payment method in as few steps as possible.

> **Info:** **Note:** Inform your buyers that PayPal is processing the payment by implementing one of the following options:
>
> 1. Include the following text and a link to the PayPal privacy notice at checkout: "By paying with your card, you acknowledge that your data will be processed by PayPal subject to the PayPal Privacy Statement available at PayPal.com."
> 2. Include the following language in your privacy notice, which must be shown before payment: "We use PayPal for payments and other services. If you wish to use one of these services and pay on our website, PayPal may collect the personal data you provide, such as payment and other identifying information. PayPal uses this information to operate and improve the services it provides to us and others, including for fraud detection, harm and loss prevention, authentication, analytics related to the performance of its services, and to comply with applicable legal requirements. The processing of this information will be subject to the PayPal Privacy Statement available at PayPal.com."

## Payment category [#payment-category]

PayPal supports the following types of alternative payment methods (APMs):

| Payment type     | Description                                                                                                                                                                                                     |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Bank redirect    | Buyers use their bank account to pay online. PayPal redirects the buyer to their bank's website or mobile app during checkout to securely complete the payment.                                                 |
| Direct banking   | Buyers transfer money over traditional banking rails. Transfers can take seconds or several business days, depending on the interbank payment system.                                                           |
| Voucher          | Buyers complete online payments at authorized in-person locations, such as convenience stores or ATMs. Buyers receive a voucher at checkout that they take to a participating location to complete the payment. |
| Digital wallets  | Buyers complete online payments using an app on their mobile device. Most digital wallets use biometrics to authenticate payments online, which increases conversion rates and reduces fraud.                   |
| Deferred payment | Buyers defer the payment for their order. This form of payment is also called Buy Now, Pay Later. Merchants are paid upfront and the buyer pays in full or by installments at a later date.                     |

## Payment method behaviors [#payment-method-behaviors]

PayPal defines each APM by the following behaviors:

### Payment type [#payment-type]

* **Push payment:** The buyer sends money to a payee.

* **Pull payment:** The buyer authorizes the payee to debit funds from the buyer's account.

#### Examples [#examples]

* **Bank transfers** are a type of push payment. The buyer gives explicit instructions to their bank, such as the amount and destination of the payment.

* **Direct debits** are a type of pull payment. The payee asks their bank to pull an amount from the buyer's bank account. In this instance, the payee controls the amount and destination, not the buyer.

### Funds availability [#funds-availability]

* **Instant availability:** A near-immediate or immediate transfer of funds between buyer and payee.

* **Delayed availability:** The movement of funds is delayed between payment initiation and completion.

#### Examples [#examples-1]

* **Bank transfers** in some countries have an instant payment infrastructure that supports near real-time transfers. Examples include Faster Payment Service (FPS) in the UK and SEPA Instant Credit Transfers in the EU.

* **Voucher**-based payments aren't instant. The funds are available immediately, but the transaction isn't instant because the buyer uses the voucher later. For example, buyers who pay with Boleto receive a voucher online and complete the payment offline by scanning the voucher and paying in person at an authorized location, such as a convenience store or an ATM.

### Buyer flow [#buyer-flow]

* **Direct:** The buyer chooses a payment method during checkout on the seller's checkout page.

* **Actions**

  * **Redirect:** The payment flow redirects the buyer from the seller's checkout page to the payment method's own experience to confirm the payment.

  * **Offline:** The buyer must complete an additional action, such as paying offline or scanning a QR code.

#### Examples [#examples-2]

* **Redirect**-based payment methods like iDEAL redirect the buyer to the native online banking environment of their own bank to log in and approve the payment. The buyer returns to the seller's checkout page after approving the payment.

* Automated clearing house (ACH) transfers are a **direct** payment method that a buyer can use during checkout. The buyer stays on the same checkout page for the full journey to complete the payment.

* Boleto is an **offline** payment method that requires the buyer to pay for a voucher at an authorized location.

> **Note:** **Important:** Instant and delayed funds availability are payment method behaviors. Instant and delayed disbursements help multiparty partners [hold funds before disbursing to sellers](/platforms/checkout/delayed-disbursement/), but aren't payment method behaviors.

## Available payment methods [#available-payment-methods]

| Payment method                         | Payment type                                      | Payment flow | Countries                                                                                                                                                 | Seller country                                                                                                          | Currencies                                                                   | Minimum amount | Refunds         |
| -------------------------------------- | ------------------------------------------------- | ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | -------------- | --------------- |
| American Express                       | credit card                                       | N/A          | [PayPal Checkout](https://www.paypal.com/webapps/mpp/country-worldwide) country support,<br /> [Expanded Checkout](/expanded/eligibility) country support | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [Apple Pay](/v5/apple-pay/integrate)   | push                                              | direct       | [Country list](/v5/apple-pay/integrate#supported-countries-and-currencies)                                                                                | N/A                                                                                                                     | [Currency list](/v5/apple-pay/integrate#supported-countries-and-currencies)  | 1 `USD`        | Up to 180 days  |
| [Bancontact](/bancontact)              | bank redirect                                     | redirect     | `BE`                                                                                                                                                      | N/A                                                                                                                     | `EUR`                                                                        | 1 `EUR`        | Within 180 days |
| [BLIK](/blik)                          | bank redirect                                     | redirect     | `PL`                                                                                                                                                      | N/A                                                                                                                     | `PLN`                                                                        | 1 `PLN`        | Within 180 days |
| Discover                               | credit card                                       | N/A          | [PayPal Checkout](https://www.paypal.com/webapps/mpp/country-worldwide) country support,<br /> [Expanded Checkout](/expanded/eligibility) country support | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [eps](/eps)                            | bank redirect                                     | redirect     | `AT`                                                                                                                                                      | N/A                                                                                                                     | `EUR`                                                                        | 1 `EUR`        | Within 180 days |
| [Google Pay](/v5/google-pay/integrate) | push                                              | direct       | [Country list](/v5/google-pay/integrate#supported-countries-and-currencies)                                                                               | N/A                                                                                                                     | [Currency list](/v5/google-pay/integrate#supported-countries-and-currencies) | 1 `USD`        | Up to 180 days  |
| [iDEAL](/ideal)                        | bank redirect                                     | redirect     | `NL`                                                                                                                                                      | N/A                                                                                                                     | `EUR`                                                                        | 0.01 `EUR`     | Within 180 days |
| Mastercard                             | credit card                                       | N/A          | [PayPal Checkout](https://www.paypal.com/webapps/mpp/country-worldwide) country support,<br /> [Expanded Checkout](/expanded/eligibility) country support | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [Multibanco](/multibanco)              | voucher                                           | redirect     | `PT`                                                                                                                                                      | N/A                                                                                                                     | `EUR`                                                                        | N/A            | N/A             |
| [MyBank](/mybank)                      | bank redirect                                     | redirect     | `IT`                                                                                                                                                      | N/A                                                                                                                     | `EUR`                                                                        | N/A            | Within 180 days |
| [Pay Later](/pay-later/overview)       | loan                                              | N/A          | `AU` <br /> `FR` <br /> `DE` <br /> `IT` <br /> `ES` <br /> `GB` <br /> `US`                                                                              | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [Pay upon Invoice](/pay-upon-invoice)  | deferred payment                                  | direct       | `DE`                                                                                                                                                      | N/A                                                                                                                     | `EUR`                                                                        | 5 `EUR`        | Within 180 days |
| [PayPal](/checkout)                    | digital wallet                                    | N/A          | [Country support](https://www.paypal.com/webapps/mpp/country-worldwide)                                                                                   | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [PayPal Credit](/checkout)             | revolving line of credit similar to a credit card | N/A          | `US` <br /> `GB`                                                                                                                                          | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [Przelewy24](/przelewy24)              | bank redirect                                     | redirect     | `PL`                                                                                                                                                      | N/A                                                                                                                     | `PLN`<br />`EUR`                                                             | 1 `PLN`        | Within 180 days |
| [Trustly](/trustly)                    | bank redirect                                     | redirect     | `AT`,`DE`,`DK`,<br />`EE`,`ES`,`FI`,<br />`GB`,`LT`,`LV`,<br />`NL`,`NO`,`SE`                                                                             | `AT`,`DE`,`DK`,<br />`EE`,`ES`,`FI`,<br />`GB`,`LT`,`LV`,<br />`NL`,`NO`,`SE`                                           | `EUR`, `DKK`, `SEK`,<br />`GBP`, `NOK`                                       | 0.01 `EUR`     | Up to 365 days  |
| [Venmo](/v5/venmo/overview)            | digital wallet                                    | N/A          | `US`                                                                                                                                                      | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [Verkkopankki](/verkkopankki)          | bank redirect                                     | redirect     | `FI`                                                                                                                                                      | 33 countries                                                                                                            | `EUR`                                                                        | none           | Within 14 days  |
| Visa                                   | credit card                                       | N/A          | [PayPal Checkout](https://www.paypal.com/webapps/mpp/country-worldwide) country support,<br /> [Expanded Checkout](/expanded/eligibility) country support | N/A                                                                                                                     | N/A                                                                          | N/A            | Yes             |
| [AliPay](/alipay/)                     | digital wallet                                    | redirect     | `CN`                                                                                                                                                      | `CN`                                                                                                                    | `AUD`,`CAD`,`EUR`,<br />`GBP`,`HKD`,`NZD`,<br />`SGD`,`USD`                  | N/A            | Within 360 days |
| [Boleto Bancário](/boleto-bancario)    | voucher                                           | redirect     | `BR`                                                                                                                                                      | `BR`                                                                                                                    | `BRL`                                                                        | N/A            | N/A             |
| [Grabpay](/grabpay)                    | digital wallet                                    | redirect     | `SG`                                                                                                                                                      | `SG`                                                                                                                    | `SGD`                                                                        | N/A            | Within 365 days |
| [OxxoPay](/oxxopay)                    | voucher                                           | redirect     | `MX`                                                                                                                                                      | [Seller countries](/oxxopay#eligibility)                                                                                | `MXN`                                                                        | 1 `MXN`        | Within 365 days |
| [Satispay](/satispay)                  | digital wallet                                    | redirect     | `AT`,`BE`,`CY`,<br />`EE`,`FI`,`FR`,<br />`DE`,`GR`,`IE`,<br />`IT`,`LV`,`LT`,<br />`LU`,`MT`,`SM`,<br />`SK`,`SI`,`ES`                                   | `AT`,`BE`,`CY`,<br />`EE`,`FI`,`FR`,<br />`DE`,`GR`,`IE`,<br />`IT`,`LV`,`LT`,<br />`LU`,`MT`,`SM`,<br />`SK`,`SI`,`ES` | `EUR`                                                                        | N/A            | Within 90 days  |

 

> **Warning:** PayPal no longer supports giropay payments as of July 1, 2024. Offer your buyers PayPal wallet and other payment methods. [Learn more](https://www.paypal.com/cshelp/article/giropay-deprecation-help1183).
>
> PayPal no longer supports Sofort payments as of April 19, 2024. Offer your buyers PayPal wallet and other payment methods. [Learn more](https://www.paypal.com/cshelp/article/sofort-deprecation-help1145).

## Next steps [#next-steps]

Choose a payment method from the table to integrate.

> **Info:** Payment methods
>
> See the Payment methods page for a list of currently supported payment methods.

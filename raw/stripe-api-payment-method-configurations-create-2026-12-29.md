<!-- Source URL: https://docs.stripe.com/api/payment_method_configurations/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a payment method configuration

Creates a payment method configuration

## Request

```curl
curl https://api.stripe.com/v1/payment_method_configurations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "name=Buy Now Pay Laters"
```

### Response

```json
{
  "id": "pmc_abcdef",
  "object": "payment_method_configuration",
  "acss_debit": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "active": true,
  "affirm": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "afterpay_clearpay": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "alipay": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "apple_pay": {
    "available": true,
    "display_preference": {
      "overridable": null,
      "preference": "on",
      "value": "on"
    }
  },
  "bancontact": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "card": {
    "available": true,
    "display_preference": {
      "overridable": null,
      "preference": "on",
      "value": "on"
    }
  },
  "cartes_bancaires": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "eps": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "giropay": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "google_pay": {
    "available": true,
    "display_preference": {
      "overridable": null,
      "preference": "on",
      "value": "on"
    }
  },
  "ideal": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "is_default": true,
  "klarna": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "link": {
    "available": true,
    "display_preference": {
      "overridable": null,
      "preference": "on",
      "value": "on"
    }
  },
  "livemode": false,
  "name": "Default",
  "p24": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "sepa_debit": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "sofort": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "us_bank_account": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  },
  "wechat_pay": {
    "available": false,
    "display_preference": {
      "overridable": null,
      "preference": "off",
      "value": "off"
    }
  }
}
```

## Parameters

- [`acss_debit`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=acss_debit) (object, optional)
  Canadian pre-authorized debit payments, check this [page](https://docs.stripe.com/payments/acss-debit.md) for more details like country availability.

- [`affirm`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=affirm) (object, optional)
  [Affirm](https://www.affirm.com/) gives your customers a way to split purchases over a series of payments. Depending on the purchase, they can pay with four interest-free payments (Split Pay) or pay over a longer term (Installments), which might include interest. Check this [page](https://docs.stripe.com/payments/affirm.md) for more details like country availability.

- [`afterpay_clearpay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=afterpay_clearpay) (object, optional)
  Afterpay gives your customers a way to pay for purchases in installments, check this [page](https://docs.stripe.com/payments/afterpay-clearpay.md) for more details like country availability. Afterpay is particularly popular among businesses selling fashion, beauty, and sports products.

- [`alipay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=alipay) (object, optional)
  Alipay is a digital wallet in China that has more than a billion active users worldwide. Alipay users can pay on the web or on a mobile device using login credentials or their Alipay app. Alipay has a low dispute rate and reduces fraud by authenticating payments using the customer’s login credentials. Check this [page](https://docs.stripe.com/payments/alipay.md) for more details.

- [`alma`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=alma) (object, optional)
  Alma is a Buy Now, Pay Later payment method that offers customers the ability to pay in 2, 3, or 4 installments.

- [`amazon_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=amazon_pay) (object, optional)
  Amazon Pay is a wallet payment method that lets your customers check out the same way as on Amazon.

- [`apple_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=apple_pay) (object, optional)
  Stripe users can accept [Apple Pay](https://stripe.com/payments/apple-pay) in iOS applications in iOS 9 and later, and on the web in Safari starting with iOS 10 or macOS Sierra. There are no additional fees to process Apple Pay payments, and the [pricing](https://stripe.com/pricing) is the same as other card transactions. Check this [page](https://docs.stripe.com/apple-pay.md) for more details.

- [`apple_pay_later`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=apple_pay_later) (object, optional)
  Apple Pay Later, a payment method for customers to buy now and pay later, gives your customers a way to split purchases into four installments across six weeks.

- [`au_becs_debit`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=au_becs_debit) (object, optional)
  Stripe users in Australia can accept Bulk Electronic Clearing System (BECS) direct debit payments from customers with an Australian bank account. Check this [page](https://docs.stripe.com/payments/au-becs-debit.md) for more details.

- [`bacs_debit`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=bacs_debit) (object, optional)
  Stripe users in the UK can accept Bacs Direct Debit payments from customers with a UK bank account, check this [page](https://docs.stripe.com/payments/payment-methods/bacs-debit.md) for more details.

- [`bancontact`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=bancontact) (object, optional)
  Bancontact is the most popular online payment method in Belgium, with over 15 million cards in circulation. [Customers](https://docs.stripe.com/api/customers.md) use a Bancontact card or mobile app linked to a Belgian bank account to make online payments that are secure, guaranteed, and confirmed immediately. Check this [page](https://docs.stripe.com/payments/bancontact.md) for more details.

- [`billie`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=billie) (object, optional)
  Billie is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) payment method that offers businesses Pay by Invoice where they offer payment terms ranging from 7-120 days. Customers are redirected from your website or app, authorize the payment with Billie, then return to your website or app. You get [immediate notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) of whether the payment succeeded or failed.

- [`bizum`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=bizum) (object, optional)
  To enable Bizum, buyers need a Spanish IBAN from a bank connected to Bizum. Within their banking app, they can enable Bizum and link their mobile number to their IBAN.

- [`blik`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=blik) (object, optional)
  BLIK is a [single use](https://docs.stripe.com/payments/payment-methods.md#usage) payment method that requires customers to authenticate their payments. When customers want to pay online using BLIK, they request a six-digit code from their banking application and enter it into the payment collection form. Check this [page](https://docs.stripe.com/payments/blik.md) for more details.

- [`boleto`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=boleto) (object, optional)
  Boleto is an official (regulated by the Central Bank of Brazil) payment method in Brazil. Check this [page](https://docs.stripe.com/payments/boleto.md) for more details.

- [`card`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=card) (object, optional)
  Cards are a popular way for consumers and businesses to pay online or in person. Stripe supports global and local card networks.

- [`cartes_bancaires`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=cartes_bancaires) (object, optional)
  Cartes Bancaires is France’s local card network. More than 95% of these cards are co-branded with either Visa or Mastercard, meaning you can process these cards over either Cartes Bancaires or the Visa or Mastercard networks. Check this [page](https://docs.stripe.com/payments/cartes-bancaires.md) for more details.

- [`cashapp`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=cashapp) (object, optional)
  Cash App is a popular consumer app in the US that allows customers to bank, invest, send, and receive money using their digital wallet. Check this [page](https://docs.stripe.com/payments/cash-app-pay.md) for more details.

- [`crypto`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=crypto) (object, optional)
  [Stablecoin payments](https://docs.stripe.com/payments/stablecoin-payments.md) enable customers to pay in stablecoins like USDC from 100s of wallets including Phantom and Metamask.

- [`customer_balance`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=customer_balance) (object, optional)
  Uses a customer’s [cash balance](https://docs.stripe.com/payments/customer-balance.md) for the payment. The cash balance can be funded via a bank transfer. Check this [page](https://docs.stripe.com/payments/bank-transfers.md) for more details.

- [`eps`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=eps) (object, optional)
  EPS is an Austria-based payment method that allows customers to complete transactions online using their bank credentials. EPS is supported by all Austrian banks and is accepted by over 80% of Austrian online retailers. Check this [page](https://docs.stripe.com/payments/eps.md) for more details.

- [`fpx`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=fpx) (object, optional)
  Financial Process Exchange (FPX) is a Malaysia-based payment method that allows customers to complete transactions online using their bank credentials. Bank Negara Malaysia (BNM), the Central Bank of Malaysia, and eleven other major Malaysian financial institutions are members of the PayNet Group, which owns and operates FPX. It is one of the most popular online payment methods in Malaysia, with nearly 90 million transactions in 2018 according to BNM. Check this [page](https://docs.stripe.com/payments/fpx.md) for more details.

- [`fr_meal_voucher_conecs`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=fr_meal_voucher_conecs) (object, optional)
  Meal vouchers in France, or “titres-restaurant”, is a local benefits program commonly offered by employers for their employees to purchase prepared food and beverages on working days. Check this [page](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers.md) for more details.

- [`giropay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=giropay) (object, optional)
  giropay is a German payment method based on online banking, introduced in 2006. It allows customers to complete transactions online using their online banking environment, with funds debited from their bank account. Depending on their bank, customers confirm payments on giropay using a second factor of authentication or a PIN. giropay accounts for 10% of online checkouts in Germany. Check this [page](https://docs.stripe.com/payments/giropay.md) for more details.

- [`google_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=google_pay) (object, optional)
  Google Pay allows customers to make payments in your app or website using any credit or debit card saved to their Google Account, including those from Google Play, YouTube, Chrome, or an Android device. Use the Google Pay API to request any credit or debit card stored in your customer’s Google account. Check this [page](https://docs.stripe.com/google-pay.md) for more details.

- [`grabpay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=grabpay) (object, optional)
  GrabPay is a payment method developed by [Grab](https://www.grab.com/sg/consumer/finance/pay/). GrabPay is a digital wallet - customers maintain a balance in their wallets that they pay out with. Check this [page](https://docs.stripe.com/payments/grabpay.md) for more details.

- [`ideal`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=ideal) (object, optional)
  iDEAL is a Netherlands-based payment method that allows customers to complete transactions online using their bank credentials. All major Dutch banks are members of Currence, the scheme that operates iDEAL, making it the most popular online payment method in the Netherlands with a share of online transactions close to 55%. Check this [page](https://docs.stripe.com/payments/ideal.md) for more details.

- [`jcb`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=jcb) (object, optional)
  JCB is a credit card company based in Japan. JCB is currently available in Japan to businesses approved by JCB, and available to all businesses in Australia, Canada, Hong Kong, Japan, New Zealand, Singapore, Switzerland, United Kingdom, United States, and all countries in the European Economic Area except Iceland. Check this [page](https://support.stripe.com/questions/accepting-japan-credit-bureau-%28jcb%29-payments) for more details.

- [`kakao_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=kakao_pay) (object, optional)
  Kakao Pay is a popular local wallet available in South Korea.

- [`klarna`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=klarna) (object, optional)
  Klarna gives customers a range of [payment options](https://docs.stripe.com/payments/klarna.md#payment-options) during checkout. Available payment options vary depending on the customer’s billing address and the transaction amount. These payment options make it convenient for customers to purchase items in all price ranges. Check this [page](https://docs.stripe.com/payments/klarna.md) for more details.

- [`konbini`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=konbini) (object, optional)
  Konbini allows customers in Japan to pay for bills and online purchases at convenience stores with cash. Check this [page](https://docs.stripe.com/payments/konbini.md) for more details.

- [`kr_card`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=kr_card) (object, optional)
  Korean cards let users pay using locally issued cards from South Korea.

- [`link`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=link) (object, optional)
  [Link](https://docs.stripe.com/payments/link.md) is a payment method network. With Link, users save their payment details once, then reuse that information to pay with one click for any business on the network.

- [`mb_way`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=mb_way) (object, optional)
  MB WAY is the most popular wallet in Portugal. After entering their phone number in your checkout, customers approve the payment directly in their MB WAY app. Check this [page](https://docs.stripe.com/payments/mb-way.md) for more details.

- [`mobilepay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=mobilepay) (object, optional)
  MobilePay is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) card wallet payment method used in Denmark and Finland. It allows customers to [authenticate and approve](https://docs.stripe.com/payments/payment-methods.md#customer-actions) payments using the MobilePay app. Check this [page](https://docs.stripe.com/payments/mobilepay.md) for more details.

- [`multibanco`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=multibanco) (object, optional)
  Stripe users in Europe and the United States can accept Multibanco payments from customers in Portugal using [Sources](https://docs.stripe.com/sources.md)—a single integration path for creating payments using any supported method.

- `name` (string, required unless parent is provided)
  Configuration name.

  The maximum length is 100 characters.

- [`naver_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=naver_pay) (object, optional)
  Naver Pay is a popular local wallet available in South Korea.

- [`nz_bank_account`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=nz_bank_account) (object, optional)
  Stripe users in New Zealand can accept Bulk Electronic Clearing System (BECS) direct debit payments from customers with a New Zeland bank account. Check this [page](https://docs.stripe.com/payments/nz-bank-account.md) for more details.

- [`oxxo`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=oxxo) (object, optional)
  OXXO is a Mexican chain of convenience stores with thousands of locations across Latin America and represents nearly 20% of online transactions in Mexico. OXXO allows customers to pay bills and online purchases in-store with cash. Check this [page](https://docs.stripe.com/payments/oxxo.md) for more details.

- [`p24`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=p24) (object, optional)
  Przelewy24 is a Poland-based payment method aggregator that allows customers to complete transactions online using bank transfers and other methods. Bank transfers account for 30% of online payments in Poland and Przelewy24 provides a way for customers to pay with over 165 banks. Check this [page](https://docs.stripe.com/payments/p24.md) for more details.

- `parent` (string, required unless name is provided)
  Configuration’s parent configuration. Specify to create a child configuration.

  The maximum length is 100 characters.

- [`pay_by_bank`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=pay_by_bank) (object, optional)
  Pay by bank is a redirect payment method backed by bank transfers. A customer is redirected to their bank to authorize a bank transfer for a given amount. This removes a lot of the error risks inherent in waiting for the customer to initiate a transfer themselves, and is less expensive than card payments.

- [`payco`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=payco) (object, optional)
  PAYCO is a [single-use](/payments/payment-methods#usage local wallet available in South Korea.

- [`paynow`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=paynow) (object, optional)
  PayNow is a Singapore-based payment method that allows customers to make a payment using their preferred app from participating banks and participating non-bank financial institutions. Check this [page](https://docs.stripe.com/payments/paynow.md) for more details.

- [`paypal`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=paypal) (object, optional)
  PayPal, a digital wallet popular with customers in Europe, allows your customers worldwide to pay using their PayPal account. Check this [page](https://docs.stripe.com/payments/paypal.md) for more details.

- [`paypay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=paypay) (object, optional)
  Customers can pay with PayPay online or using the PayPay app.

- [`payto`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=payto) (object, optional)
  PayTo is a [real-time](https://docs.stripe.com/payments/real-time.md) payment method that enables customers in Australia to pay by providing their bank account details. Customers must accept a mandate authorizing you to debit their account. Check this [page](https://docs.stripe.com/payments/payto.md) for more details.

- [`pix`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=pix) (object, optional)
  Pix is a payment method popular in Brazil. When paying with Pix, customers authenticate and approve payments by scanning a QR code in their preferred banking app. Check this [page](https://docs.stripe.com/payments/pix.md) for more details.

- [`promptpay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=promptpay) (object, optional)
  PromptPay is a Thailand-based payment method that allows customers to make a payment using their preferred app from participating banks. Check this [page](https://docs.stripe.com/payments/promptpay.md) for more details.

- [`revolut_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=revolut_pay) (object, optional)
  Revolut Pay, developed by Revolut, a global finance app, is a digital wallet payment method. Revolut Pay uses the customer’s stored balance or cards to fund the payment, and offers the option for non-Revolut customers to save their details after their first purchase.

- [`samsung_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=samsung_pay) (object, optional)
  Samsung Pay is a [single-use](/payments/payment-methods#usage local wallet available in South Korea.

- [`satispay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=satispay) (object, optional)
  Satispay is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) payment method where customers are required to [authenticate](https://docs.stripe.com/payments/payment-methods.md#customer-actions) their payment. Customers pay by being redirected from your website or app, authorizing the payment with Satispay, then returning to your website or app. You get [immediate notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) of whether the payment succeeded or failed.

- [`scalapay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=scalapay) (object, optional)
  Scalapay is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) payment method that lets customers pay in 3 or 4 installments. Customers are redirected from your website or app, authorize the payment with Scalapay, then return to your website or app. You get [immediate notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) of whether the payment succeeded or failed.

- [`sepa_debit`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=sepa_debit) (object, optional)
  The [Single Euro Payments Area (SEPA)](https://en.wikipedia.org/wiki/Single_Euro_Payments_Area) is an initiative of the European Union to simplify payments within and across member countries. SEPA established and enforced banking standards to allow for the direct debiting of every EUR-denominated bank account within the SEPA region, check this [page](https://docs.stripe.com/payments/sepa-debit.md) for more details.

- [`sequra`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=sequra) (object, optional)
  SeQura is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) payment method that offers customers payment terms ranging from 7-120 days. Customers are redirected from your website or app, authorize the payment with SeQura, then return to your website or app. You get [immediate notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) of whether the payment succeeded or failed.

- [`sofort`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=sofort) (object, optional)
  Stripe users in Europe and the United States can use the [Payment Intents API](https://docs.stripe.com/payments/payment-intents.md)—a single integration path for creating payments using any supported method—to accept [Sofort](https://www.sofort.com/) payments from customers. Check this [page](https://docs.stripe.com/payments/sofort.md) for more details.

- [`sunbit`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=sunbit) (object, optional)
  Sunbit is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) payment method where customers choose to pay in 3, 6, or 12 installments. Customers are redirected from your website or app, authorize the payment with Sunbit, then return to your website or app. You get [immediate notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) of whether the payment succeeded or failed.

- [`swish`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=swish) (object, optional)
  Swish is a [real-time](https://docs.stripe.com/payments/real-time.md) payment method popular in Sweden. It allows customers to [authenticate and approve](https://docs.stripe.com/payments/payment-methods.md#customer-actions) payments using the Swish mobile app and the Swedish BankID mobile app. Check this [page](https://docs.stripe.com/payments/swish.md) for more details.

- [`twint`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=twint) (object, optional)
  Twint is a payment method popular in Switzerland. It allows customers to pay using their mobile phone. Check this [page](https://docs.stripe.com/payments/twint.md) for more details.

- [`upi`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=upi) (object, optional)
  Unified Payment Interface (UPI) is India’s leading payment method with exponential growth since it launched in 2016.

- [`us_bank_account`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=us_bank_account) (object, optional)
  Stripe users in the United States can accept ACH direct debit payments from customers with a US bank account using the Automated Clearing House (ACH) payments system operated by Nacha. Check this [page](https://docs.stripe.com/payments/ach-direct-debit.md) for more details.

- [`vipps`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=vipps) (object, optional)
  Vipps is a [single-use](https://docs.stripe.com/payments/payment-methods.md#usage) card wallet payment method used in Norway. It allows customers to [authenticate and approve](https://docs.stripe.com/payments/payment-methods.md#customer-actions) payments using the Vipps app. Check this [page](https://docs.stripe.com/payments/vipps.md) for more details.

- [`wechat_pay`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=wechat_pay) (object, optional)
  WeChat, owned by Tencent, is China’s leading mobile app with over 1 billion monthly active users. Chinese consumers can use WeChat Pay to pay for goods and services inside of businesses’ apps and websites. WeChat Pay users buy most frequently in gaming, e-commerce, travel, online education, and food/nutrition. Check this [page](https://docs.stripe.com/payments/wechat-pay.md) for more details.

- [`wero`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=wero) (object, optional)
  Wero is a pan-European payment method that enables secure and instant money transfers between bank accounts. Learn more about the [Wero](https://docs.stripe.com/payments/wero.md) payment method.

- [`zip`](https://docs.stripe.com/api/payment_method_configurations/create.md?query=zip) (object, optional)
  Zip gives your customers a way to split purchases over a series of payments. Check this [page](https://docs.stripe.com/payments/zip.md) for more details like country availability.

## Returns

Returns the payment method configuration object

<!-- Source URL: https://developer.paypal.com/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Pay Upon Invoice
description: Onboard sellers, create orders, and get capture results for Pay
  Upon Invoice payments in Germany.
---

# Integrate Pay Upon Invoice (/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners)



Follow these steps to offer Pay Upon Invoice, a deferred payment method in Europe.

| Countries      | Payment type     | Currencies | Minimum amount | Maximum amount | Refunds         |
| -------------- | ---------------- | ---------- | -------------- | -------------- | --------------- |
| Germany (`DE`) | Deferred payment | `EUR`      | 5 `EUR`        | 2,500 `EUR`    | Within 180 days |

## Know before you code [#know-before-you-code]

* Make sure you're [subscribed to the following webhook events](/platforms/checkout/apm/reference/subscribe-to-webhooks/):
  * The `PAYMENT.CAPTURE.COMPLETED` webhook event indicates a successful order capture. In the case of Pay Upon Invoice, this means that the order status changed from `PENDING_APPROVAL` to `APPROVED`.
  * The `PAYMENT.CAPTURE.DENIED` and `CHECKOUT.PAYMENT-APPROVAL.REVERSED` webhook events indicate a failed order capture.
* Make sure your preference for receiving payments in your PayPal business or merchant account is set to accept and convert to the currency in your account. In your profile, select **Account Settings** > **Payment preferences** > **Block payments** and select **Update** to mark this preference.
* You can use only `intent=CAPTURE` in [Create order](/api/orders/v2/orders-create) to process payments using Pay Upon Invoice.
* Request that buyers provide their birth date to process payments using Pay Upon Invoice.
* You are legally obligated to display the messages to the buyer as described in [Offer Pay Upon Invoice on your checkout](/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners) page
* Use Postman to explore and test PayPal APIs.

 

#### English

By clicking on the button, you agree to the [terms of payment](https://www.ratepay.com/legal-payment-terms) and [performance of a risk check](https://www.ratepay.com/legal-payment-dataprivacy) from the payment partner, Ratepay. You also agree to PayPal's [privacy statement](https://www.paypal.com/webapps/mpp/ua/privacy-full?_ga=1.124166794.1240871848.1717412894) privacy statement. If your request to purchase upon invoice is accepted, the purchase price claim will be assigned to Ratepay, and you may only pay Ratepay, not the merchant.

#### German

Mit Klicken auf den Button akzeptieren Sie die [Ratepay Zahlungsbedingungen](https://www.ratepay.com/legal-payment-terms) und erklären sich mit der Durchführung einer [Risikoprüfung durch Ratepay](https://www.ratepay.com/legal-payment-dataprivacy), unseren Partner, einverstanden. Sie akzeptieren auch PayPals [Datenschutzerklärung](https://www.paypal.com/webapps/mpp/ua/privacy-full?locale.x=de_DE&_ga=1.199517230.1240871848.1717412894). Falls Ihre Transaktion per Kauf auf Rechnung erfolgreich abgewickelt werden kann, wird der Kaufpreis an Ratepay abgetreten und Sie dürfen nur an Ratepay überweisen, nicht an den Händler.

> **Info:** **Note:** The legal text needs to be integrated in close proximity to the choice of the Pay Upon Invoice payment method in a way that it cannot be overlooked by the customer even at cursory glance at average attention.

Use the API calls and webhooks described in the remainder of this topic to:

* Create the order with Pay Upon Invoice as the payment source.
* Listen to webhooks to get the result of the order capture and fulfill the order.

## 1. Onboard your sellers [#1-onboard-your-sellers]

[Onboard your sellers before payment](/platforms/seller-onboarding/before-payment/) so they can accept Pay Upon Invoice as a payment method. You can also [build onboarding into your software](/platforms/seller-onboarding/build-onboarding).

Follow the steps in this guide to onboard your sellers for Pay Upon Invoice.

[Partner Referrals API for Pay Upon Invoice](/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners/#partner-referrals-api-for-pay-upon-invoice) has a sample request and response specific to Pay Upon Invoice.

### Partner configuration [#partner-configuration]

You must configure your account to enable Pay Upon Invoice. Work with your account manager to configure the features you need.

### Partner Referrals API for Pay Upon Invoice [#partner-referrals-api-for-pay-upon-invoice]

Call the Partner Referrals API to generate a sign-up link that redirects your sellers to sign up with PayPal. Passing your seller's information during the API call will pre-fill the PayPal sign-up flow with your seller's information.

> **Info:** **Note:** To accept Pay Upon Invoice payments, you must pass `PAYMENT_METHODS` as the value for the `products` parameter and `PAY_UPON_INVOICE` as the value for the capabilities parameter. This is only supported with the v2 version of the [Partner Referrals API](/api/partner-referrals/v2/).

#### Request sample [#request-sample]

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/customer/partner-referrals \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -d '{
    "business_entity": {
        "business_type": {
           "type": "PRIVATE_CORPORATION"
        },
        "addresses": [
            {
                "address_line_1": "Parkstr. 26",
                "admin_area_1": "Berlin",
                "postal_code": "13086",
                "country_code": "DE",
                "type": "WORK"
            }
        ]
    },
    "tracking_id": "testenterprices123122",
    "partner_config_override": {
        "partner_logo_url": "https://www.paypalobjects.com/webstatic/mktg/logo/pp_cc_mark_111x69.jpg",
        "return_url": "https://testenterprises.com/merchantonboarded",
        "return_url_description": "the url to return the merchant after the PayPal onboarding process.",
        "action_renewal_url": "https://testenterprises.com/renew-exprired-url",
        "show_add_credit_card": true
    },
    "operations": [
        {
            "operation": "API_INTEGRATION",
            "api_integration_preference": {
                "rest_api_integration": {
                    "integration_method": "PAYPAL",
                    "integration_type": "THIRD_PARTY",
                    "third_party_details": {
                        "features": [
                            "PAYMENT",
                            "REFUND",
                            "PARTNER_FEE"
                        ]
                    }
                }
            }
        }
    ],
    "products": [
        "PAYMENT_METHODS"
    ],
    "capabilities": [
        "PAY_UPON_INVOICE"
    ],
    "legal_consents": [
        {
            "type": "SHARE_DATA_CONSENT",
            "granted": true
        }
    ]
}'
```

### Modify the code [#modify-the-code]

After you copy the code in the sample request, modify the following:

* Change `ACCESS-TOKEN` to your access token.
* Change `BN-CODE` to your [PayPal Attribution ID](/api/rest/requests/#paypal-partner-attribution-id) to receive revenue attribution. To find your BN code, see [Code and Credential Reference](/platforms/create-account/#bn-code).
* It is possible to onboard a seller for the products `PPCP` and `Pay Upon Invoice` simultaneously. To offer this, your account must be configured for both products. In the above sample change `products` to `["PPCP", "PAYMENT_METHODS"]` and `capabilities` to `["PAY_UPON_INVOICE"]`.
* Optional: Pass a tracking ID in the [tracking\_id](/api/partner-referrals/v2#partner-referrals-create-request-body) field. You can use this ID to track the status of your seller as they complete onboarding.

#### Response sample [#response-sample]

```json lineNumbers
{
  "links": [
  {
    "href": "https://api-m.sandbox.paypal.com/v2/customer/partner-referrals/ZjcyODU4ZWYtYTA1OC00ODIwLTk2M2EtOTZkZWQ4NmQwYzI3RU12cE5xa0xMRmk1NWxFSVJIT1JlTFdSbElCbFU1Q3lhdGhESzVQcU9iRT0=",
    "rel": "self",
    "method": "GET",
    "description": "The read referral data shared by the partner."
  },
  {
    "href": "https://api-m.sandbox.paypal.com/bizsignup/partner/entry?referralToken=ZjcyODU4ZWYtYTA1OC00ODIwLTk2M2EtOTZkZWQ4NmQwYzI3RU12cE5xa0xMRmk1NWxFSVJIT1JlTFdSbElCbFU1Q3lhdGhESzVQcU9iRT0=",
    "rel": "action_url",
    "method": "GET",
    "description": "The target web redirect URL for the next action."
  }
 ]
}
```

A successful call returns a 201 created status. The following HATEOAS links are also returned:

* A self link. You can make a GET request to this link to retrieve the referral data and to reinitialize the action\_url.
* An action\_url link. You can place this link in a button or link tag to redirect your sellers to sign up with PayPal. The action\_url expires after its first use. You can reinitialize it by making a GET request to the self link or by making another Partner Referrals API call.

> **Info:** **Note:** If you call `GET /v2/customer/partner-referrals/{partner_referral_id}`, the response returns only user data you have passed in about the seller and not any data the seller might have provided on PayPal.com.

### URL onboarding [#url-onboarding]

[Use URL onboarding](/platforms/seller-onboarding/before-payment/#link-urlonboarding) only if you have already onboarded with URL onboarding or if you have a specific use case for URL onboarding. With URL onboarding, sellers are required to complete all sign-up fields. Sellers must also have a PayPal Business account. Casual sellers are not supported.

#### Example URL for Pay Upon Invoice [#example-url-for-pay-upon-invoice]

```text lineNumbers
https://www.sandbox.paypal.com/bizsignup/partner/entry?&partnerClientId=<var><partner_client_id></var>&partnerId=<var><partner_payer_id></var>&partnerLogoUrl=<var><partner_logo_url></var>&returnToPartnerUrl=<var><return_url_for_done_page_button></var>&product=payment_methods&capabilities=PAY_UPON_INVOICE&integrationType=FO&features=PAYMENT,REFUND&country.x=DE
```

#### Example URL for enabling PPCP and Pay Upon Invoice [#example-url-for-enabling-ppcp-and-pay-upon-invoice]

```text lineNumbers
https://www.sandbox.paypal.com/bizsignup/partner/entry?&partnerClientId=<var><partner_client_id></var>&partnerId=<var><partner_payer_id></var>&partnerLogoUrl=<var><partner_logo_url></var>&returnToPartnerUrl=<var><return_url_for_done_page_button></var>&product=ppcp&secondaryProducts=payment_methods&capabilities=PAY_UPON_INVOICE&integrationType=FO&features=PAYMENT,REFUND&country.x=DE
```

> **Info:** **Note:** the query parameter `productIntentId` is not supported for Pay Upon Invoice.

### Track seller onboarding status [#track-seller-onboarding-status]

You can [track seller status](/platforms/seller-onboarding/before-payment/) by making a [show seller status](/api/partner-referrals/v2) call.

#### Sample response for Pay Upon Invoice [#sample-response-for-pay-upon-invoice]

```text lineNumbers
{
  "merchant_id": "CG5RZJV4NR5P4",
  "tracking_id": "1537989077589",
  "products": [
      {
        "name": "PAYMENT_METHODS",
        "vetting_status": "SUBSCRIBED",
        "capabilities": [
            "PAY_UPON_INVOICE",
            "VAT_TAX",
            "PAY_WITH_PAYPAL"
        ]
      },
    ],
  "payments_receivable": true,
  "primary_email_confirmed": true,
  "products.vetting status": "SUBSCRIBED",
  "capabilities[name==PAY_UPON_INVOICE].status": "ACTIVE",
  "capabilities[name==PAY_UPON_INVOICE].limits": {
    "type": "GENERAL"
  },
  "oauth_integrations": [{
    "integration_type": "OAUTH_THIRD_PARTY",
    "integration_method": "PAYPAL",
    "oauth_third_party": [
      {
        "partner_client_id": "Af1bGDNgFBtbJvzEkG25zt4SoNQQ3ustiLm84GWXxe8nq_HE_0wCQ9SH8M1ScmSBURBIzPiCjr5gu-Dq",
        "merchant_client_id": "AQ7u3fJkUH4cdCEBidsh5U_F1RQCGjglJQdNEEsXCzvQsGsS5MmC8Dk7_ug_IlkUASJezaGqQxQQfVhQ",
        "scopes": ["https://uri.paypal.com/services/payments/realtimepayment", "https://uri.paypal.com/services/payments/refund", "https://uri.paypal.com/services/payments/payment/authcapture"]
      }
    ]
  }]
}
```

> **Info:** **Note:** Seller Status API call will return `limits`: `GENERAL` for the capability `PAY_UPON_INVOICE`. This means that although the seller can conduct invoice payments, they are limited to a threshold to 2500€. They can visit their PayPal Business account to lift all limits.

## 2. Create an order with Pay Upon Invoice as the payment source [#2-create-an-order-with-pay-upon-invoice-as-the-payment-source]

Use the buyer information you captured from your user interface to create an order with Pay Upon Invoice as the payment source.

### Sample request [#sample-request]

API endpoint used: [Create order](/api/orders/v2/orders-create)

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -H 'PayPal-Client-Metadata-Id: CLIENT-METADATA-ID' \
  -d '{
    "intent": "CAPTURE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "purchase_units": [
      {
        "amount": {
          "currency_code": "EUR",
          "value": "100.00",
          "breakdown": {
            "item_total": {
              "currency_code": "EUR",
              "value": "81.00"
            },
            "tax_total": {
              "currency_code": "EUR",
              "value": "19.00"
            }
          }
        },
        "shipping": {
          "name": {
            "full_name": "John Doe"
          },
          "address": {
            "address_line_1": "Taunusanlage 12",
            "admin_area_2": "FRANKFURT AM MAIN",
            "postal_code": "60325",
            "country_code": "DE"
          }
        },
        "items": [
          {
            "name": "Air Jordan Shoe",
            "category": "PHYSICAL_GOODS",
            "unit_amount": {
              "currency_code": "EUR",
              "value": "81.00"
            },
            "tax": {
              "currency_code": "EUR",
              "value": "19.00"
            },
            "tax_rate": "19.00",
            "quantity": "1"
          }
        ],
        "invoice_id": "MERCHANT_INVOICE_ID",
        "custom_id": "MERCHANT_CUSTOM_ID"
      }
    ],
    "payment_source": {
      "pay_upon_invoice": {
        "name": {
          "given_name": "John",
          "surname": "Doe"
        },
        "email": "buyer@example.com",
        "birth_date": "1990-01-01",
        "phone": {
          "national_number": "6912345678",
          "country_code": "49"
        },
        "billing_address": {
          "address_line_1": "Schönhauser Allee 84",
          "admin_area_2": "Berlin",
          "postal_code": "10439",
          "country_code": "DE"
        },
        "experience_context": {
          "locale": "en-DE",
          "brand_name": "EXAMPLE INC",
          "logo_url": "https://example.com/logoUrl.svg",
          "customer_service_instructions": [
            "Customer service phone is +49 6912345678."
          ]
        }
      }
   }
}'
```

### Modify the code [#modify-the-code-1]

After you copy the code in the sample request, modify the following:

* `ACCESS-TOKEN` - Your [access token](/platforms/get-started/).
* `BN-CODE`: Your [PayPal Attribution ID](/api/rest/requests/#paypal-partner-attribution-id) to receive revenue attribution. To find your BN code, see [Code and Credential Reference](/platforms/create-account/#bn-code).
* `AUTH-ASSERTION-JWT`: Your [PayPal-Auth-Assertion](/api/rest/requests/#paypal-auth-assertion) token.
* `REQUEST-ID`: Pass a set of unique alphanumeric characters such as a timestamp to prevent duplicate transactions.
* `intent` - This parameter must be set to `CAPTURE` as it is in this sample code.
* `purchase_units: amount` - Pass the amount of the order and the currency code.
* `purchase_units: items` - Pass the name, category, unit amount, tax amount and tax rate of various items in the order. Only items from the category `PHYSICAL_GOODS` are permissible for Pay Upon Invoice. If items that do not belong in this category are wrongfully tagged as such, the transaction can be reversed.
* `purchase_units: shipping` - Pass the optional shipping name and address.
* `payment_source` - Specify the following:
  * `pay_upon_invoice` as the `payment_source` and include the `country_code`.
  * Account holder's name on `name` field.
  * Account holder's email on `email` field.
  * Account holder's date of birth on `birth_date` field.
  * Account holder's phone number on `phone` field.
  * Account holder's billing address on `billing_address` field.
  * `experience_context` - Specify preferred language, brand name, logo, and customer service instructions to be presented on Ratepay's `payment instruction` email sent to the buyer. Currently, you can only use `German` as the preferred language (`locale`=`de-DE`).
* `processing_instruction` - Set this value to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` as it is in this sample code.
* `invoice_id` - Pass the optional invoice number that identifies the order in your system. This order ID shows up in the `payment instruction` email that Ratepay sends to the buyer. We recommend that you pass this value to help Ratepay communicate with the buyer. If your request doesn't pass a value for `invoice_id`, Ratepay's `payment instruction` email shows the `id` value of the PayPal Checkout order resource. For this reason, the `invoice_id` value can't be modified after [creating the order](/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners/#step-3-create-an-order-with-pay-upon-invoice-as-the-payment-source).
* Optional: Change or add other parameters in the [Create order request body](/api/orders/v2/orders-create) to create an order that reflects the actual order details.

### Step result [#step-result]

A successful request results in the following:

* A return status code of HTTP `201 Created`.
* A JSON response body that contains the order ID. You'll use the order ID in the next step.

This indicates that Ratepay performed the buyer risk assessment successfully and approved the payment.

When the status returns `PENDING_APPROVAL`, display a message to the buyer that indicates that checkout is complete. The order was confirmed, and the payer action has been completed, but the order approval process from PayPal is pending. No action is needed from the payee or payer. In [the following step](/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners/#step-4-listen-to-webhooks-to-get-the-result-of-order-capture), listen to the webhooks to get the result of the order capture, so you can notify the buyer offline of a successful or failed transaction.

#### Sample response [#sample-response]

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "PENDING_APPROVAL",
  "payment_source": {
    "pay_upon_invoice": {
      "birth_date": "1990-01-01",
      "name": {
        "given_name": "John",
        "surname": "Doe"
      },
      "email": "buyer@example.com",
      "phone": {
        "national_number": "6912345678",
        "country_code": "49"
      },
      "billing_address": {
        "address_line_1": "Schönhauser Allee 84",
        "admin_area_2": "Berlin",
        "postal_code": "10439",
        "country_code": "DE"
      }
    }
  },
  "links": [
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

## 3. Listen to webhooks to get the result of order capture [#3-listen-to-webhooks-to-get-the-result-of-order-capture]

Listen to the following webhooks to get the result of order capture

* The `PAYMENT.CAPTURE.COMPLETED` webhook event indicates a successful order capture.
* The `PAYMENT.CAPTURE.DENIED` and `CHECKOUT.PAYMENT-APPROVAL.REVERSED` webhook events indicate a failed order capture.

Getting the result might be delayed by a few moments.

#### Sample PAYMENT.CAPTURE.COMPLETED webhook [#sample-paymentcapturecompleted-webhook]

```json lineNumbers
{
  "id": "WH-6WA12701B00483532-15737896PW730511B",
  "event_version": "1.0",
  "create_time": "2021-03-19T08:07:57.563Z",
  "resource_type": "capture",
  "resource_version": "2.0",
  "event_type": "PAYMENT.CAPTURE.COMPLETED",
  "summary": "Payment completed for EUR 1.0 EUR",
  "resource": {
    "id": "84745544P6340640G",
    "status": "COMPLETED",
    "amount": {
      "value": "100.00",
      "currency_code": "EUR"
    },
    "seller_receivable_breakdown": {
      "paypal_fee": {
        "value": "3.00",
        "currency_code": "EUR"
      },
      "gross_amount": {
        "value": "100.00",
        "currency_code": "EUR"
      },
      "net_amount": {
        "value": "97.00",
        "currency_code": "EUR"
      }
    },
    "custom_id": "MERCHANT_CUSTOM_ID",
    "invoice_id": "MERCHANT_INVOICE_ID",
    "seller_protection": {
      "status": "NOT_ELIGIBLE"
    },
    "supplementary_data": {
      "related_ids": {
        "order_id": "5O190127TN364715T"
      }
    },
    "update_time": "2021-03-19T08:07:40Z",
    "create_time": "2021-03-19T08:06:45Z",
    "final_capture": true,
    "links": [
      {
        "method": "GET",
        "rel": "self",
        "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/826413372K501814R"
      },
      {
        "method": "POST",
        "rel": "refund",
        "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/826413372K501814R/refund"
      },
      {
        "method": "GET",
        "rel": "up",
        "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T"
      }
    ]
  },
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/notifications/webhooks-events/WH-6WA12701B00483532-15737896PW730511B",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/notifications/webhooks-events/WH-6WA12701B00483532-15737896PW730511B/resend",
      "rel": "resend",
      "method": "POST"
    }
  ]
}
```

The order ID from [the create order step](/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners/#step-3-create-an-order-with-pay-upon-invoice-as-the-payment-source) should match `resource.supplementary_data.related_ids.order_id` parameter in the webhook payload.

#### Sample PAYMENT.CAPTURE.DENIED webhook [#sample-paymentcapturedenied-webhook]

```json lineNumbers
{
  "id": "WH-11M70257FM3776948-8B478027S4286991F",
  "event_version": "1.0",
  "create_time": "2021-03-19T08:17:29.782Z",
  "resource_type": "capture",
  "resource_version": "2.0",
  "event_type": "PAYMENT.CAPTURE.DENIED",
  "summary": "Payment denied for EUR 100.0 EUR",
  "resource": {
    "id": "826413372K501814R",
    "status": "DECLINED",
    "amount": {
      "value": "100.00",
      "currency_code": "EUR"
    },
    "seller_receivable_breakdown": {
      "gross_amount": {
        "value": "100.00",
        "currency_code": "EUR"
      },
      "net_amount": {
        "value": "100.00",
        "currency_code": "EUR"
      }
    },
    "custom_id": "MERCHANT_CUSTOM_ID",
    "invoice_id": "MERCHANT_INVOICE_ID",
    "seller_protection": {
      "status": "NOT_ELIGIBLE"
    },
    "supplementary_data": {
      "related_ids": {
        "order_id": "5O190127TN364715T"
      }
    },
    "update_time": "2021-03-19T08:17:12Z",
    "create_time": "2021-03-19T08:16:01Z",
    "final_capture": true,
    "links": [
      {
        "method": "GET",
        "rel": "self",
        "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/826413372K501814R"
      },
      {
        "method": "POST",
        "rel": "refund",
        "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/826413372K501814R/refund"
      },
      {
        "method": "GET",
        "rel": "up",
        "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T"
      }
    ]
  },
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/notifications/webhooks-events/WH-11M70257FM3776948-8B478027S4286991F",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/notifications/webhooks-events/WH-11M70257FM3776948-8B478027S4286991F/resend",
      "rel": "resend",
      "method": "POST"
    }
  ]
}
```

The order ID from [the create order step](/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners/#step-3-create-an-order-with-pay-upon-invoice-as-the-payment-source) should match `resource.supplementary_data.related_ids.order_id` parameter in the webhook payload.

#### Sample CHECKOUT.PAYMENT-APPROVAL.REVERSED webhook [#sample-checkoutpayment-approvalreversed-webhook]

```json lineNumbers
{
  "id": "WH-COC11055RA711503B-4YM959094A144403T",
  "create_time": "2021-03-19T08:17:29.782Z",
  "event_type": "CHECKOUT.PAYMENT-APPROVAL.REVERSED",
  "summary": "A payment has been reversed after approval.",
  "resource": {
    "order_id": "5O190127TN364715T",
    "purchase_units": [
      {
        "custom_id": "MERCHANT_CUSTOM_ID",
        "invoice_id": "MERCHANT_INVOICE_ID"
      }
    ],
    "payment_source": {
      "pay_upon_invoice": {
        "birth_date": "1990-01-01",
        "name": {
          "given_name": "John",
          "surname": "Doe"
        },
        "email": "buyer@example.com",
        "phone": {
          "national_number": "6912345678",
          "country_code": "49"
        },
        "billing_address": {
          "address_line_1": "Schönhauser Allee 84",
          "admin_area_2": "Berlin",
          "postal_code": "10439",
          "country_code": "DE"
        }
      }
    }
  },
  "event_version": "1.0"
}
```

The order ID from [the create order step](/platforms/checkout/apm/pay-upon-invoice/integrate-pui-partners/#step-3-create-an-order-with-pay-upon-invoice-as-the-payment-source) should match `resource.order_id` parameter in the webhook payload.

Alternatively, if your app misses the webhook needed to capture the order, you can get the order capture result by sending a `GET` call to the [Show order details](/api/orders/v2/orders-get) endpoint of the Orders v2 API.

> **Warning:** **Important:** Exercise caution when polling for order capture results using the [Show order details](/api/orders/v2/orders-get) endpoint. PayPal enforces rate limits on API requests.

#### Sample request [#sample-request-1]

```text lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'PayPal-Request-Id: REQUEST-ID'
```

#### Sample response [#sample-response-1]

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "intent": "CAPTURE",
  "status": "COMPLETED",
  "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
  "payment_source": {
    "pay_upon_invoice": {
      "birth_date": "1990-01-01",
      "name": {
        "given_name": "John",
        "surname": "Doe"
      },
      "email": "buyer@example.com",
      "phone": {
        "national_number": "6912345678",
        "country_code": "49"
      },
      "billing_address": {
        "address_line_1": "Schönhauser Allee 84",
        "admin_area_2": "Berlin",
        "postal_code": "10439",
        "country_code": "DE"
      },
      "payment_reference": "b8a1525dlYzu6Mn62umI",
      "deposit_bank_details": {
        "bic": "DEUTDEFFXXX",
        "bank_name": "Deutsche Bank",
        "iban": "DE89370400440532013000",
        "account_holder_name": "Paypal - Ratepay GmbH - Test Bank Account"
      }
    }
  },
  "purchase_units": [
    {
      "invoice_id": "MERCHANT_INVOICE_ID",
      "custom_id": "MERCHANT_CUSTOM_ID",
      "amount": {
        "currency_code": "EUR",
        "value": "100.00",
        "breakdown": {
          "item_total": {
            "currency_code": "EUR",
            "value": "81.00"
          },
          "tax_total": {
            "currency_code": "EUR",
            "value": "19.00"
          }
        }
      },
      "shipping": {
        "name": {
          "full_name": "John Doe"
        },
        "address": {
          "address_line_1": "Taunusanlage 12",
          "admin_area_2": "FRANKFURT AM MAIN",
          "postal_code": "60325",
          "country_code": "DE"
        }
      },
      "items": [
        {
          "name": "Air Jordan Shoe",
          "category": "PHYSICAL_GOODS",
          "unit_amount": {
            "currency_code": "EUR",
            "value": "100.00"
          },
          "tax": {
            "currency_code": "EUR",
            "value": "19.00"
          },
          "tax_rate": "19.00",
          "quantity": "1"
        }
      ],
      "payments": {
        "captures": [
          {
            "id": "826413372K501814R",
            "status": "COMPLETED",
            "amount": {
              "currency_code": "EUR",
              "value": "100.00"
            },
            "final_capture": true,
            "seller_protection": {
              "status": "NOT_ELIGIBLE"
            },
            "seller_receivable_breakdown": {
              "gross_amount": {
                "currency_code": "EUR",
                "value": "100.00"
              },
              "paypal_fee": {
                "currency_code": "EUR",
                "value": "3.00"
              },
              "net_amount": {
                "currency_code": "EUR",
                "value": "97.00"
              }
            },
            "invoice_id": "MERCHANT_INVOICE_ID",
            "custom_id": "MERCHANT_CUSTOM_ID",
            "links": [
              {
                "href": "https://api-m.paypal.com/v2/payments/captures/3C679366HH908993F",
                "rel": "self",
                "method": "GET"
              },
              {
                "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
                "rel": "up",
                "method": "GET"
              },
              {
                "href": "https://api-m.paypal.com/v2/payments/captures/3C679366HH908993F/refund",
                "rel": "refund",
                "method": "POST"
              }
            ],
            "create_time": "2021-03-19T08:16:01Z",
            "update_time": "2021-03-19T08:17:12Z"
          }
        ]
      }
    }
  ],
  "links": [
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

### Step result [#step-result-1]

A successful request returns the HTTP `200 OK` status code with a JSON response body that returns a `COMPLETED` status.

A successfully captured order has the following:

* The order status as `COMPLETED`, which means the order was captured successfully.
* A capture with `COMPLETED` status is present in the response parameter `purchase_units[0].payments.captures[0]`. The `up` HATEOAS link indicates the order associated with this capture.

## 4. Notify buyer of success [#4-notify-buyer-of-success]

Notify the buyer of the successful transaction offline and send the instructions to pay the invoice. Obtain these instructions on a per transaction basis from the [Show order details](/api/orders/v2/orders-get) endpoint. The payment reference is present in `payment_source.pay_upon_invoice.payment_reference` response parameter. Buyer needs to enter this value in the reason for transfer (dt. Verwendungszweck) during bank transfer. The deposit bank information is present in the `payment_source.pay_upon_invoice.deposit_bank_details` response parameter.

#### Sample request [#sample-request-2]

```text lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'PayPal-Request-Id: REQUEST-ID'
```

#### Sample response [#sample-response-2]

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "intent": "CAPTURE",
  "status": "COMPLETED",
  "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
  "payment_source": {
    "pay_upon_invoice": {
      "birth_date": "1990-01-01",
      "name": {
        "given_name": "John",
        "surname": "Doe"
      },
      "email": "buyer@example.com",
      "phone": {
        "national_number": "6912345678",
        "country_code": "49"
      },
      "billing_address": {
        "address_line_1": "Schönhauser Allee 84",
        "admin_area_2": "Berlin",
        "postal_code": "10439",
        "country_code": "DE"
      },
      "payment_reference": "b8a1525dlYzu6Mn62umI",
      "deposit_bank_details": {
        "bic": "DEUTDEFFXXX",
        "bank_name": "Deutsche Bank",
        "iban": "DE89370400440532013000",
        "account_holder_name": "Paypal - Ratepay GmbH - Test Bank Account"
      }
    }
  },
  "purchase_units": [
    {
      "invoice_id": "MERCHANT_INVOICE_ID",
      "custom_id": "MERCHANT_CUSTOM_ID",
      "amount": {
        "currency_code": "EUR",
        "value": "100.00",
        "breakdown": {
          "item_total": {
            "currency_code": "EUR",
            "value": "81.00"
          },
          "tax_total": {
            "currency_code": "EUR",
            "value": "19.00"
          }
        }
      },
      "shipping": {
        "name": {
          "full_name": "John Doe"
        },
        "address": {
          "address_line_1": "Taunusanlage 12",
          "admin_area_2": "FRANKFURT AM MAIN",
          "postal_code": "60325",
          "country_code": "DE"
        }
      },
      "items": [
        {
          "name": "Air Jordan Shoe",
          "category": "PHYSICAL_GOODS",
          "unit_amount": {
            "currency_code": "EUR",
            "value": "100.00"
          },
          "tax": {
            "currency_code": "EUR",
            "value": "19.00"
          },
          "tax_rate": "19.00",
          "quantity": "1"
        }
      ],
      "payments": {
        "captures": [
          {
            "id": "826413372K501814R",
            "status": "COMPLETED",
            "amount": {
              "currency_code": "EUR",
              "value": "100.00"
            },
            "final_capture": true,
            "seller_protection": {
              "status": "NOT_ELIGIBLE"
            },
            "seller_receivable_breakdown": {
              "gross_amount": {
                "currency_code": "EUR",
                "value": "100.00"
              },
              "paypal_fee": {
                "currency_code": "EUR",
                "value": "3.00"
              },
              "net_amount": {
                "currency_code": "EUR",
                "value": "97.00"
              }
            },
            "invoice_id": "MERCHANT_INVOICE_ID",
            "custom_id": "MERCHANT_CUSTOM_ID",
            "links": [
              {
                "href": "https://api-m.paypal.com/v2/payments/captures/3C679366HH908993F",
                "rel": "self",
                "method": "GET"
              },
              {
                "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
                "rel": "up",
                "method": "GET"
              },
              {
                "href": "https://api-m.paypal.com/v2/payments/captures/3C679366HH908993F/refund",
                "rel": "refund",
                "method": "POST"
              }
            ],
            "create_time": "2021-03-19T08:16:01Z",
            "update_time": "2021-03-19T08:17:12Z"
          }
        ]
      }
    }
  ],
  "links": [
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

### Step result [#step-result-2]

A successful request returns the HTTP `200 OK` status code with a JSON response body that returns a `COMPLETED` status.

A successfully captured order has the following:

* The order status is `COMPLETED`, which means the order was captured successfully.
* A capture with `COMPLETED` status is present in the response parameter `purchase_units[0].payments.captures[0]`. The `up` HATEOAS link indicates the order associated with this capture.
* The payment reference is present in `payment_source.pay_upon_invoice.payment_reference` response parameter. Buyer needs to enter this value in the reason (dt. Verwendungszweck) during the bank transfer.
* The deposit bank information is present in the `payment_source.pay_upon_invoice.deposit_bank_details` response parameter.

Send an invoice to the buyer including the payment instructions as received on a per transaction basis pointing out that payment must be made to Ratepay.

## Display the appropriate error message to the buyer [#display-the-appropriate-error-message-to-the-buyer]

**Step 1** when unsuccessful returns the HTTP `422 UNPROCESSABLE_ENTITY` status code with a JSON response body that contains an error code in the `issue` parameter.

#### Sample request [#sample-request-3]

API endpoint used: [Create order](/api/orders/v2/orders-create)

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -H 'PayPal-Client-Metadata-Id: CLIENT-METADATA-ID' \
  -d '{
  "intent": "CAPTURE",
  "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
  "purchase_units": [
    {
      "amount": {
        "currency_code": "EUR",
        "value": "100.00",
        "breakdown": {
          "item_total": {
            "currency_code": "EUR",
            "value": "81.00"
          },
          "tax_total": {
            "currency_code": "EUR",
            "value": "19.00"
          }
        }
      },
      "shipping": {
        "name": {
          "full_name": "John Doe"
        },
        "address": {
          "address_line_1": "Taunusanlage 12",
          "admin_area_2": "FRANKFURT AM MAIN",
          "postal_code": "60325",
          "country_code": "DE"
        }
      },
      "items": [
        {
          "name": "Air Jordan Shoe",
          "category": "PHYSICAL_GOODS",
          "unit_amount": {
            "currency_code": "EUR",
            "value": "81.00"
          },
          "tax": {
            "currency_code": "EUR",
            "value": "19.00"
          },
          "tax_rate": "19.00",
          "quantity": "1"
        }
      ],
      "invoice_id": "MERCHANT_INVOICE_ID",
      "custom_id": "MERCHANT_CUSTOM_ID"
    }
  ],
  "payment_source": {
    "pay_upon_invoice": {
      "name": {
        "given_name": "John",
        "surname": "Doe"
      },
      "email": "payment_source_info_cannot_be_verified@example.com",
      "birth_date": "1990-01-01",
      "phone": {
        "national_number": "6912345678",
        "country_code": "49"
      },
      "billing_address": {
        "address_line_1": "Schönhauser Allee 84",
        "admin_area_2": "Berlin",
        "postal_code": "10439",
        "country_code": "DE"
      },
      "experience_context": {
        "locale": "en-DE",
        "brand_name": "EXAMPLE INC",
        "logo_url": "https://example.com/logoUrl.svg",
        "customer_service_instructions": [
          "Customer service phone is +49 6912345678."
        ]
      }
    }
  }
}'
```

### Step result [#step-result-3]

An unsuccessful request results in the following:

* A return status code of HTTP `422 Unprocessable Entity`.
* A JSON response body that contains an error code in the `issue` parameter and the error description in the `description` parameter.

#### Sample response [#sample-response-3]

```json lineNumbers
{
  "name": "UNPROCESSABLE_ENTITY",
  "details": [
    {
      "issue": "PAYMENT_SOURCE_INFO_CANNOT_BE_VERIFIED",
      "description": "The combination of the payment_source name, billing address, shipping name and shipping address could not be verified. Please correct this information and try again by creating a new order."
    }
  ],
  "message": "The requested action could not be performed, semantically incorrect, or failed business validation.",
  "debug_id": "82c4e721e5c58",
  "links": [
    {
      "href": "https://developer.paypal.com/api/orders/v2/error-messages",
      "rel": "information_link",
      "method": "GET"
    }
  ]
}
```

#### Duplicate orders [#duplicate-orders]

When a duplicate order is detected, the Orders API declines the order and returns the following error code and description:

Error code: `PUI_DUPLICATE_ORDER`
Error description: A Pay Upon Invoice (Rechnungskauf) order with the same payload has already been successfully processed in the last few seconds. To process a new order, please try again in a few seconds.

### Error codes and corresponding error messages to be displayed to the buyer [#error-codes-and-corresponding-error-messages-to-be-displayed-to-the-buyer]

RatePay mandates that you display the error messages to the buyer as described in the below table for the following error codes.

| Error code                                  | Error message (English)                                                                                                                                                                                                                                                                                                                     | Error message (German)                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| PAYMENT\_SOURCE\_INFO\_CANNOT\_BE\_VERIFIED | The combination of your name and address could not be validated. Please correct your data and try again. You can find further information in the [Ratepay Data Privacy Statement](https://www.ratepay.com/en/ratepay-data-privacy-statement/) or you can contact Ratepay using this [contact form](https://www.ratepay.com/en/contact/).    | Die Kombination aus Ihrem Namen und Ihrer Anschrift konnte nicht validiert werden. Bitte korrigieren Sie Ihre Daten und versuchen Sie es erneut. Weitere Informationen finden Sie in den Ratepay [Datenschutzbestimmungen](https://www.ratepay.com/legal-payment-dataprivacy/?lang=de) oder nutzen Sie das Ratepay [Kontaktformular](https://www.ratepay.com/kontakt/). |
| PAYMENT\_SOURCE\_DECLINED\_BY\_PROCESSOR    | It is not possible to use the selected payment method. This decision is based on automated data processing. You can find further information in the [Ratepay Data Privacy Statement](https://www.ratepay.com/en/ratepay-data-privacy-statement/) or you can contact Ratepay using this [contact form](https://www.ratepay.com/en/contact/). | Die gewählte Zahlungsart kann nicht genutzt werden. Diese Entscheidung basiert auf einem automatisierten Datenverarbeitungsverfahren. Weitere Informationen finden Sie in den Ratepay [Datenschutzbestimmungen](https://www.ratepay.com/legal-payment-dataprivacy/?lang=de) oder nutzen Sie das Ratepay [Kontaktformular](https://www.ratepay.com/kontakt/).            |

## Test your integration [#test-your-integration]

Use these buyer email addresses to simulate the failure scenarios in the PayPal sandbox environment.

| Error code                               | Buyer email                                                                                                          |
| ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `PAYMENT_SOURCE_INFO_CANNOT_BE_VERIFIED` | [payment\_source\_info\_cannot\_be\_verified@example.com](mailto:payment_source_info_cannot_be_verified@example.com) |
| `PAYMENT_SOURCE_DECLINED_BY_PROCESSOR`   | [payment\_source\_declined\_by\_processor@example.com](mailto:payment_source_declined_by_processor@example.com)      |
| `PAYMENT_SOURCE_CANNOT_BE_USED`          | [payment\_source\_cannot\_be\_used@example.com](mailto:payment_source_cannot_be_used@example.com)                    |
| `BILLING_ADDRESS_INVALID`                | [billing\_address\_invalid@example.com](mailto:billing_address_invalid@example.com)                                  |
| `SHIPPING_ADDRESS_INVALID`               | [shipping\_address\_invalid@example.com](mailto:shipping_address_invalid@example.com)                                |

Any buyer email not listed in the table will simulate a successful scenario on PayPal sandbox environment.

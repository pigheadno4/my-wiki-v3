<!-- Source URL: https://developer.paypal.com/platforms/checkout/delayed-disbursement.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Delay disbursement to sellers
description: Hold money from a buyer until you disburse it to the seller, and
  choose authorization or capture when you create the order.
---

# Delay disbursement to sellers (/platforms/checkout/delayed-disbursement)



Use this integration to hold money from a buyer before you disburse it to your seller. Holding money gives you time for additional vetting. To capture money immediately, use [immediate capture](/platforms/checkout/immediate-capture/).

Delayed disbursement supports:

* Authorization: Set `intent` to `AUTHORIZE` in the [Create Order](/api/orders/v2/orders-create) request to authorize a payment and place the money on hold after the buyer pays.
* Capture: Set `intent` to `CAPTURE` in the [Create Order](/api/orders/v2/orders-create) request to capture the payment immediately after the buyer pays.

> **Info:** **Note:** PayPal automatically disburses the money to the seller after 28 days and deducts fees from the seller's money.

## Know before you code [#know-before-you-code]

To use this integration, you need to:

* Be an [approved partner](/platforms/get-started).
* [Onboard sellers](/platforms/seller-onboarding/) with the [`DELAY_FUNDS_DISBURSEMENT`](/platforms/seller-onboarding/onboarding-checklist/#features) feature in the developer dashboard before you use this integration.
* Have an [access token](/platforms/create-account/#exchange-your-api-credentials-for-an-access-token).
* Tell your sellers about [PayPal's Seller Protection policy](https://www.paypal.com/webapps/mpp/security/seller-protection) so they know which use cases invalidate that protection, such as shipping to an address other than the one in the transaction confirmation.

 

> **Info:** **Note:** This server-side integration uses the [Orders v2 API](/api/orders/v2/).

## 1. Generate `PayPal-Auth-Assertion` header [#1-generate-paypal-auth-assertion-header]

Pass the [`PayPal-Auth-Assertion`](/api/rest/requests/#paypal-auth-assertion) header with the standard `Content-Type`, `Authorization`, and `PayPal-Request-ID` headers. In client-side JavaScript, generate the value of the `PayPal-Auth-Assertion` header as follows:

```javascript lineNumbers
// client-side JavaScript

function encodeObjectToBase64(object) {
  const objectString = JSON.stringify(object);
  return window.btoa(objectString);
}

const clientId = "CLIENT-ID";
const sellerPayerId = "SELLER-PAYER-ID"; // preferred
// const sellerEmail = "SELLER-ACCOUNT-EMAIL"; // use instead of payer-id if required

const header = {
  alg: "none"
};
const encodedHeader = encodeObjectToBase64(header);

const payload = {
  iss: clientId,
  payer_id: sellerPayerId
  // email: sellerEmail
};
const encodedPayload = encodeObjectToBase64(payload);

const jwt = `${encodedHeader}.${encodedPayload}.`; // json web token
console.log(`Paypal-Auth-Assertion=${jwt}`);
```

> **Info:** **Note:** The token contains two period (.) characters, which the JSON Web Token structure requires.

### Modify the code [#modify-the-code]

* Use the client ID of the platform or marketplace from the PayPal Developer dashboard for `clientId`.
* In the given example, the `sellerPayerId` is the payer ID of the receiving seller's PayPal account. You can also use `email` instead of `payer_id` and supply the email address of the seller's PayPal account.

The following examples generate the `PayPal-Auth-Assertion` header in other programming environments.

#### Node.js

```javascript lineNumbers
function encodeObjectToBase64(object) {
  const objectString = JSON.stringify(object);
  return Buffer
    .from(objectString)
    .toString("base64");
}

const clientId = "CLIENT-ID";
const sellerPayerId = "SELLER-PAYER-ID"; // preferred
// const sellerEmail = "SELLER-ACCOUNT-EMAIL"; // use instead if payer-id unknown

const header = {
  alg: "none"
};
const encodedHeader = encodeObjectToBase64(header);

const payload = {
  iss: clientId,
  payer_id: sellerPayerId
  // email: sellerEmail
};
const encodedPayload = encodeObjectToBase64(payload);

const jwt = `${encodedHeader}.${encodedPayload}.`; // json web token
console.log(`Paypal-Auth-Assertion=${jwt}`);
```

#### Java

```java lineNumbers
import org.apache.commons.codec.binary.Base64;

public class Base64Encode {

  public static void main(String[] args) {
    String clientId = "CLIENT-ID";
    String sellerPayerId = "SELLER-PAYER-ID"; // preferred
    // String sellerEmail = "SELLER-ACCOUNT-EMAIL"; // use instead if payer-id unknown

    String header = "{\"alg\":\"none\"}";
    String payload =
      "{\"iss\":\"" + clientId + "\",\"payer_id\":\"" + sellerPayerId + "\"}";
    // "{"iss":"" + clientId + "","email":"" + sellerEmail + ""}";

    byte[] encodedHeader = Base64.encodeBase64(header.getBytes());
    byte[] encodedPayload = Base64.encodeBase64(payload.getBytes());

    String jwt = new String(encodedHeader) +
      "." +
      new String(encodedPayload) +
      "."; // json web token
    System.out.println("Paypal-Auth-Assertion=" + jwt);
  }
}
```

## 2. Create order [#2-create-order]

Before you capture money, [create an order](/api/orders/v2/orders-create). To create an order, copy the following code and modify it as follows:

* Replace `BN-CODE` with your PayPal attribution ID.
* Replace `PAYPAL-AUTH-ASSERTION` with the value you generated in the Generate `PayPal-Auth-Assertion` header section.
* Use the `purchase_units/payee` object to specify the end receiver of the money.
* Use the `purchase_units/payment_instruction/disbursement_mode` field to specify when PayPal disburses the money to the payee after you call [capture order](/api/orders/v2/orders-capture). In this integration, set this field to `DELAYED`.
* Use the `purchase_units/payment_instruction/platform_fees` array to specify fees for the order. Onboard your seller with the [`PARTNER_FEE`](/platforms/seller-onboarding/onboarding-checklist/#features) feature before you use this array.

#### cURL

```javascript lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders
-H 'Content-Type: application/json'
-H 'Authorization: Bearer ACCESS-TOKEN'
-H 'PayPal-Partner-Attribution-Id: BN-CODE'
-H 'PayPal-Auth-Assertion: PAYPAL-AUTH-ASSERTION'
-d '{
    "intent": "CAPTURE",
    "purchase_units": [{
        "amount": {
            "currency_code": "USD",
            "value": "100.00"
            },
            "payee": {
                "email_address": "seller@example.com"
                },
                "payment_instruction": {
                    "disbursement_mode": "DELAYED",
                    "platform_fees": [{
                        "amount": {
                            "currency_code": "USD",
                            "value": "25.00"
                            }
                          }]
                        }
                      }]
                    }'
```

#### Node

```javascript lineNumbers
var express = require('express');
var request = require('request');
express().post('/my-server/create-order', function(req, res) {
	request.post('https://api-m.sandbox.paypal.com/v2/checkout/orders', {
		headers: {
			"Content-Type": "application/json",
			"Authorization": "Bearer ACCESS-TOKEN",
			"PayPal-Partner-Attribution-Id": "BN-CODE",
			"PayPal-Auth-Assertion": "PAYPAL-AUTH-ASSERTION"
		},
		body: {
			"intent": "CAPTURE",
			"purchase_units": [{
				"amount": {
					"currency_code": "USD",
					"value": "100.00"
				},
				"payee": {
					"email_address": "seller@example.com"
				},
				"payment_instruction": {
					"disbursement_mode": "DELAYED",
					"platform_fees": [{
						"amount": {
							"currency_code": "USD",
							"value": "25.00"
						}
					}]
				}
			}],
		},
		json: true
	}, function(err, response, body) {
		if (err) {
			console.error(err);
			return res.sendStatus(500);
		}
		res.json({
			id: body.id
		});
	});
});
```

## 3. Capture order [#3-capture-order]

After your buyer approves the order, call [capture order](/api/orders/v2/orders-capture) to capture the buyer's money.

Copy the following code and modify it as follows:

* Replace `ACCESS-TOKEN` with your access token.
* Replace `BN-CODE` with your [PayPal partner attribution ID](/api/rest/requests/#paypal-partner-attribution-id).
* Replace `PAYPAL-AUTH-ASSERTION` with the value you generated in the Generate `PayPal-Auth-Assertion` header section.

#### cURL

```javascript lineNumbers
curl -v -k -X POST https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T/capture
-H 'Content-Type: application/json'
-H 'Authorization: Bearer ACCESS-TOKEN'
-H 'PayPal-Partner-Attribution-Id: BN-CODE'
-H 'PayPal-Auth-Assertion: PAYPAL-AUTH-ASSERTION'
-d '{}'
```

#### Node

```javascript lineNumbers
var express = require('express');
var request = require('request');
express().post('/my-server/handle-approve/:id', function(req, res) {
	var OrderID = req.params.id;
	request.post('https://api-m.sandbox.paypal.com/v2/checkout/orders/' + OrderID + '/capture', {
		headers: {
			"Content-Type": "application/json",
			"Authorization": "Bearer ACCESS-TOKEN",
			"PayPal-Partner-Attribution-Id": "BN-CODE",
			"PayPal-Auth-Assertion": "PAYPAL-AUTH-ASSERTION"
		}
	}, function(err, response, body) {
		if (err) {
			console.error(err);
			return res.sendStatus(500);
		}
		res.json({
			status: 'success'
		});
	});
});
```

> **Info:** **Note:** You can't capture an order until its status is `APPROVED`. PayPal sets the status to `APPROVED` when the buyer completes the [checkout](/platforms/checkout/) flow.

## 4. Show order details [#4-show-order-details]

To see your order details, pass the order ID as a path parameter in a [show order details](/api/orders/v2/orders-get) request.

Copy the following code and modify it as follows:

* Replace `ACCESS-TOKEN` with your access token.
* Replace `BN-CODE` with your [PayPal partner attribution ID](/api/rest/requests/#paypal-partner-attribution-id).
* Replace `PAYPAL-AUTH-ASSERTION` with the value you generated in the Generate `PayPal-Auth-Assertion` header section.

#### cURL

```javascript lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T
-H "Content-Type: application/json"
-H 'Authorization: Bearer ACCESS-TOKEN'
-H 'PayPal-Partner-Attribution-Id: BN-CODE'
-H 'PayPal-Auth-Assertion: PAYPAL-AUTH-ASSERTION'
```

#### Node

```javascript lineNumbers
var http = require("https");
var options = {
	"method": "GET",
	"hostname": "api-m.sandbox.paypal.com",
	"port": null,
	"path": "/v2/checkout/orders/5O190127TN364715T",
	"headers": {
		"Content-Type": "application/json",
		"Authorization": "Bearer ACCESS-TOKEN",
		"PayPal-Partner-Attribution-Id": "BN-CODE",
		"PayPal-Auth-Assertion": "PAYPAL-AUTH-ASSERTION"
	}
};
var req = http.request(options, function(res) {
	var chunks = [];
	res.on("data", function(chunk) {
		chunks.push(chunk);
	});
	res.on("end", function() {
		var body = Buffer.concat(chunks);
		console.log(body.toString());
	});
});
req.end();
```

A successful request returns an `HTTP 200 OK` status code and a JSON response body that shows order details.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "CREATED",
  "intent": "CAPTURE",
  "purchase_units": [
    {
      "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
      "amount": {
        "currency_code": "USD",
        "value": "100.00"
      }
    }
  ],
  "create_time": "2018-04-01T21:18:49Z",
  "links": [
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://www.paypal.com/checkoutnow?token=5O190127TN364715T",
      "rel": "approve",
      "method": "GET"
    },
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T/capture",
      "rel": "capture",
      "method": "POST"
    }
  ]
}
```

## 5. Disburse money [#5-disburse-money]

After PayPal captures the money, call [`/v1/payments/referenced-payouts-items`](/api/payouts) to disburse it to your seller. In this call, pass a `reference_id`. Retrieve the `reference_id` by calling [show order details](/api/orders/v2/orders-get) and noting the `purchase_units/payments/captures/id` field.

Copy the following code and modify as follows:

* Replace `ACCESS-TOKEN` with your access token.
* Replace `BN-CODE` with your [PayPal partner attribution ID](/api/rest/requests/#paypal-partner-attribution-id).

#### cURL

```javascript lineNumbers
curl -v https://api-m.sandbox.paypal.com/v1/payments/referenced-payouts-items
-XPOST
-H"Content-Type: application/json"
-H"Authorization: Bearer ACCESS-TOKEN"
-H"PayPal-Partner-Attribution-Id: BN-CODE"
-d '{
"reference_id":"29N36144XH0198422",
"reference_type":"TRANSACTION_ID"
}'
```

#### Node

```javascript lineNumbers
var http =require("https");
var options ={
"method":"GET",
"hostname":"api-m.sandbox.paypal.com",
"port":null,
"path":"/v2/checkout/orders/5O190127TN364715T",
"headers":{
"content-type":"application/json",
"Authorization":"Bearer ACCESS-TOKEN",
}
};
var req = http.request(options,
function(res){
var chunks =[];
    res.on("data ",function(chunk){
        chunks.push(chunk);
});
    res.on("end ",function(){
var body =Buffer.concat(chunks);
console.log(body.toString());
})
;});
req.end();
```

A successful request returns an `HTTP 200 OK` status code and a JSON response body that shows order details.

## Next steps [#next-steps]

### [Integration checklist](/platforms/integration-checklist)

Go through the integration checklist before you go live.

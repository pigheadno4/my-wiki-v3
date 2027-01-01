<!-- Source URL: https://developer.paypal.com/platforms/disputes/integrate-disputes.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Disputes APIs
---

# Integrate Disputes APIs (/platforms/disputes/integrate-disputes)



PayPal merchants, partners, and external developers can use the PayPal Disputes API to manage disputes. For concepts, see [Manage disputes and chargebacks](/platforms/disputes/overview).

## Integration steps [#integration-steps]

| Step | Required | Stage                                                     | Description                                                                        |
| ---- | -------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| 1.   | Required | Prerequisite                                              | [Set up your development environment](#set-up-your-development-environment).       |
| 2.   | Optional | [Gather dispute information](#gather-dispute-information) | You can list disputes and show details for a single dispute.                       |
| 3.   | Optional | [Respond to a dispute](#respond-to-a-dispute)             | You can respond to a dispute once you have gathered information about the dispute. |
| 4.   | Optional | [Get started with sandbox](#get-started-with-sandbox)     | You can use sandbox to test out the dispute flows.                                 |

## 1. Set up your development environment [#1-set-up-your-development-environment]

Before you can integrate Disputes, set up your development environment. After you get a token that lets you access protected REST API resources, create sandbox accounts to test your web and mobile apps.

When you create an app, enable Disputes in the App feature options section. For details, see [Get Started](/api/rest/).

Then, return to this page to integrate Disputes.

### PayPal-Auth-Assertion request header [#paypal-auth-assertion-request-header]

Ensure you include the PayPal-Auth-Assertion request header when using an access token to make third party API calls on behalf of another merchant.

It is an API client-provided JSON Web Token (JWT) assertion that identifies the merchant. To use this header, you must get consent to act on behalf of a merchant. For more details, see [HTTP request headers](/api/rest/requests/#http-request-headers).

## 2. Gather dispute information [#2-gather-dispute-information]

To gather information about a dispute, you can show dispute details for a single dispute or you can list disputes to see all the disputes associated with an account.

### List disputes [#list-disputes]

Merchants and partners can list the disputes related to an account using the [list disputes](/api/customer-disputes/v1/disputes-list) API. The response shows you some basic information about the dispute. You can filter the results based on query parameters when you list disputes. For example, you can use the `disputed_transaction_id parameter` to filter the results only to show disputes related to a particular transaction

#### Request

```text lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v1/customer/disputes/ \

-H 'Content-Type: application/json' \

-H 'Authorization: Bearer ACCESS_TOKEN'
```

#### Response

```json lineNumbers
{
  "items": [
    {
      "dispute_id": "PP-000-003-648-191",
      "create_time": "2017-01-24T10:41:35.000Z",
      "update_time": "2017-01-24T11:40:32.000Z",
      "status": "WAITING_FOR_SELLER_RESPONSE",
      "reason": "MERCHANDISE_OR_SERVICE_NOT_RECEIVED",
      "dispute_state": "REQUIRED_OTHER_PARTY_ACTION",
      "dispute_amount": {
        "currency_code": "USD",
        "value": "50.00"
      },
      "links": [
        {
          "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-003-648-191",
          "rel": "self",
          "method": "GET"
        }
      ]
    },
    {
      "dispute_id": "PP-000-003-648-175",
      "create_time": "2017-01-24T10:37:23.000Z",
      "update_time": "2017-01-24T11:32:32.000Z",
      "status": "UNDER_REVIEW",
      "reason": "UNAUTHORISED",
      "dispute_amount": {
        "currency_code": "USD",
        "value": "20.00"
      },
      "links": [
        {
          "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-003-648-175",
          "rel": "self",
          "method": "GET"
        }
      ]
    },
    {
      "dispute_id": "PP-R-003-648-191",
      "create_time": "2022-05-24T10:41:35.000Z",
      "update_time": "2022-05-24T11:40:32.000Z",
      "status": "WAITING_FOR_SELLER_RESPONSE",
      "reason": "MERCHANDISE_OR_SERVICE_NOT_RECEIVED",
      "dispute_state": "REQUIRED_OTHER_PARTY_ACTION",
      "dispute_asset": {
        "asset_symbol": "BTC",
        "quantity": "5.01"
      },
      "links": [
        {
          "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-003-648-191",
          "rel": "self",
          "method": "GET"
        }
      ]
    }
  ],
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes",
      "rel": "first",
      "method": "GET"
    }
  ]
}
```

A successful request returns the HTTP 200 OK status code and a JSON body that includes the list of disputes.

For a full list of query parameters and detailed information about response structure, see [list disputes](/api/customer-disputes/v1/disputes-list) in the API reference.

### Show dispute details [#show-dispute-details]

Merchants can use the [show dispute](/api/customer-disputes/v1/disputes-get) details API to retrieve details about a dispute to retrieve details about a dispute. The dispute details response contains HATEOAS [links](/api/customer-disputes/v1#disputes_get!c=200\&path=links\&t=response) listing all the applicable actions merchants can complete on the dispute. At any given point in the dispute lifecycle, the merchant can refer to the HATEOAS links provided in the dispute details response to identify various ways in which they can respond to the dispute.

You specify the dispute ID in the URI to fetch details about a single dispute.

#### Request

```text lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-4012 \

-H 'Content-Type: application/json' \

-H 'Authorization: Bearer ACCESS_TOKEN
```

#### Response

```json lineNumbers
{
  "dispute_id": "PP-D-4012",
  "create_time": "2019-04-11T04:18:00.000Z",
  "update_time": "2019-04-21T04:19:08.000Z",
  "disputed_transactions": [...],
  "reason": "MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED",
  "status": "RESOLVED",
  "dispute_amount": {...},
  "dispute_outcome": {...},
  "dispute_life_cycle_stage": "CHARGEBACK",
  "dispute_channel": "INTERNAL",
  "messages": [...],
  "extensions": {...},
  "offer": {},
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-4012",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

A successful request returns the HTTP 200 OK status code, and a JSON body that includes the details about the dispute queried.

**Note**: The fields in the response depend on whether you access this call through first- or third-party access. For example, if the merchant shows dispute details through third-party access, the customer's email ID does not show up.

For additional information, see [show dispute details](/api/customer-disputes/v1/disputes-get) in the API reference.

## 3. Respond to a dispute [#3-respond-to-a-dispute]

Merchants and partners can use the information from the gathering information step to appropriately respond to a dispute. They can refer to the HATEOAS [links](/api/customer-disputes/v1#disputes_get!c=200\&path=links\&t=response) returned as part of the [dispute details](/api/customer-disputes/v1/disputes-get) API to understand which respond options are available to the merchant at any given point of time during the dispute case lifecycle.

The ways you can respond to a dispute depends upon various factors. One such important factor is the lifecycle stage of the dispute which you get as the value for the [`dispute_life_cycle_stage`](/api/customer-disputes/v1#disputes_get!c=200\&path=dispute_life_cycle_stage\&t=response) attribute of the dispute details API response.

### Inquiry stage [#inquiry-stage]

The inquiry stage occurs immediately after a customer initiates a dispute by reporting a problem in the Resolution Center. It intends to let the buyer and merchant resolve the dispute amicably without PayPal's involvement.

In scenarios where the two parties cannot resolve the issue, and the case is escalated to PayPal, it moves to the [claim stage](#claim-stage).

During the inquiry stage, a merchant can respond to the dispute in multiple ways. They can send messages to the other party, make offers to the other party, or provide tracking details as proof of fulfillment, to name a few.

### Claim stage [#claim-stage]

If the customer and merchant cannot resolve the dispute within the inquiry period, the customer or merchant can escalate the dispute to PayPal.

The dispute then enters the claim stage. Note that this is true only for internal PayPal disputes. Regarding external chargebacks, the respective financial institutions handle the adjudication. In the claim stage, the merchant can respond by [providing evidence](#provide-evidence) or they can [accept the claim](#accept-claim).

Merchants can also [appeal](#appeal-dispute) cases that don't go in their favor. To know whether they can appeal a case, merchants can refer to the HATEOAS [links](/api/customer-disputes/v1#disputes_get!c=200\&path=links\&t=response) returned as part of the dispute details response.

### Send a message to the other party [#send-a-message-to-the-other-party]

To [send a message to the other party](/api/customer-disputes/v1#disputes_send-message), include the dispute ID in the request URI and add the message content in the JSON request body.

**Note**: Merchants can also attach documents and pictures to the message. To do so, they must send a multipart request instead of a JSON one.

A successful request returns the HTTP 200 OK status code and a JSON response body with a dispute link.

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-000-651-454/send-message \
-H 'Content-Type: application/json' \
-H 'Authorization: Bearer ACCESS_TOKEN' \
-d '{
  "message": "Shipment is in progress."
}'
```

#### Multipart Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-000-651-454/send-message \
  --header 'Content-Type: multipart/form-data' \
  -H 'Authorization: Bearer ACCESS_TOKEN' \
  -F 'input={
    "message": "Shipment is in progress."
  };type=application/json' \
  -F 'file1=@doc.pdf;type=application/pdf'
```

#### Response

```json lineNumbers
{
  "links": [
    {
      "rel": "self",
      "method": "GET",
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-000-651-454"
    }
  ]
}
```

For additional information, see [send message](/api/customer-disputes/v1#disputes_send-message) in the API reference.

### Make an offer to resolve a dispute [#make-an-offer-to-resolve-a-dispute]

The merchant can make an offer to the buyer to resolve the dispute. To know which offers are applicable for a particular dispute, refer to the [allowed response options](/api/customer-disputes/v1#disputes_get!c=200\&path=allowed_response_options\&t=response) for [makeoffer](/api/customer-disputes/v1#disputes_get!c=200\&path=allowed_response_options/make_offer\&t=response) in the [dispute details](/api/customer-disputes/v1/disputes-get) API response.

Review the description for each [offer type](/api/customer-disputes/v1#disputes_get!c=200\&path=allowed_response_options/make_offer/offer_types\&t=respons) to determine the information the merchant should send with the request for that type.

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-000-651-454/make-offer \
-H 'Content-Type: application/json' \
-H 'Authorization: Bearer ACCESS_TOKEN' \
-d '{
  "note": "Offer refund with replacement item.",
  "offer_amount": {
    "currency_code": "USD",
    "value": "23"
  },
  "offer_type": "REFUND_WITH_REPLACEMENT"
}'
```

#### Response

```json lineNumbers
{
  "links": [
    {
      "rel": "self",
      "method": "GET",
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-000-651-454"
    }
  ]
}
```

A successful request returns the HTTP 200 OK status code and a JSON response body with a dispute link.

### Accept claim [#accept-claim]

The merchant can accept liability for a dispute using the [accept claim](/api/customer-disputes/v1#disputes_accept-claim) API. When a merchant accepts a claim, the dispute closes in the buyer's favor, and PayPal automatically refunds money to the buyer from the merchant's account.

In addition to specifying the ID of the dispute in the URI, the merchant can specify one or more optional [parameters](/api/customer-disputes/v1#disputes_accept-claim) in the JSON request body:

* `note`- Notes for acceptance of the customer's claim.
* `accept_claim_reason`- Reason for acceptance of the customer's claim.         For more information, see [accept claim reasons](/api/customer-disputes/v1#definition-accept_claim_reason).
* `invoice_id`- The ID of the invoice for the refund.

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-27803/accept-claim \
-H 'Content-Type: application/json' \
-H 'Authorization: Bearer ACCESS_TOKEN' \
-d '{
  "note": "Full refund to the customer."
}'
```

#### Response

```json lineNumbers
{
"links": [
{
"rel": "self",
"method": "GET",
"href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-27803"
}
]
}
```

A successful request returns the HTTP 200 OK status code and a JSON response body that includes a link to the dispute.

For additional information, see [accept claim](/api/customer-disputes/v1#disputes_accept-claim) in the API reference.

### Provide evidence [#provide-evidence]

Buyers and merchants can [provide evidence](/api/customer-disputes/v1#disputes_provide-evidence) for a dispute. Merchants can provide evidence for disputes with the `WAITING_FOR_SELLER_RESPONSE` status, while buyers can provide evidence for disputes with the `WAITING_FOR_BUYER_RESPONSE` status.

The evidence should be relevant to the [reason](/api/customer-disputes/v1#definition-dispute_reason) for the dispute. To determine the type of [evidence](/api/customer-disputes/v1#disputes_get!c=200\&path=evidences/evidence_type\&t=response) requested, merchants can refer to the [evidence array](/api/customer-disputes/v1#disputes_get!c=200\&path=evidences\&t=response) returned as part of the [dispute details API](/api/customer-disputes/v1/disputes-get) response. They can look at the [evidence type](/api/customer-disputes/v1#disputes_get!c=200\&path=evidences/evidence_type\&t=response) of the [evidence](/api/customer-disputes/v1#definition-evidence) objects with the [source](/api/customer-disputes/v1#disputes_get!c=200\&path=evidences/source\&t=response) labeled as `REQUESTED_FROM_SELLER`.

Depending on the `evidence_type`, the merchant might also need to provide additional information like `refund_ids` or `tracking_info` as part of the [evidence info](/api/customer-disputes/v1#definition-evidence_info) object. They can also add any relevant `notes` or `documents` to the request.

* The maximum length of notes can be 2000 characters.
* For constraints and rules regarding documents, see [documents](#documents).

To make this request, specify the dispute ID in the URI and the evidence in the JSON request body.

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-27803/provide-evidence \
  -H 'Authorization: Bearer ACCESS_TOKEN' \
  -H 'Content-Type: multipart/form-data' \
  -F 'input={
    "evidences": [
      {
        "evidence_type": "PROOF_OF_FULFILLMENT",
        "evidence_info": {
          "tracking_info": [
            {
              "carrier_name": "FEDEX",
              "tracking_number": "122533485"
            }
          ]
        },
        "notes": "Test"
      }
    ]
  };type=application/json' \
  -F 'file1=@NewDoc.pdf;type=application/pdf'
```

#### Response

```json lineNumbers
{
  "links": [
    {
      "rel": "self",
      "method": "GET",
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-27803"
    }
  ]
}
```

A successful request returns the HTTP 200 OK status code and a JSON response body with a dispute link.

For information about dispute reasons associated with evidence types, see [dispute reasons](#disputes-reasons). For additional information, see [provide evidence](/api/customer-disputes/v1#disputes_provide-evidence) in the API reference.

### Escalate dispute to claim [#escalate-dispute-to-claim]

If either party is unsatisfied with the other party's response during the inquiry stage, they can [escalate](/api/customer-disputes/v1/disputes-escalate) the dispute to a PayPal claim to resolve it. After this, the dispute moves to the claim stage.

You need to specify the dispute ID in the URL and include a note about the escalation in the JSON request body.

#### Request

```text lineNumbers
curl "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-R-KPE-22563488/escalate" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -d '{
  "note": "Escalating to PayPal claim for resolution."
}'
```

#### Response

```json lineNumbers
{
  "links": [{
    "rel": "self",
    "method": "GET",
    "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-R-KPE-22563488"
  }]
}
```

A successful request returns the HTTP 200 OK status code and a JSON response body that includes a link to the dispute.

### Appeal dispute [#appeal-dispute]

If a merchant loses a dispute for any reason, they can [appeal](/api/customer-disputes/v1/disputes-appeal) the lost dispute by ID if the case is appealable. To know whether a dispute is appealable, the merchant can refer to the HATEOAS [links](/api/customer-disputes/v1#disputes_get!c=200\&path=links\&t=response) returned as part of the [dispute details](/api/customer-disputes/v1/disputes-get) response for that dispute.

The merchant can appeal the dispute using the [appeal dispute API](/api/customer-disputes/v1/disputes-appeal). Specify the dispute ID in the URL and submit new evidence as a document or notes in the JSON request body. The evidence can include:

* Proof of delivery: Includes a tracking number.
* Proof of refund: Includes a refund ID and can also include notes or logs.

The maximum length of notes can be 2000 characters. For constraints and rules regarding documents, see [documents](/v5/disputes/integrate#documents).

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-27803/appeal \
  -H 'Content-Type: multipart/form-data' \
  -H 'Authorization: Bearer ACCESS_TOKEN' \
  -F 'input={
    "evidences": [
      {
        "evidence_type": "PROOF_OF_FULFILLMENT",
        "evidence_info": {
          "tracking_info": [
            {
              "carrier_name": "FEDEX",
              "tracking_number": "122533485"
            }
          ]
        },
        "notes": "Test"
      }
    ]
  };type=application/json' \
  -F 'file1=@NewDoc.pdf;type=application/pdf'
```

#### Response

```json lineNumbers
{
  "links": [
    {
      "rel": "self",
      "method": "GET",
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-D-27803"
    }
  ]
}
```

For any additional information, see [appeal dispute](/api/customer-disputes/v1/disputes-appeal) in the API reference.

### Acknowledge returned item [#acknowledge-returned-item]

For a dispute labeled `MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED`, the merchant can offer a full refund to the customer in exchange for the return of the item using the [make offer](/api/customer-disputes/v1#disputes_make-offer) API. The acknowledge return item response option becomes available to the merchant after the buyer reports to PayPal that they have shipped the item for return. The merchant can use the [acknowledge returned item API](/api/customer-disputes/v1#disputes_acknowledge-return-item) to acknowledge the item return.

To know more about the various acknowledgment types, see [acknowledgment type](/api/customer-disputes/v1#definition-acknowledgement_type).

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-000-651-454/acknowledge-return-item \
-H 'Content-Type: application/json' \
-H 'Authorization: Bearer ACCESS_TOKEN' \
-d '{
  "note": "I have received the item back.",
  "acknowledgement_type": "ITEM_RECEIVED"
}'
```

#### Response

```json lineNumbers
{
  "links": [
    {
      "rel": "self",
      "method": "GET",
      "href": "https://api-m.sandbox.paypal.com/v1/customer/disputes/PP-000-000-651-454"
    }
  ]
}
```

A successful request returns the HTTP 200 OK status code and a JSON response body that includes a link to the dispute.

For additional information, see [acknowledge returned item](/api/customer-disputes/v1#disputes_acknowledge-return-item) in the API reference.

## Dispute reasons [#dispute-reasons]

The information required from the merchant to contest a dispute or chargeback varies depending on the dispute [reason](/api/customer-disputes/v1#definition-dispute_reason). While the following tables offer a broad overview of the information typically sought initially, confirming the specific `evidence_type` under [evidence](/api/customer-disputes/v1/#definition-evidence) requested by PayPal before submission is crucial. Review the evidence with the source `REQUESTED_FROM_SELLER` to identify the evidence requested by the merchant.

It's important to note that PayPal may request additional information from the merchant multiple times throughout the dispute's lifecycle. If further clarification is required, the case [status](/api/customer-disputes/v1#definition-status) will transition to `WAITING_FOR_SELLER_RESPONSE`. PayPal communicates details about the sought-after information through the `evidence_type`, with the source being `REQUESTED_FROM_SELLER`. See [evidence](/api/customer-disputes/v1#definition-evidence).

### MERCHANDISE\_OR\_SERVICE\_NOT\_RECEIVED [#merchandise_or_service_not_received]

The customer did not receive the merchandise or service.

| Evidence type          | Required                                                                                                                                                                                              |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `PROOF_OF_FULFILLMENT` | `tracking_info`<br />                  `tracking_number``carrier_name`or `note` or [`document`](#documents). For example, a document can be a proof of delivery signature or a proof of receipt copy. |
| `PROOF_OF_REFUND`      | `refund_ids`<br />                                                                                                                                                                                    |

### MERCHANDISE\_OR\_SERVICE\_NOT\_AS\_DESCRIBED [#merchandise_or_service_not_as_described]

The customer reports that the merchandise or service was not as described.

| Evidence type     | Required                                                                                                                                                    |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `OTHER`           | A `note` or [`document`](#documents). For example, a document can be a description, item URL, return policy, or a copy of a contract or an affidavit.<br /> |
| `PROOF_OF_REFUND` | A set of `refund_ids`.<br />                                                                                                                                |

### UNAUTHORISED [#unauthorised]

The customer did not authorize purchase of the merchandise or service.

| Evidence type          | Required                                                                                                                             |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `PROOF_OF_FULFILLMENT` | `tracking_number``carrier_name`                                                                                                      |
| `PROOF_OF_REFUND`      | The `refund ID`.<br />                                                                                                               |
| `OTHER`                | A `note` or [`document`](#documents). For example, a document can be a proof of delivery signature or a proof of receipt copy.<br /> |

### CREDIT\_NOT\_PROCESSED [#credit_not_processed]

The credit transaction was not processed for the customer.

| Evidence type     | Required                                                                                        |
| ----------------- | ----------------------------------------------------------------------------------------------- |
| `PROOF_OF_REFUND` | The refund ID.<br />                                                                            |
| `OTHER`           | A `note` or [`document`](#documents). For example, a document can be a credit due reason.<br /> |

### DUPLICATE\_TRANSACTION [#duplicate_transaction]

The transaction was a duplicate.

| Evidence type     | Required                                    |
| ----------------- | ------------------------------------------- |
| `PROOF_OF_REFUND` | The refund ID.<br />                        |
| `OTHER`           | A `note` or [`document`](#documents).<br /> |

### INCORRECT\_AMOUNT [#incorrect_amount]

The customer was charged an incorrect amount.

| Evidence type     | Required                                                                                              |
| ----------------- | ----------------------------------------------------------------------------------------------------- |
| `PROOF_OF_REFUND` | The refund ID, for the difference in amount.<br />                                                    |
| `OTHER`           | A `note` or [`document`](#documents). For example, a document can be a price difference reason.<br /> |

### PAYMENT\_BY\_OTHER\_MEANS [#payment_by_other_means]

The customer paid for the transaction through other means.

| Evidence type     | Required                                           |
| ----------------- | -------------------------------------------------- |
| `PROOF_OF_REFUND` | The refund ID, for the difference in amount.<br /> |
| `OTHER`           | A `note` or [`document`](#documents).<br />        |

### CANCELED\_RECURRING\_BILLING [#canceled_recurring_billing]

The customer was incorrectly charged because he or she canceled recurring billing.

| Evidence type     | Required                                                                                             |
| ----------------- | ---------------------------------------------------------------------------------------------------- |
| `PROOF_OF_REFUND` | The refund ID, for the difference in amount.<br />                                                   |
| `OTHER`           | A `note` or [`document`](#documents). For example, a document can be a subscription agreement.<br /> |

### OTHER [#other]

| Evidence type     | Required                                    |
| ----------------- | ------------------------------------------- |
| `PROOF_OF_REFUND` | The refund ID.<br />                        |
| `OTHER`           | A `note` or [`document`](#documents).<br /> |

## 4. Get started with sandbox [#4-get-started-with-sandbox]

To test disputes on the sandbox, disputes API provides some sandbox-only APIs to facilitate the testing process. Additional setup is required before merchants can start creating disputes in the sandbox.

### Sandbox-only methods [#sandbox-only-methods]

In the sandbox, you can create a dispute, update the dispute status, or settle the dispute. To create a dispute in the sandbox, set up buyer-side credentials. You do not need to set up the buyer-side credentials to update the dispute status or settle a dispute. For more information, see [update dispute status](/api/customer-disputes/v1#disputes_require-evidence) and [settle dispute](/api/customer-disputes/v1/disputes-adjudicate) in the API reference.

### Set up buyer-side credentials to create a dispute in the sandbox [#set-up-buyer-side-credentials-to-create-a-dispute-in-the-sandbox]

To create a dispute in the sandbox, set up buyer-side credentials using the following steps:

1. **Configure your REST app**

Set up your REST app with the following scope:

`https://uri.paypal.com/services/disputes/create` = `DISPUTE_CREATE`

Contact your PayPal account manager to enable this setting.

2. **Get permission from the buyer**

To get permission from the buyer to create disputes on their behalf, complete the steps:

1. To create a **Log in with PayPal** button, follow the steps to 'Enable Log in with PayPal' and 'Add Log in with PayPal button' from the [Log in with PayPal integration guide](/log-in/build).
2. In Step 2, choose the [Generate button](/log-in/generate-button) option for a quicker setup. This will create a button for you using your application ID (client ID). Set the scope to `openid`, and ensure the return URL matches the one configured for your application in Step 1 of the guide.
3. Create a personal sandbox account to use as a buyer's account. Log in with this account after clicking on the generated button and providing consent after login.

3. **Generate access token**

Use the following code to generate an access token. Use the `CLIENT_ID` and secret access token for the merchant to access the PayPal Dispute API.

```bash lineNumbers
curl -v -X POST "https://api-m.sandbox.paypal.com/v1/oauth2/token" \
    -u "CLIENT_ID:CLIENT_SECRET" \
    -H "Content-Type: application/x-www-form-urlencoded" \
    -d "grant_type=client_credentials"
```

4. **Generate JSON web token for PayPal authorization assertion**

Use the following HTML code to generate the JSON Web Token (JWT). You can run this code in any HTML sandbox environment or save it as an HTML file to open in a browser. Before running the code, replace `CLIENT_ID` with the merchant's REST API client ID and `BUYER_EMAIL` with the buyer's email address. The JSON Web Token is generated as output.

```html lineNumbers
<span id='cwppButton'></span>
<html>
  <script>
    function base64url(source) {
      var encodedSource = btoa(source);
      encodedSource = encodedSource.replace(/=+$/, '');
      encodedSource = encodedSource.replace(/\+/g, '-');
      encodedSource = encodedSource.replace(/\//g, '-');
      return encodedSource;
    }
    function generateJWT() {
      var header = {"alg": "none", "typ": "JWT"};
      var data = {"iss":"CLIENT_ID", "email" : "BUYER_EMAIL" };
      document.write(base64url(JSON.stringify(header)) + "." +
      base64url(JSON.stringify(data)) + ".");
    }
  </script>
  <body onload="generateJWT()"/>
<html>
```

5. **Create a transaction using the buyer's account**

Login to the buyer account you created in Step 2 and use it to send money to the business account you used to create the application.

This is the transaction you will use to create a dispute. Go to the sandbox [activity](https://www.sandbox.paypal.com/myaccount/activities/) page for the personal account and note the transaction ID of the transaction you just performed. In the next step, use this transaction ID to create a dispute.

6. **Create the dispute**

Use the following cURL code to create the dispute, replacing the `ACCESS_TOKEN`, `JWT-TOKEN`, and `BUYER-TRANSACTION-ID` with their respective values. The `ACCESS_TOKEN` is the access token from Step 3, `JWT-TOKEN` is the JSON Web Token from Step 4, and the `BUYER-TRANSACTION-ID` is the buyer transaction ID from Step 5.

```bash lineNumbers
curl -X POST "https://api-m.sandbox.paypal.com/v1/customer/disputes" \
-H "Authorization: Bearer ACCESS_TOKEN" \
-H 'Content-Type: multipart/form-data' \
-H "PayPal-Auth-Assertion: JWT-TOKEN" \
-F 'input={"disputed_transactions": [{
      "buyer_transaction_id": "BUYER-TRANSACTION-ID"
    }],
    "reason": "MERCHANDISE_OR_SERVICE_NOT_RECEIVED",
    "dispute_amount": { "currency_code":"USD", "value": "7.50" },
    "extensions": {
        "merchant_contacted": true,
        "merchant_contacted_outcome": "NO_RESPONSE",
        "merchandize_dispute_properties": {
          "issue_type": "PRODUCT"
        }
    }
};type=application/json'
```

7. **Create a chargeback**

Use the following code to pass the access token and the seller transaction ID to create a chargeback. The `ACCESS_TOKEN` is the access token from Step 3, and `SELLER_TRANSACTION_ID` can be obtained from the [activity](https://www.sandbox.paypal.com/activities/) page of the business account you used to send money in Step 5. Ensure you use a credit card for the send money operation to make the transaction eligible for a chargeback.

**Note**: Update the `receive_date` and `money_movement_date` to the current value and `response_date` to a future value.

```bash lineNumbers
curl -X POST "https://api-m.sandbox.paypal.com/v2/customer-support/process-chargeback" \
-H "Authorization: Bearer <ACCESS_TOKEN>" \
-H "Content-Type: application/json" \
--data-raw '{
    "adjacency": "PAYPAL",
    "file_layout": "ATCK_CB",
    "financial_institution": {
        "processor": "FDMS"
    },
    "transaction": {
        "id_enc": "<SELLER_TRANSACTION_ID>",
        "amount": {
            "currency_code": "EUR",
            "value": "100"
        }
    },
    "instrument": {
        "card_brand": "VISA",
        "credit_card_transaction_id": "",
        "external": false
    },
    "dispute": {
        "id": null,
        "stage": "CHARGEBACK",
        "response_date": "2023-07-16T12:05:22.544Z",
        "status": "2",
        "amount": {
            "currency_code": "EUR",
            "value": "15"
        },
        "receive_date": "2023-06-16T12:05:22.544Z",
        "event_code": "CHARGEBACK_INITIATED",
        "money_movement_date": "2023-06-16T12:05:22.544Z",
        "event_type": "DEBIT",
        "chargeback_type": "REPORTED_TO_PROCESSOR",
        "processor_info": {
            "reference_number": "31639435342702423793399",
            "reason_code": "4853",
            "notes": "TEST_MEMO",
            "additional_info": []
        }
    },
    "processor_auxiliary_info": {}
}'
```

## Change the dispute reason [#change-the-dispute-reason]

### Set up buyer-side credentials to create a dispute in the sandbox [#set-up-buyer-side-credentials-to-create-a-dispute-in-the-sandbox-1]

To change the reason for a dispute in the sandbox, set up buyer-side credentials using the following steps:

1. **Configure your REST app**

Set up your REST app with the following scope:

`https://uri.paypal.com/services/disputes/update-buyer` = `UPDATE_BUYER`

Contact your PayPal account manager to enable this setting.

2. **Get permission from the buyer**

To get permission from the buyer to create disputes on their behalf, complete the following steps:

1. To create a **Log in with PayPal** button, follow the steps to 'Enable Log in with PayPal' and 'Add Log in with PayPal button' from the [Log in with PayPal integration](/log-in/build) guide.
2. In Step 2, choose the [Generate button](/log-in/generate-button) option for a quicker setup. This will create a button for you using your application ID (client ID). Set the scope to `openid`, and ensure the return URL matches the one configured for your application in Step 1 of the guide.
3. After you click on the generated button, log into the buyer account associated with the dispute requiring a change reason and provide consent after you log in.

3. **Generate access token**

Use the following code to generate an access token. Use the `CLIENT_ID` and `CLIENT_SECRET` (secret key) for the merchant to access the PayPal Dispute API.

```bash lineNumbers
url -v -X POST "https://api-m.sandbox.paypal.com/v1/oauth2/token" \
    -u "CLIENT_ID:CLIENT_SECRET" \
    -H "Content-Type: application/x-www-form-urlencoded" \
    -d "grant_type=client_credentials"
```

4. **Generate JSON web token for PayPal authorization assertion**

Use the following HTML code to generate the JSON Web Token (JWT).

You can run this code in any HTML sandbox environment or save it as an HTML file to open in a browser. Before running the code, replace `CLIENT_ID` with the merchant's REST API client ID and `BUYER_EMAIL` with the buyer's email address. The output contains the JSON Web Token.

```bash lineNumbers
<span id='cwppButton'></span>
<html>
  <script>
    function base64url(source) {
      var encodedSource = btoa(source);
      encodedSource = encodedSource.replace(/=+$/, '');
      encodedSource = encodedSource.replace(/\+/g, '-');
      encodedSource = encodedSource.replace(/\//g, '-');
      return encodedSource;
    }
    function generateJWT() {
      var header = {"alg": "none", "typ": "JWT"};
      var data = {"iss":"CLIENT_ID", "email" : "BUYER_EMAIL" };
      document.write(base64url(JSON.stringify(header)) + "." +
      base64url(JSON.stringify(data)) + ".");
    }
  </script>
  <body onload="generateJWT()"/>
<html>
```

5. **Change the dispute reason**

Use the following cURL code to change the reason for a dispute.

Replace `ACCESS_TOKEN`, `JWT-TOKEN`, `BUYER-TRANSACTION-ID`, and `DISPUTE-ID` with their respective values:

* `ACCESS_TOKEN`: The access token obtained from Step 2.
* `JWT-TOKEN`: The JWT obtained from Step 3.
* `DISPUTE-ID`: The ID of the dispute for which you want to change the reason.
* `BUYER-TRANSACTION-ID`: The buyer's transaction ID associated with the dispute.

```bash lineNumbers
curl -X POST "https://api-m.sandbox.paypal.com/v1/customer/disputes/DISPUTE-ID/change-reason" \
-H "Authorization: Bearer ACCESS_TOKEN" \
-H "Content-Type: multipart/related" \
-H "PayPal-Auth-Assertion: JWT-TOKEN" \
-F 'input={
    "reason": "MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED",
    "note": "change reason":
    [
        "BUYER-TRANSACTION-ID"
    ],
    "item_info":
    [
        {
            "item_name": "item 1",
            "item_quantity": "2",
            "reason": "MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED",
            "item_type": "PRODUCT",
            "product_details":
            {
                "sub_reason": "DELAYED",
                "category": "OTHER"
            },
            "expected_refund":
            {
                "currency_code": "USD",
                "value": "10"
            }
        }
    ]
};type=application/json'
```

## Negative testing for disputes [#negative-testing-for-disputes]

You can use simulation to test your disputes. For more information, see [Simulate error scenarios](/platforms/disputes/reference/dispute-api-test-values).

## Documents [#documents]

The following rules apply to document file types and sizes:

1. The party can upload up to 50 MB of files per request.
2. Individual files must be smaller than 10 MB.
3. The supported file formats are JPG, JPEG, GIF, PNG, and PDF.

## Additional information [#additional-information]

* [Disputes Frequently Asked Questions (FAQ)](/v5/disputes/faqs)
* [Disputes and webhooks](/platforms/disputes/overview)
* [Simulate error scenarios](/platforms/disputes/reference/dispute-api-test-values)
* [Disputes, claims, chargebacks, and bank reversals](https://www.paypal.com/brc/article/customer-disputes-claims-chargebacks-bank-reversals)
* [Disputes API reference](/api/customer-disputes/v1)

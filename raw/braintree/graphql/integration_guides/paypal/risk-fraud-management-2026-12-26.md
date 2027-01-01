<!-- Source URL: https://developer.paypal.com/braintree/graphql/integration_guides/paypal/risk-fraud-management -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: Braintree related link (official Markdown) -->

---
title: PayPal
slug: /graphql/integration_guides/paypal/risk-fraud-management/
createTime: '2025-04-02T01:19:52.171Z'
updateTime: '2025-05-01T13:29:05.324Z'
---



# Risk and fraud management

PayPal requires risk-related data to properly mitigate transaction risks while setting up payment methods andprocessing payments.


## Pass risk management data


- Call theCreateTransactionRiskContextmutation to send risk-related data to PayPal. The mutation sends aclientMetadataId.
Contact the PayPal sales team to determine the list of key-value pairs to include in the API call.It depends on your industry and the data you have available.### Mutation
```graphql
mutation CreateTransactionRiskContext(
  $input: CreateTransactionRiskContextInput!
) {
  createTransactionRiskContext(input: $input) {
    clientMetadataId
    paypalRiskCorrelationId
  }
}

```


### Variables,
```json
{
  "input": {
    "riskContext": {
      "fields": [
        {
          "name": "sender_account_id",
          "value": "xyz123"
        },
        {
          "name": "txn_count_total",
          "value": "15987"
        }
      ]
    }
  }
}
```

### Response
```json
{
  "data": {
    "createTransactionRiskContext": {
      "clientMetadataId": "01e59aa07d2187e13b1bf9cf42a45596",
      "paypalRiskCorrelationId": "01e59aa07d2187e13b1bf9cf42a45596"
    }
  }
}
```
2. Pass the clientMetadataId either when savingor charging the payment method. Itis when the risk evaluation happens.


## Pass device data


- Gather device data from your customers.
- Pass the collected information through thedeviceDataparameter insideriskData. Including device data increases the accuracy in determining fraudulent transactions.

### Mutation
```graphql
mutation ChargePayPalAccount($input: ChargePayPalAccountInput!) {
  chargePayPalAccount(input: $input) {
    transaction {
      id
      amount {
        value
        currencyCode
      }
      paymentMethodSnapshot {
        ... on PayPalTransactionDetails {
          captureId
          payerStatus
        }
      }
    }
  }
}

```


### Variables,
```json
{
  "input": {
    "paymentMethodId": "id_of_payment_method",
    "transaction": {
      "amount": "10.00",
      "orderId": "id_of_order",
      "riskData": {
        "customerBrowser": "web_browser_type",
        "customerIp": "ip_address",
        "deviceData": "device_type"
      },
      "vaultPaymentMethodAfterTransacting": {
        "when": "ON_SUCCESSFUL_TRANSACTION"
      }
    },
    "options": {
      "customField": "PayPal custom field",
      "description": "Description for PayPal email reciept"
    }
  }
}
```

### Response
```json
{
  "data": {
    "chargePayPalAccount": {
      "transaction": {
        "id": "id_of_transaction",
        "amount": {
          "value": "10.00",
          "currencyCode": "USD"
        },
        "paymentMethodSnapshot": {
          "captureId": "id_of_capture",
          "payerStatus": "VERIFIED"
        }
      }
    }
  },
  "extensions": {
    "requestId": "a-uuid-for-the-request"
  }
}
```
**NOTE**
You can pass the device data if it is not a recurring transaction initiated from Vault records. It helps reduce decline rates.



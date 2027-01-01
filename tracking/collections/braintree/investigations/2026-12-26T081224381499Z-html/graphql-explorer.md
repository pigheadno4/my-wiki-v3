# GraphQL Explorer · public landing page

[Source](https://developer.paypal.com/braintree/graphql/explorer/) · 2026-12-26

Authenticate to use Explorer

Explore and build your queries and mutations using the explorer by authenticating with a Sandbox account.

**Sign in to your sandbox**

Give the explorer access to your sandbox account

**Create a Sandbox account**

Complete a quick signup and verify your email This connection will last for 30 days.

## Public starter example

The page includes these sample values before sign-in. No query or mutation was executed.


```graphql
mutation ChargePaymentMethod($input: ChargePaymentMethodInput!) {
  chargePaymentMethod(input: $input) {
    transaction{
      id
      status
    }
  }
}
```



```json
{
  "input": {
    "paymentMethodId": "fake-valid-nonce",
    "transaction": {
      "amount": "1.00"
    }
  }
}
```


<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-facilitator-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentFacilitatorInput

Input · GraphQL API

Details of the payment facilitator.

## Fields

- `id` (`ID!`) — required: Unique identifier for the Payment Facilitator given by the Card Schemes.
- `subMerchantDetails` (`SubMerchantDetailsInput!`) — required: Details of the sub-merchant.

## Used by

- [TransactionInput](/braintree/graphql/reference/types/transaction-input) — Input; paymentFacilitator

## GraphQL definition

```graphql
input PaymentFacilitatorInput {
  id: ID!
  subMerchantDetails: SubMerchantDetailsInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

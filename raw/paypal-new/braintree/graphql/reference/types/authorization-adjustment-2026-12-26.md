<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/authorization-adjustment.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AuthorizationAdjustment

Object · GraphQL API

Records of authorization adjustments performed when a transaction is captured for less or more than its original authorization amount.

## Fields

- `amount` (`MonetaryAmount`): Difference between the authorized amount and the amount captured. Negative values indicate the authorized amount was adjusted down.
- `successful` (`Boolean`): Indicates if the adjustment was successful or not.
- `timestamp` (`Timestamp`): Date and time when this adjustment was performed.
- `processorResponse` (`TransactionAuthorizationAdjustmentProcessorResponse`): Processor response from this adjustment.

## Used by

- [Transaction](/braintree/graphql/reference/types/transaction) — Object; authorizationAdjustments

## GraphQL definition

```graphql
type AuthorizationAdjustment {
  amount: MonetaryAmount
  successful: Boolean
  timestamp: Timestamp
  processorResponse: TransactionAuthorizationAdjustmentProcessorResponse
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

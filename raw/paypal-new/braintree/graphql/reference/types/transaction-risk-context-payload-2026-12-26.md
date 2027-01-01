<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-risk-context-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionRiskContextPayload

Object · GraphQL API

Top-level fields returned from a transaction risk context.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `clientMetadataId` (`ID`) — deprecated since 2024-10-08: The identifier of the transaction risk context, to be used as the Client Metadata ID.
- `paypalRiskCorrelationId` (`ID`): The identifier of the transaction risk context, to be used as the Client Metadata ID.

## Used by

- [createTransactionRiskContext](/braintree/graphql/reference/mutations/create-transaction-risk-context) — Mutation

## GraphQL definition

```graphql
type TransactionRiskContextPayload {
  clientMutationId: String
  clientMetadataId: ID @deprecated(reason: "Use `paypalRiskCorrelationId` for clientMetadataId instead.")
  paypalRiskCorrelationId: ID
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

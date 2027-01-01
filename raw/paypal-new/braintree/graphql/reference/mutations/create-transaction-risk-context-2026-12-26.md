<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/create-transaction-risk-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# createTransactionRiskContext

Mutation · GraphQL API

Create a transaction context for risk assessment purposes.

## Authentication

- SERVER

## Input

- `input` (`CreateTransactionRiskContextInput!`) — required

## Returns [TransactionRiskContextPayload](/braintree/graphql/reference/types/transaction-risk-context-payload)

Top-level fields returned from a transaction risk context.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `clientMetadataId` (`ID`) — deprecated since 2024-10-08: The identifier of the transaction risk context, to be used as the Client Metadata ID.
- `paypalRiskCorrelationId` (`ID`): The identifier of the transaction risk context, to be used as the Client Metadata ID.

## Examples

### Create transaction risk context

Top-level input fields for creating a transaction risk context.

```graphql
mutation createTransactionRiskContext($input: CreateTransactionRiskContextInput!) {
  createTransactionRiskContext(input: $input) {
    clientMutationId
    paypalRiskCorrelationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

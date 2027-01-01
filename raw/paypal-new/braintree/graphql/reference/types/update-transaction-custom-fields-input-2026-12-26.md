<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-transaction-custom-fields-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateTransactionCustomFieldsInput

Input · GraphQL API

Input for creating or updating custom fields on a transaction.

Deprecated: `UpdateTransactionCustomFields` mutation is no longer supported, please use `UpdateCustomFields` mutation instead.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `transactionId` (`ID!`) — required: The ID of the transaction to update.
- `customFields` (`[CustomFieldInput!]!`) — required: The list of custom fields to update. You must [set up each custom field in the Control Panel](https://articles.braintreepayments.com/control-panel/custom-fields#creating-a-custom-field) prior to passing it with a request.

## Used by

- [updateTransactionCustomFields](/braintree/graphql/reference/mutations/update-transaction-custom-fields) — Mutation; input

## GraphQL definition

```graphql
input UpdateTransactionCustomFieldsInput {
  clientMutationId: String
  transactionId: ID!
  customFields: [CustomFieldInput!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

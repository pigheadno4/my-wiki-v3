<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-custom-fields-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateCustomFieldsPayload

Object · GraphQL API

Top-level output field from updating custom fields for a specific transaction or a refund.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `customFields` (`[CustomField!]`): A list of all custom fields on the updated transaction or refund. Custom fields are [defined in the Control Panel](https://articles.braintreepayments.com/control-panel/custom-fields#store-and-pass-back-fields).

## Used by

- [updateCustomFields](/braintree/graphql/reference/mutations/update-custom-fields) — Mutation

## GraphQL definition

```graphql
type UpdateCustomFieldsPayload {
  clientMutationId: String
  customFields: [CustomField!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

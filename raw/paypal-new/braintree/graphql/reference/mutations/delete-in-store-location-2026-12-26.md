<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/delete-in-store-location.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# deleteInStoreLocation

Mutation · GraphQL API

Delete an In-Store Location.

## Authentication

- SERVER

## Input

- `input` (`DeleteInStoreLocationInput!`) — required

## Returns [DeleteInStoreLocationPayload](/braintree/graphql/reference/types/delete-in-store-location-payload)

Top-level fields returned when deleting an in-store location.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Delete in store location

Top-level input fields for deleting an in-store location.

```graphql
mutation deleteInStoreLocation($input: DeleteInStoreLocationInput!) {
  deleteInStoreLocation(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/update-in-store-location.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# updateInStoreLocation

Mutation · GraphQL API

Updates an In-Store Location.

## Authentication

- SERVER

## Input

- `input` (`UpdateInStoreLocationInput!`) — required

## Returns [UpdateInStoreLocationPayload](/braintree/graphql/reference/types/update-in-store-location-payload)

Top-level fields returned when updating an in-store location.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `location` (`InStoreLocation`): The in-store location.

## Examples

### Update in store location

Input fields for updating an in-store location.

```graphql
mutation updateInStoreLocation($input: UpdateInStoreLocationInput!) {
  updateInStoreLocation(input: $input) {
    clientMutationId
    location {
      __typename
      id
      name
      internalName
      address {
        streetAddress
        extendedAddress
        locality
        region
        postalCode
        countryCode
      }
      geoCoordinates {
        latitude
        longitude
      }
      payerId
      qrCodePaymentsEnabled
    }
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

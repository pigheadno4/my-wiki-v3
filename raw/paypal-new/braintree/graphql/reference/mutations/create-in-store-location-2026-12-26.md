<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/create-in-store-location.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# createInStoreLocation

Mutation · GraphQL API

Creates a new In-Store Location to associate Readers.

## Authentication

- SERVER

## Input

- `input` (`CreateInStoreLocationInput!`) — required

## Returns [CreateInStoreLocationPayload](/braintree/graphql/reference/types/create-in-store-location-payload)

Top-level fields returned when creating an in-store location.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `location` (`InStoreLocation`): The in-store location.

## Examples

### Create in store location

Input fields for creating an in store location.

```graphql
mutation createInStoreLocation($input: CreateInStoreLocationInput!) {
  createInStoreLocation(input: $input) {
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

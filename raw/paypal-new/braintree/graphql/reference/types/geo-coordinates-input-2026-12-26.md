<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/geo-coordinates-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GeoCoordinatesInput

Input · GraphQL API

Coordinates describing a geographic position.

## Fields

- `latitude` (`Float!`) — required: The angular distance of a place north or south of the earth's equator. A positive value is north of the equator, a negative value is south of the equator.
- `longitude` (`Float!`) — required: The angular distance of a place east or west of the meridian at Greenwich, England. A positive value is east of the prime meridian, a negative value is west of the prime meridian.

## Used by

- [InStoreLocationInput](/braintree/graphql/reference/types/in-store-location-input) — Input; geoCoordinates
- [InStoreLocationUpdateInput](/braintree/graphql/reference/types/in-store-location-update-input) — Input; geoCoordinates

## GraphQL definition

```graphql
input GeoCoordinatesInput {
  latitude: Float!
  longitude: Float!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

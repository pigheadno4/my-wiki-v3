<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/geo-coordinates.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GeoCoordinates

Object · GraphQL API

Coordinates describing a geographic position.

## Fields

- `latitude` (`Float`): The angular distance of a place north or south of the earth's equator. A positive value is north of the equator, a negative value is south of the equator.
- `longitude` (`Float`): The angular distance of a place east or west of the meridian at Greenwich, England. A positive value is east of the prime meridian, a negative value is west of the prime meridian.

## Used by

- [InStoreLocation](/braintree/graphql/reference/types/in-store-location) — Object; geoCoordinates

## GraphQL definition

```graphql
type GeoCoordinates {
  latitude: Float
  longitude: Float
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

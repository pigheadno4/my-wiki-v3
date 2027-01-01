<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/ids-from-legacy-ids-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# IdsFromLegacyIdsInput

Input · GraphQL API

Input for the idsFromLegacyIds query.

## Fields

- `ids` (`[LegacyIdElementsInput!]!`) — required: The list of legacy ID and type pairs to resolve. Min: 1 Max: 50.

## Used by

- [idsFromLegacyIds](/braintree/graphql/reference/queries/ids-from-legacy-ids) — Query; input

## GraphQL definition

```graphql
input IdsFromLegacyIdsInput {
  ids: [LegacyIdElementsInput!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verification-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerificationSearchInput

Input · GraphQL API

Input fields for searching for verifications.

## Fields

- `id` (`SearchValueInput`): Find verifications with an ID or IDs.
- `status` (`SearchVerificationStatusInput`): Find verifications with a given status.
- `createdAt` (`SearchTimestampInput`): Find verifications with a given created at time.

## Used by

- [verifications](/braintree/graphql/reference/queries/verifications) — Query; input
- [Search](/braintree/graphql/reference/types/search) — Object; verifications(input)

## GraphQL definition

```graphql
input VerificationSearchInput {
  id: SearchValueInput
  status: SearchVerificationStatusInput
  createdAt: SearchTimestampInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

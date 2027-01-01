<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/business-account-creation-request-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# BusinessAccountCreationRequestSearchInput

Input · GraphQL API

Input fields for searching for BusinessAccountCreationRequests.

## Fields

- `id` (`SearchValueInput`): Find BusinessAccountCreationRequests with an ID or IDs.
- `externalId` (`SearchValueInput`): Find BusinessAccountCreationRequests by their external ID or IDs.
- `status` (`AccountCreationStatusSearchInput`): Find BusinessAccountCreationRequests by their creation status.

## Used by

- [businessAccountCreationRequests](/braintree/graphql/reference/queries/business-account-creation-requests) — Query; input
- [Search](/braintree/graphql/reference/types/search) — Object; businessAccountCreationRequests(input)

## GraphQL definition

```graphql
input BusinessAccountCreationRequestSearchInput {
  id: SearchValueInput
  externalId: SearchValueInput
  status: AccountCreationStatusSearchInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

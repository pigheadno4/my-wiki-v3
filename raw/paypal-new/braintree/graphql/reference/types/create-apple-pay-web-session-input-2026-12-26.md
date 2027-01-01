<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-apple-pay-web-session-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateApplePayWebSessionInput

Input · GraphQL API

Input fields for creating an Apple Pay web session.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `domainName` (`String!`) — required: The domain name requesting the Apple Pay session.
- `displayName` (`String!`) — required: The display name to show in the Apple Pay sheet.
- `validationUrl` (`String!`) — required: The validation URL from Apple Pay.

## Used by

- [createApplePayWebSession](/braintree/graphql/reference/mutations/create-apple-pay-web-session) — Mutation; input

## GraphQL definition

```graphql
input CreateApplePayWebSessionInput {
  clientMutationId: String
  domainName: String!
  displayName: String!
  validationUrl: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

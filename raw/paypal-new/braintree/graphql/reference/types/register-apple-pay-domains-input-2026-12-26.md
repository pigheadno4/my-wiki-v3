<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/register-apple-pay-domains-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RegisterApplePayDomainsInput

Input · GraphQL API

Top-level Input fields for registering apple pay domains.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `domains` (`[String!]!`) — required: List of domains to register.

## Used by

- [registerApplePayDomains](/braintree/graphql/reference/mutations/register-apple-pay-domains) — Mutation; input

## GraphQL definition

```graphql
input RegisterApplePayDomainsInput {
  clientMutationId: String
  domains: [String!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/facilitator-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# FacilitatorDetails

Object · GraphQL API

Fields capturing information about a third party that provided payment information for this transaction via the Grant API, Shared Vault, or Google Pay.

## Fields

- `oauthApplication` (`OAuthApplication`): The OAuth application that owns the payment information used to create the transaction.

## Used by

- [Transaction](/braintree/graphql/reference/types/transaction) — Object; facilitatorDetails

## GraphQL definition

```graphql
type FacilitatorDetails {
  oauthApplication: OAuthApplication
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

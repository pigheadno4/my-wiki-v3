<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-billing-agreement-jwt-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateBillingAgreementJwtPayload

Object · GraphQL API

The payload containing a newly created Billing Agreement JWT for the View/Edit Funding Instrument workflow.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `jwt` (`String!`) — non-null: The signed Billing Agreement JWT containing the billing agreement ID.

## Used by

- [createBillingAgreementJwt](/braintree/graphql/reference/mutations/create-billing-agreement-jwt) — Mutation

## GraphQL definition

```graphql
type CreateBillingAgreementJwtPayload {
  clientMutationId: String
  jwt: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

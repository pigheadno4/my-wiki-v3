<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-billing-agreement-jwt-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateBillingAgreementJwtInput

Input · GraphQL API

Input fields for creating a Billing Agreement JWT for the View/Edit Funding Instrument workflow.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodJwt` (`String!`) — required: The Payment Method JWT from the client token, used to identify the vaulted billing agreement.

## Used by

- [createBillingAgreementJwt](/braintree/graphql/reference/mutations/create-billing-agreement-jwt) — Mutation; input

## GraphQL definition

```graphql
input CreateBillingAgreementJwtInput {
  clientMutationId: String
  paymentMethodJwt: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/generate-edit-funding-instrument-url-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GenerateEditFundingInstrumentUrlPayload

Object · GraphQL API

Details for editing a funding instrument.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `billingAgreementToken` (`ID!`) — non-null: The Billing Agreement token.
- `approvalUrl` (`URL!`) — non-null: The URL to which a customer should be redirected to edit the funding instrument details.

## Used by

- [generateEditFundingInstrumentUrl](/braintree/graphql/reference/mutations/generate-edit-funding-instrument-url) — Mutation

## GraphQL definition

```graphql
type GenerateEditFundingInstrumentUrlPayload {
  clientMutationId: String
  billingAgreementToken: ID!
  approvalUrl: URL!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

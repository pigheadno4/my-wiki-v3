<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/generate-edit-funding-instrument-url.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# generateEditFundingInstrumentUrl

Mutation · GraphQL API

Generates an edit funding instrument URL.

## Authentication

- CLIENT
- SERVER

## Input

- `input` (`GenerateEditFundingInstrumentUrlInput!`) — required

## Returns [GenerateEditFundingInstrumentUrlPayload](/braintree/graphql/reference/types/generate-edit-funding-instrument-url-payload)

Details for editing a funding instrument.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `billingAgreementToken` (`ID!`) — non-null: The Billing Agreement token.
- `approvalUrl` (`URL!`) — non-null: The URL to which a customer should be redirected to edit the funding instrument details.

## Examples

### Generate edit funding instrument url

Input for generating a URL for editing a funding instrument details.

```graphql
mutation generateEditFundingInstrumentUrl($input: GenerateEditFundingInstrumentUrlInput!) {
  generateEditFundingInstrumentUrl(input: $input) {
    clientMutationId
    billingAgreementToken
    approvalUrl
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

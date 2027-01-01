<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/delete-dispute-evidence.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# deleteDisputeEvidence

Mutation · GraphQL API

Deletes evidence from a dispute.

## Authentication

- SERVER

## Input

- `input` (`DeleteDisputeEvidenceInput!`) — required

## Returns [DeleteDisputeEvidencePayload](/braintree/graphql/reference/types/delete-dispute-evidence-payload)

Top-level field returned when deleting evidence from a dispute.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Delete dispute evidence

Input fields for deleting dispute evidence.

```graphql
mutation deleteDisputeEvidence($input: DeleteDisputeEvidenceInput!) {
  deleteDisputeEvidence(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/external-processor-response-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ExternalProcessorResponseInput

Input · GraphQL API

Input fields for external processor response.

## Fields

- `avsResponseCode` (`AvsCvvResponseCode`): AVS verification response code.
- `cvvResponseCode` (`AvsCvvResponseCode`): CVV verification response code.

## Used by

- [SubmitTransactionFeedbackInput](/braintree/graphql/reference/types/submit-transaction-feedback-input) — Input; externalProcessorResponse

## GraphQL definition

```graphql
input ExternalProcessorResponseInput {
  avsResponseCode: AvsCvvResponseCode
  cvvResponseCode: AvsCvvResponseCode
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

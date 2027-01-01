<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-authorization-adjustment-processor-response.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionAuthorizationAdjustmentProcessorResponse

Object · GraphQL API

Record of processor response data received in response to authorization adjustment requests.

## Fields

- `legacyCode` (`String`): The [processor response code](https://developers.braintreepayments.com/reference/general/processor-responses/authorization-responses) indicating the result of attempting the adjustment.
- `message` (`String`): The text explanation of the processor response code.
- `declineType` (`ProcessorDeclineType`): Whether or not the decline is the result of a temporary issue. Only present if adjustment is declined.

## Used by

- [AuthorizationAdjustment](/braintree/graphql/reference/types/authorization-adjustment) — Object; processorResponse

## GraphQL definition

```graphql
type TransactionAuthorizationAdjustmentProcessorResponse {
  legacyCode: String
  message: String
  declineType: ProcessorDeclineType
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

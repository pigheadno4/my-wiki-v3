<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-processor-response.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeProcessorResponse

Object · GraphQL API

Information about the dispute provided by the processor.

## Fields

- `processorComments` (`String`): Additional comments forwarded by the processor.
- `reason` (`DisputeReason`): The reason the dispute was created.
- `reasonCode` (`String`): The reason code provided by the processor.
- `reasonDescription` (`String`): The reason code description based on the `reasonCode`.
- `receivedDate` (`Date`): Date the dispute was received by the merchant.
- `referenceNumber` (`String`): The string value representing the reference number provided by the processor (if any).

## Used by

- [Dispute](/braintree/graphql/reference/types/dispute) — Object; processorResponse

## GraphQL definition

```graphql
type DisputeProcessorResponse {
  processorComments: String
  reason: DisputeReason
  reasonCode: String
  reasonDescription: String
  receivedDate: Date
  referenceNumber: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

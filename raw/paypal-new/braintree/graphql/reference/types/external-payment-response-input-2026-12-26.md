<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/external-payment-response-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ExternalPaymentResponseInput

Input · GraphQL API

Input fields for external Payment status.

## Fields

- `status` (`ExternalPaymentStatus!`) — required: Status of the payment.
- `reason` (`String`): Reason for the status of this payment.

## Used by

- [SubmitTransactionFeedbackInput](/braintree/graphql/reference/types/submit-transaction-feedback-input) — Input; externalPaymentResponse

## GraphQL definition

```graphql
input ExternalPaymentResponseInput {
  status: ExternalPaymentStatus!
  reason: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

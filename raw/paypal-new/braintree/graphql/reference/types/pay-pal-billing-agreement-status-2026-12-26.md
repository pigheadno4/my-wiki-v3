<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-billing-agreement-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalBillingAgreementStatus

Enum · GraphQL API

The status of the billing agreement.

## Values

- `APPROVAL_REQUIRED`: The token has been created and requires approval.
- `APPROVED`: The token has been approved by the consumer.
- `CONSUMED`: The token has been consumed, e.g. the Billing Agreement was vaulted.

## Used by

- [PayPalBillingAgreementDetailsPayload](/braintree/graphql/reference/types/pay-pal-billing-agreement-details-payload) — Object; status

## GraphQL definition

```graphql
enum PayPalBillingAgreementStatus {
  APPROVAL_REQUIRED
  APPROVED
  CONSUMED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-network-response.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentNetworkResponse

Object · GraphQL API

The network response.  When present, this field can provide additional detail about why an authorization or verification was declined, but the processorResponse should be considered the source of truth.

## Fields

- `code` (`String`): The network response code for [authorizations](https://developers.braintreepayments.com/reference/response/transaction/#network-response-codes) or [verifications](https://developers.braintreepayments.com/reference/response/credit-card-verification#network-response-codes).
- `message` (`String`): The network response text.

## Used by

- [AuthorizedEvent](/braintree/graphql/reference/types/authorized-event) — Object; networkResponse
- [FailedEvent](/braintree/graphql/reference/types/failed-event) — Object; networkResponse
- [GatewayRejectedEvent](/braintree/graphql/reference/types/gateway-rejected-event) — Object; networkResponse
- [ProcessorDeclinedEvent](/braintree/graphql/reference/types/processor-declined-event) — Object; networkResponse
- [Verification](/braintree/graphql/reference/types/verification) — Object; networkResponse

## GraphQL definition

```graphql
type PaymentNetworkResponse {
  code: String
  message: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

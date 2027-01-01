<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/avs-cvv-response-code.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AvsCvvResponseCode

Enum · GraphQL API

Response codes from the processing bank's Address Verification System (AVS) and CVV verification.

## Values

- `BYPASS`: AVS or CVV checks were skipped via the API.
- `DOES_NOT_MATCH`
- `ISSUER_DOES_NOT_PARTICIPATE`
- `MATCHES`
- `NOT_APPLICABLE`
- `NOT_PROVIDED`
- `NOT_VERIFIED`
- `SYSTEM_ERROR`

## Used by

- [ExternalProcessorResponseInput](/braintree/graphql/reference/types/external-processor-response-input) — Input; avsResponseCode, cvvResponseCode
- [TransactionAuthorizationProcessorResponse](/braintree/graphql/reference/types/transaction-authorization-processor-response) — Object; avsPostalCodeResponse, avsStreetAddressResponse, cvvResponse
- [TransactionSettlementProcessorResponse](/braintree/graphql/reference/types/transaction-settlement-processor-response) — Object; avsPostalCodeResponse, avsStreetAddressResponse, cvvResponse
- [VerificationProcessorResponse](/braintree/graphql/reference/types/verification-processor-response) — Object; avsPostalCodeResponse, avsStreetAddressResponse, cvvResponse

## GraphQL definition

```graphql
enum AvsCvvResponseCode {
  BYPASS
  DOES_NOT_MATCH
  ISSUER_DOES_NOT_PARTICIPATE
  MATCHES
  NOT_APPLICABLE
  NOT_PROVIDED
  NOT_VERIFIED
  SYSTEM_ERROR
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

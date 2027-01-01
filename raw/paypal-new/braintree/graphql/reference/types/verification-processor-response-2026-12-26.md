<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/verification-processor-response.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VerificationProcessorResponse

Object · GraphQL API

Detailed response information from the processor.

## Fields

- `legacyCode` (`String`): The [processor response code](https://developers.braintreepayments.com/reference/general/processor-responses/authorization-responses) indicating the result of attempting the verification.
- `message` (`String`): The text explanation of the processor response code.
- `cvvResponse` (`AvsCvvResponseCode`): The processing bank's response to the provided CVV.
- `avsPostalCodeResponse` (`AvsCvvResponseCode`): The processing bank's response to the provided billing postal or zip code.
- `avsStreetAddressResponse` (`AvsCvvResponseCode`): The processing bank's response to the provided billing street address.
- `additionalInformation` (`String`): If present, any additional information received from the processor. May provide further insight into the `legacyCode`.
- `mastercardTransactionLinkId` (`String`): The Mastercard transaction link identifier is used for linking related subsequent transactions. This field is applicable only to transactions processed through Mastercard.

## Used by

- [Verification](/braintree/graphql/reference/types/verification) — Object; processorResponse

## GraphQL definition

```graphql
type VerificationProcessorResponse {
  legacyCode: String
  message: String
  cvvResponse: AvsCvvResponseCode
  avsPostalCodeResponse: AvsCvvResponseCode
  avsStreetAddressResponse: AvsCvvResponseCode
  additionalInformation: String
  mastercardTransactionLinkId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

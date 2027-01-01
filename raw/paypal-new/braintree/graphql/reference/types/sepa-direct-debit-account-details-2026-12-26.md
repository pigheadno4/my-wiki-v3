<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/sepa-direct-debit-account-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SEPADirectDebitAccountDetails

Object · GraphQL API

Details about a SEPA Direct Debit account.

## Fields

- `merchantOrPartnerCustomerId` (`String`): Merchant or Partner Customer ID.
- `last4` (`String`): Last 4 characters of IBAN number.
- `bankReferenceToken` (`String`): Bank reference token.
- `mandateType` (`MandateType`): Mandate type.

## Used by

- [PaymentMethodDetails](/braintree/graphql/reference/types/payment-method-details) — Union; Union member

## GraphQL definition

```graphql
type SEPADirectDebitAccountDetails {
  merchantOrPartnerCustomerId: String
  last4: String
  bankReferenceToken: String
  mandateType: MandateType
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

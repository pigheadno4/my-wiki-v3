<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/sub-merchant-details-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SubMerchantDetailsInput

Input · GraphQL API

Details of the sub-merchants of PayFac and Marketplaces merchants.

## Fields

- `id` (`ID!`) — required: Id of the sub-merchant. Unique ID given by the Payment Facilitator (PayFac).
- `legalName` (`String!`) — required: Legal Business name of the sub-merchant.
- `taxId` (`String!`) — required: Tax identification number of the sub-merchant, Tax ID (CNPJ (14 characters) for companies and CPF (11 characters) for individual).
- `address` (`AddressInput!`) — required: Address of the sub-merchant.

## Used by

- [PaymentFacilitatorInput](/braintree/graphql/reference/types/payment-facilitator-input) — Input; subMerchantDetails

## GraphQL definition

```graphql
input SubMerchantDetailsInput {
  id: ID!
  legalName: String!
  taxId: String!
  address: AddressInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

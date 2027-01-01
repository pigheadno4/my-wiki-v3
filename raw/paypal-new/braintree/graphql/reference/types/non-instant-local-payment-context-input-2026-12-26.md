<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/non-instant-local-payment-context-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# NonInstantLocalPaymentContextInput

Input · GraphQL API

Input fields for non-instant local payment context.

## Fields

- `orderId` (`String`): The order id of the eventual Braintree transaction and the invoice number of the local payment context. Maximum 127 characters.
- `amount` (`MonetaryAmountInput!`) — required: The amount of the local payment.
- `type` (`NonInstantLocalPaymentMethodType!`) — required: The type of the non-instant local payment.
- `countryCode` (`CountryCode`): The country code of the local payment. For local payments supported in multiple countries, this value may determine which banks are presented to the customer.
- `locale` (`Language`): The language tag for the language in which to localize the error-related strings.
- `returnUrl` (`String!`) — required: The URL where the customer is redirected after the customer approves the payment.
- `cancelUrl` (`String!`) — required: The URL where the customer is redirected after the customer cancels the payment.
- `merchantAccountId` (`ID`): ID of the PayPal merchant account that will be used when charging this payment method.
- `payerInfo` (`LocalPaymentPayerInfoInput!`) — required: The payer's information.
- `expiryDate` (`Date`): Overrides the default date at which the local payment context will expire. MULTIBANCO is not overridable.

## Used by

- [CreateNonInstantLocalPaymentContextInput](/braintree/graphql/reference/types/create-non-instant-local-payment-context-input) — Input; paymentContext

## GraphQL definition

```graphql
input NonInstantLocalPaymentContextInput {
  orderId: String
  amount: MonetaryAmountInput!
  type: NonInstantLocalPaymentMethodType!
  countryCode: CountryCode
  locale: Language
  returnUrl: String!
  cancelUrl: String!
  merchantAccountId: ID
  payerInfo: LocalPaymentPayerInfoInput!
  expiryDate: Date
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

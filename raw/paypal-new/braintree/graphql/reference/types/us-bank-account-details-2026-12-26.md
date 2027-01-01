<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountDetails

Object · GraphQL API

Details about a US bank account.

## Fields

- `accountholderName` (`String`): The name of the accountholder. This is either the business name for a business account, or the owner's full name for an individual account.
- `accountType` (`UsBankAccountType`): The bank account type.
- `ownershipType` (`UsBankAccountOwnershipType`): The ownership type of the account, i.e. business or personal.
- `bankName` (`String`): The name of the bank at which the account exists.
- `last4` (`String`): The last four digits of the bank account number.
- `routingNumber` (`String`): The routing number of the bank.
- `verified` (`Boolean`): Whether or not the bank account has been verified and can be transacted on.
- `achMandate` (`UsBankAccountAchMandate`): NACHA-mandated proof of acceptance of ACH terms.
- `achReturnCode` (`String`) — deprecated since 2025-11-25: The ACH return code, if applicable.
- `achRejectReason` (`String`) — deprecated since 2025-11-25: The ACH reject reason, if applicable.

## Used by

- [PaymentMethodDetails](/braintree/graphql/reference/types/payment-method-details) — Union; Union member
- [PaymentMethodSnapshot](/braintree/graphql/reference/types/payment-method-snapshot) — Union; Union member
- [UsBankAccountTransactionDetails](/braintree/graphql/reference/types/us-bank-account-transaction-details) — Object; usBankAccount

## GraphQL definition

```graphql
type UsBankAccountDetails {
  accountholderName: String
  accountType: UsBankAccountType
  ownershipType: UsBankAccountOwnershipType
  bankName: String
  last4: String
  routingNumber: String
  verified: Boolean
  achMandate: UsBankAccountAchMandate
  achReturnCode: String @deprecated(reason: "Moved to Transaction level for semantic correctness. Check for processorSettlementResponse field in Transaction instead.")
  achRejectReason: String @deprecated(reason: "Moved to Transaction level for semantic correctness. Check for processorSettlementResponse field in Transaction instead.")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

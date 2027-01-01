<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/queries/business-account-creation-requests.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# businessAccountCreationRequests

Query · GraphQL API

A paginated list of business account creation requests that match the BusinessAccountCreationRequestSearchInput.

## Authentication

- SERVER

## Input

- `input` (`BusinessAccountCreationRequestSearchInput!`) — required
- `first` (`Int`)
- `after` (`String`)

## Returns [BusinessAccountCreationRequestConnection](/braintree/graphql/reference/types/business-account-creation-request-connection)

A paginated list of BusinessAccountCreationRequests.

### Returned fields

- `edges` (`[BusinessAccountCreationRequestConnectionEdge]`): A list of BusinessAccountCreationRequests.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of BusinessAccountCreationRequests contained in `edges`.

## Examples

### Search business account creation requests

A paginated list of business account creation requests that match the BusinessAccountCreationRequestSearchInput.

```graphql
query searchBusinessAccountCreationRequests($input: BusinessAccountCreationRequestSearchInput!, $first: Int, $after: String)  {
  businessAccountCreationRequests(input: $input, first: $first, after: $after) {
    edges {
      cursor
      node {
        __typename
        id
        merchantAccount {
          id
          currencyCode
          dbaName
          externalId
          status
          isDefault
          paypalAccount {
            __typename
            billingAgreementId
            billingAddress {
              company
              addressLine1
              addressLine2
              fullName
              adminArea2
              adminArea1
              postalCode
              countryCode
              phone {
                countryPhoneCode
                phoneNumber
                extensionNumber
              }
            }
            shippingAddress {
              company
              addressLine1
              addressLine2
              fullName
              adminArea2
              adminArea1
              postalCode
              countryCode
              phone {
                countryPhoneCode
                phoneNumber
                extensionNumber
              }
            }
            email
            phone
            payerId
            firstName
            lastName
            cobrandedCardLabel
            origin {
              type
              details {
                __typename
                ... on ApplePayOriginDetails {
                  __typename
                  paymentInstrumentName
                  bin
                  merchantTokenIdentifier
                  dpanLastTwo
                  isDeviceToken
                  last4
                  paymentAccountReference
                }
                ... on GooglePayOriginDetails {
                  __typename
                  googleTransactionId
                  bin
                  last4
                  paymentAccountReference
                }
                ... on MasterpassOriginDetails {
                  __typename
                  bin
                }
                ... on MetaCheckoutOriginDetails {
                  __typename
                  containerId
                  bin
                }
                ... on NetworkTokenOriginDetails {
                  __typename
                  bin
                }
                ... on SamsungPayOriginDetails {
                  __typename
                  bin
                }
                ... on VisaCheckoutOriginDetails {
                  __typename
                  callId
                  bin
                }
                ... on PayPalLocalPaymentOriginDetails {
                  __typename
                  captureId
                  customField
                  paymentId
                  transactionFee {
                    value
                    currencyCode
                  }
                  blikAliases {
                    key
                    label
                  }
                }
                ... on CardPresentOriginDetails {
                  __typename
                  authorizationMode
                  pinVerified
                  inputMode
                  terminalId
                  readerId
                  storeId
                }
                ... on EmvCardOriginDetails {
                  __typename
                  authorizationMode
                  pinVerified
                  inputMode
                  terminalId
                  applicationPreferredName
                  applicationIdentifier
                  terminalVerificationResult
                  cardSequenceNumber
                  applicationInterchangeProfile
                  terminalTransactionDate
                  terminalTransactionType
                  cashbackAmount
                  applicationUsageControl
                  terminalCountryCode
                  applicationCryptogram
                  cryptogramInformationData
                  cardholderVerificationMethodResults
                  applicationTransactionCounter
                  unpredictableNumber
                  issuerActionCodeDefault
                  issuerActionCodeDenial
                  issuerActionCodeOnline
                  readerId
                  storeId
                }
              }
            }
            limitedUseOrderId
            selectedFinancingOption {
              term
              monthlyPayment {
                value
                currencyCode
              }
              discountPercentage
              discountAmount {
                value
                currencyCode
              }
            }
            fundingSourceDescription
            vaultedBillingAgreementId
          }
          hyperwalletAccount {
            userId
          }
          venmoAccount {
            __typename
            username
            venmoUserId
          }
          threeDSecure {
            v1 {
              supportedCardBrands
            }
            v2 {
              supportedCardBrands
            }
          }
          capabilities {
            supportsPublicDescriptors
          }
          accountType
        }
        creationStatus
        completedAt
        submittedAt
      }
    }
    pageInfo {
      hasNextPage
      hasPreviousPage
      startCursor
      endCursor
    }
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

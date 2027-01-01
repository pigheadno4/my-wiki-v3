<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/refund-in-store-credit-card.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# refundInStoreCreditCard

Mutation · GraphQL API

Create a detached refund (unassociated with any previous Braintree payment) to an in-store credit card and return a payload that includes details of the refund.

## Authentication

- SERVER

## Input

- `input` (`RefundInStoreCreditCardInput!`) — required

## Returns [RefundCreditCardPayload](/braintree/graphql/reference/types/refund-credit-card-payload)

Top-level output field from creating a detached refund for a credit card.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `refund` (`Refund`): The information about the created refund.

## Examples

### Refund in store credit card

Top-level input fields for creating a detached refund on an in-store credit card.

```graphql
mutation refundInStoreCreditCard($input: RefundInStoreCreditCardInput!) {
  refundInStoreCreditCard(input: $input) {
    clientMutationId
    refund {
      __typename
      id
      legacyId
      createdAt
      amount {
        value
        currencyIsoCode
        currencyCode
      }
      orderId
      status
      processorResponse {
        legacyCode
        message
        cvvResponse
        avsPostalCodeResponse
        avsStreetAddressResponse
        authorizationId
        additionalInformation
        retrievalReferenceNumber
        emvData
        mastercardTransactionLinkId
      }
      processorAuthorizationResponse {
        legacyCode
        message
        cvvResponse
        avsPostalCodeResponse
        avsStreetAddressResponse
        authorizationId
        additionalInformation
        retrievalReferenceNumber
        emvData
        mastercardTransactionLinkId
      }
      statusHistory {
        __typename
        ... on AuthorizationExpiredEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          terminal
        }
        ... on AuthorizedEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            authorizationId
            additionalInformation
            retrievalReferenceNumber
            emvData
            mastercardTransactionLinkId
          }
          networkResponse {
            code
            message
          }
          riskDecision
          terminal
          authorizationExpiresAt
          userName
        }
        ... on FailedEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            authorizationId
            additionalInformation
            retrievalReferenceNumber
            emvData
            mastercardTransactionLinkId
          }
          networkResponse {
            code
            message
          }
          merchantAdviceCodeResponse {
            code
            message
          }
          riskDecision
          terminal
          userName
        }
        ... on GatewayRejectedEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          gatewayRejectionReason
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            authorizationId
            additionalInformation
            retrievalReferenceNumber
            emvData
            mastercardTransactionLinkId
          }
          networkResponse {
            code
            message
          }
          merchantAdviceCodeResponse {
            code
            message
          }
          riskDecision
          terminal
          duplicateOf {
            __typename
            id
            legacyId
          }
          userName
        }
        ... on ProcessorDeclinedEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          declineType
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            authorizationId
            additionalInformation
            retrievalReferenceNumber
            emvData
            mastercardTransactionLinkId
          }
          networkResponse {
            code
            message
          }
          merchantAdviceCodeResponse {
            code
            message
          }
          riskDecision
          terminal
          userName
        }
        ... on SettledEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            achReturnCode
            achRejectReason
          }
          terminal
          settlementBatchId
        }
        ... on SettlementDeclinedEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            achReturnCode
            achRejectReason
          }
          terminal
        }
        ... on SettlementPendingEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            achReturnCode
            achRejectReason
          }
          terminal
          userName
        }
        ... on SettlingEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          terminal
        }
        ... on SubmittedForSettlementEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          terminal
          userName
        }
        ... on VoidedEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          terminal
          userName
        }
        ... on SettlementConfirmedEvent {
          __typename
          status
          timestamp
          amount {
            value
            currencyIsoCode
            currencyCode
          }
          source
          processorResponse {
            legacyCode
            message
            cvvResponse
            avsPostalCodeResponse
            avsStreetAddressResponse
            achReturnCode
            achRejectReason
          }
          terminal
        }
      }
      details {
        __typename
        ... on PayPalRefundDetails {
          __typename
          payPalRefundId: refundId
          refundedFee {
            value
            currencyIsoCode
            currencyCode
          }
          description
          reason
        }
        ... on PayPalLocalPaymentRefundDetails {
          __typename
          payPalLocalPaymentRefundId: refundId
          refundedFee {
            value
            currencyIsoCode
            currencyCode
          }
        }
        ... on SEPADirectDebitRefundDetails {
          __typename
          sEPADirectDebitRefundId: refundId
          refundedFee {
            value
            currencyIsoCode
            currencyCode
          }
          paymentId
        }
      }
      merchantAccountId
      source
      refundedTransaction {
        __typename
        id
        legacyId
      }
      paymentMethodSnapshot {
        __typename
        ... on CustomActionsPaymentMethodDetails {
          __typename
          actionName
          fields {
            name
            displayValue
          }
        }
        ... on CreditCardDetails {
          __typename
          brandCode
          last4
          bin
          binData {
            prepaid
            healthcare
            debit
            durbinRegulated
            commercial
            payroll
            issuingBank
            countryOfIssuance
            productId
            prepaidReloadable
            business
            consumer
            corporate
            purchase
          }
          expirationMonth
          expirationYear
          cardholderName
          uniqueNumberIdentifier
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
                paymentId
                transactionFee {
                  value
                  currencyIsoCode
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
          billingAddress {
            company
            streetAddress
            addressLine1
            extendedAddress
            addressLine2
            firstName
            lastName
            fullName
            locality
            adminArea2
            region
            adminArea1
            postalCode
            countryCode
            phoneNumber
            phone {
              countryPhoneCode
              phoneNumber
              extensionNumber
            }
          }
          threeDSecure {
            authentication {
              cavv
              directoryServerTransactionId
              eciFlag
              liabilityShifted
              liabilityShiftPossible
              cardEnrolled
              authenticationStatus
              version
              xId
              threeDSecureServerTransactionId
              acsTransactionId
              paresStatus
              transactionStatus
              transactionStatusReason
            }
            cavv
            directoryServerTransactionId
            eciFlag
            liabilityShifted
            liabilityShiftPossible
            cardEnrolled
            authenticationStatus
            version
            xId
            threeDSecureServerTransactionId
            acsTransactionId
            paresStatus
            transactionStatus
            transactionStatusReason
          }
          imageUrl
          brand
          cardOnFileNetworkTokenized
          paymentAccountReference
        }
        ... on PayPalTransactionDetails {
          __typename
          authorizationId
          captureId
          payer {
            __typename
            billingAgreementId
            billingAddress {
              company
              streetAddress
              addressLine1
              extendedAddress
              addressLine2
              firstName
              lastName
              fullName
              locality
              adminArea2
              region
              adminArea1
              postalCode
              countryCode
              phoneNumber
              phone {
                countryPhoneCode
                phoneNumber
                extensionNumber
              }
            }
            shippingAddress {
              company
              streetAddress
              addressLine1
              extendedAddress
              addressLine2
              firstName
              lastName
              fullName
              locality
              adminArea2
              region
              adminArea1
              postalCode
              countryCode
              phoneNumber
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
                  paymentId
                  transactionFee {
                    value
                    currencyIsoCode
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
                currencyIsoCode
                currencyCode
              }
              discountPercentage
              discountAmount {
                value
                currencyIsoCode
                currencyCode
              }
            }
            fundingSourceDescription
            vaultedBillingAgreementId
          }
          payee {
            __typename
            billingAgreementId
            billingAddress {
              company
              streetAddress
              addressLine1
              extendedAddress
              addressLine2
              firstName
              lastName
              fullName
              locality
              adminArea2
              region
              adminArea1
              postalCode
              countryCode
              phoneNumber
              phone {
                countryPhoneCode
                phoneNumber
                extensionNumber
              }
            }
            shippingAddress {
              company
              streetAddress
              addressLine1
              extendedAddress
              addressLine2
              firstName
              lastName
              fullName
              locality
              adminArea2
              region
              adminArea1
              postalCode
              countryCode
              phoneNumber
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
                  paymentId
                  transactionFee {
                    value
                    currencyIsoCode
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
                currencyIsoCode
                currencyCode
              }
              discountPercentage
              discountAmount {
                value
                currencyIsoCode
                currencyCode
              }
            }
            fundingSourceDescription
            vaultedBillingAgreementId
          }
          payerStatus
          paymentId
          refundId
          sellerProtectionStatus
          taxId
          taxIdType
          transactionFee {
            value
            currencyIsoCode
            currencyCode
          }
          transactionFeeAmount
          transactionFeeCurrencyIsoCode
          description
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
                paymentId
                transactionFee {
                  value
                  currencyIsoCode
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
          selectedFinancingOption {
            term
            monthlyPayment {
              value
              currencyIsoCode
              currencyCode
            }
            discountPercentage
            discountAmount {
              value
              currencyIsoCode
              currencyCode
            }
          }
          appUsedForScanning
          recipientEmail
          recipientPhone {
            countryPhoneCode
            phoneNumber
            extensionNumber
          }
        }
        ... on VenmoAccountDetails {
          __typename
          username
          venmoUserId
        }
        ... on UsBankAccountDetails {
          __typename
          accountholderName
          usBankAccountType: accountType
          ownershipType
          bankName
          last4
          routingNumber
          verified
          achMandate {
            acceptanceText
            acceptedAt
          }
          achReturnCode
          achRejectReason
        }
        ... on LocalPaymentDetails {
          __typename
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
                paymentId
                transactionFee {
                  value
                  currencyIsoCode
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
          type
          displayName
          implicitlyVaultedPaymentMethodId
        }
        ... on CreditCardTransactionDetails {
          __typename
          creditCard {
            __typename
            brandCode
            last4
            bin
            binData {
              prepaid
              healthcare
              debit
              durbinRegulated
              commercial
              payroll
              issuingBank
              countryOfIssuance
              productId
              prepaidReloadable
              business
              consumer
              corporate
              purchase
            }
            expirationMonth
            expirationYear
            cardholderName
            uniqueNumberIdentifier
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
                  paymentId
                  transactionFee {
                    value
                    currencyIsoCode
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
            billingAddress {
              company
              streetAddress
              addressLine1
              extendedAddress
              addressLine2
              firstName
              lastName
              fullName
              locality
              adminArea2
              region
              adminArea1
              postalCode
              countryCode
              phoneNumber
              phone {
                countryPhoneCode
                phoneNumber
                extensionNumber
              }
            }
            threeDSecure {
              authentication {
                cavv
                directoryServerTransactionId
                eciFlag
                liabilityShifted
                liabilityShiftPossible
                cardEnrolled
                authenticationStatus
                version
                xId
                threeDSecureServerTransactionId
                acsTransactionId
                paresStatus
                transactionStatus
                transactionStatusReason
              }
              cavv
              directoryServerTransactionId
              eciFlag
              liabilityShifted
              liabilityShiftPossible
              cardEnrolled
              authenticationStatus
              version
              xId
              threeDSecureServerTransactionId
              acsTransactionId
              paresStatus
              transactionStatus
              transactionStatusReason
            }
            imageUrl
            brand
            cardOnFileNetworkTokenized
            paymentAccountReference
          }
          networkTransactionId
          creditCardTransactionAccountType: accountType
          acquirerReferenceNumber
          processedWithCardOnFileNetworkToken
          accountBalance {
            value
            currencyIsoCode
            currencyCode
          }
          accountUpdaterDetails {
            status
          }
        }
        ... on SEPADirectDebitTransactionDetails {
          __typename
          captureId
          transactionFee {
            value
            currencyIsoCode
            currencyCode
          }
          paymentId
        }
        ... on UsBankAccountTransactionDetails {
          __typename
          usBankAccount {
            __typename
            accountholderName
            accountType
            ownershipType
            bankName
            last4
            routingNumber
            verified
            achMandate {
              acceptanceText
              acceptedAt
            }
            achReturnCode
            achRejectReason
          }
          achType
          requestedAchType
        }
      }
      paymentMethod {
        __typename
        id
        legacyId
      }
      customer {
        __typename
        id
        legacyId
      }
      surchargeAmount
      lineItems {
        name
        kind
        quantity
        unitAmount
        totalAmount
        unitTaxAmount
        taxAmount
        discountAmount
        unitOfMeasure
        productCode
        commodityCode
        description
        url
        itemType
        imageUrl
        upc {
          upcCode
          upcType
        }
      }
      descriptor {
        name
        phone
        url
      }
      disbursementDetails {
        date
        amount {
          value
          currencyIsoCode
          currencyCode
        }
        exchangeRate
        fundsHeld
      }
      paymentInitiatedAt
      merchantId
    }
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)

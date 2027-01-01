<!-- Source URL: https://developer.paypal.com/api/nvp-soap/masspay-soap.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: MassPay API operation (SOAP)
badges:
  - type: neutral
    text: API
---

# MassPay API operation (SOAP) (/api/nvp-soap/masspay-soap)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We still provide support, but a newer version of these solutions exists. If you're starting a new integration, we recommend using our [JavaScript SDK](/sdk/js/) or [Payouts REST API](/payouts/).

Makes a payment to one or more PayPal account holders.

## MassPay request message [#masspay-request-message]

### MassPay request fields [#masspay-request-fields]

| Field<br />                              | Description<br />                                                                                                                                                                                                                                                                                                                                                               |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `EmailSubject`<br />                     | `xs:string`<br /&#x3E;                  &#x2A;(Optional)* The subject line of the email that PayPal sends when the transaction completes. The subject line is the same for all recipients.<br />                  Character length and limitations: 255 single-byte alphanumeric characters<br />                                                                               |
| [`MassPayItem`](#masspayitem-type)<br /> | [`ebl:MassPayItemType`](#masspayitem-type)<br /&#x3E;                  &#x2A;(Required)* Details of each payment.<br />                   > **Note:** &#x2A;*Note:** A single `MassPayRequest` can include up to 250 `MassPayItem`s. See `MassPayItem` type below for a list of fields that you repeat for each recipient.                                                      |
| `ReceiverType`<br />                     | `ebl:ReceiverInfoCodeType`<br /&#x3E;                  &#x2A;(Optional)* How you identify the recipients of payments in this call to `MassPay`. Applies to all recipients. Value is:<br /> <br />                 `EmailAddress`<br />`UserID`<br />`PhoneNumber`<br />                  > **Note:** &#x2A;*Note:** In the sandbox environment, `PhoneNumber` is not supported. |

### MassPayItem type [#masspayitem-type]

| Field<br />           | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ReceiverEmail`<br /> | `ebl:EmailAddressType`<br /&#x3E;                  &#x2A;(See note)* Email address of recipient.<br />                   > **Note:** &#x2A;*Note:** You must specify either `ReceiverEmail`, `ReceiverPhone`, or `ReceiverID` depending on the value passed for `ReceiverType`, and all MassPay items in a single request must use the same field to identify recipients.                  Character length and limitations: 127 single-byte characters maximum.<br />                                                                                                                                                                                |
| `ReceiverPhone`<br /> | `xs:string`<br /&#x3E;                  &#x2A;(See note)* Phone number of recipient.<br />                   > **Note:** &#x2A;*Note:** You must specify either `ReceiverEmail`, `ReceiverPhone`, or `ReceiverID` depending on the value passed for `ReceiverType`, and all MassPay items in a single request must use the same field to identify recipients.                                                                                                                                                                                                                                                                                         |
| `ReceiverID`<br />    | `ebl:UserIDType`<br /&#x3E;                  &#x2A;(See note)* Unique PayPal customer account number. This value corresponds to the value of `PayerID` returned by [`GetTransactionDetails`](/api/nvp-soap/get-transaction-details-soap/#gettransactiondetails-response-fields).<br />                   > **Note:** &#x2A;*Note:** You must specify either `ReceiverEmail`, `ReceiverPhone`, or `ReceiverID` depending on the value passed for `ReceiverType`, and all MassPay items in a single request must use the same field to identify recipients.                  Character length and limitations: 17 single-byte characters maximum.<br /> |
| `Amount`<br />        | `cc:BasicAmountType`<br /&#x3E;                  &#x2A;(Required)* Payment amount. You must set the `currencyID` attribute to one of the three-character [currency codes](/archive/mass-pay/integration-guide/currency-codes) for any of the supported PayPal currencies.<br />                   > **Note:** &#x2A;*Note:** You cannot mix currencies in a single MassPay request. A single request must include items that are of the same currency.                                                                                                                                                                                                |
| `UniqueId`<br />      | `xs:string`<br /&#x3E;                  &#x2A;(Optional)* Transaction-specific identification number for tracking in an accounting system.<br />                  Character length and limitations: 30 single-byte characters. No whitespace allowed.<br />                                                                                                                                                                                                                                                                                                                                                                                           |
| `Note`<br />          | `xs:string`<br /&#x3E;                  &#x2A;(Optional)* Custom note for each recipient.<br />                  Character length and limitations: 4000 single-byte alphanumeric characters<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

## MassPay response message [#masspay-response-message]

![](https://www.paypalobjects.com/webstatic/en_US/developer/docs/mp/MassPayResponseType1.gif)

> **Note:** **Note:** Only the fields described in this documentation are available for use.

### MassPay response fields [#masspay-response-fields]

The elements returned are the same as for [`AbstractResponseType`](/api/nvp-soap/PayPalSOAPAPIArchitecture/#id09C4BE00W5Z).

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)

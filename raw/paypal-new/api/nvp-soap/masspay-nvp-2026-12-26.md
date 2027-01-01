<!-- Source URL: https://developer.paypal.com/api/nvp-soap/masspay-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: MassPay API operation (NVP)
badges:
  - type: neutral
    text: API
---

# MassPay API operation (NVP) (/api/nvp-soap/masspay-nvp)



Makes a payment to one or more PayPal account holders.

## MassPay request message [#masspay-request-message]

### MassPay request fields [#masspay-request-fields]

| Field          | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `METHOD`       | *(Required)* Must be `MassPay`.                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `EMAILSUBJECT` | *(Optional)* The subject line of the email that PayPal sends when the transaction completes. The subject line is the same for all recipients. Character length and limitations: 255 single-byte alphanumeric characters                                                                                                                                                                                                                                               |
| `CURRENCYCODE` | *(Required)* Currency code. Character length and limitations: Three single-byte characters. Set the `CURRENCYCODE` attribute to one of the three-character [currency codes](/archive/mass-pay/integration-guide/currency-codes) for any of the supported PayPal currencies.<br />  > **Note:** &#x2A;*Note:** You cannot mix currencies in a single MassPay request. A single request must include items that are of the same currency.                               |
| `RECEIVERTYPE` | *(Optional)* How you identify the recipients of payments in this call to `MassPay`. Value is:<br /> `EmailAddress`<br />`UserID`<br />`PhoneNumber`It is the same for all recipients.<br />  > **Note:** &#x2A;*Note:** A single `MassPayRequest` can include up to 250 `MassPayItem`s. See `MassPayItem` type below for a list of fields that you repeat for each recipient.  > **Note:** &#x2A;*Note:** In the sandbox environment, `PhoneNumber` is not supported. |

### MassPayItem type [#masspayitem-type]

| Field              | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `L_EMAILn`         | (See note)<br /> Email address of recipient. > **Note:** &#x2A;*Note:** You must specify either `L_EMAILn`, `L_RECEIVERPHONEn`, or `L_RECEIVERIDn`depending on the value passed for `RECEIVERTYPE`, and all MassPay items in a single request must use the same field to identify recipients. Character length and limitations: 127 single-byte characters maximum.<br />                                                                                                                                                                           |
| `L_RECEIVERPHONEn` | *(See note)* Phone number of recipient. > **Note:** &#x2A;*Note:** You must specify either `L_EMAILn`, `L_RECEIVERPHONEn`, or `L_RECEIVERIDn`depending on the value passed for `RECEIVERTYPE`, and all MassPay items in a single request must use the same field to identify recipients.                                                                                                                                                                                                                                                            |
| `L_RECEIVERIDn`    | *(See note)* Unique PayPal customer account number. This value corresponds to the value of `PAYERID` returned by [`GetTransactionDetails`](/api/nvp-soap/get-transaction-details-nvp/#payer-information-fields).<br />  > **Note:** &#x2A;*Note:** You must specify either `L_EMAILn`, `L_RECEIVERPHONEn`, or `L_RECEIVERIDn`depending on the value passed for `RECEIVERTYPE`, and all MassPay items in a single request must use the same field to identify recipients. Character length and limitations: 17 single-byte characters maximum.<br /> |
| `L_AMTn`           | *(Required)* Payment amount.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `L_UNIQUEIDn`      | (Optional)<br /> Transaction-specific identification number for tracking in an accounting system.Character length and limitations: 30 single-byte characters. No whitespace allowed.<br />                                                                                                                                                                                                                                                                                                                                                          |
| `L_NOTEn`          | (Optional)<br /> Custom note for each recipient.Character length and limitations: 4,000 single-byte alphanumeric<br />                                                                                                                                                                                                                                                                                                                                                                                                                              |

## MassPay response message [#masspay-response-message]

### MassPay response fields [#masspay-response-fields]

The fields in the response are the [standard response header fields](/api/nvp-soap/NVPAPIOverview/#respond-to-an-nvp-response).

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)

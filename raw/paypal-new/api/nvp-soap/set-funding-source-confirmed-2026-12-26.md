<!-- Source URL: https://developer.paypal.com/api/nvp-soap/set-funding-source-confirmed.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: SetFundingSourceConfirmed API operation
badges:
  - type: neutral
    text: API
---

# SetFundingSourceConfirmed API operation (/api/nvp-soap/set-funding-source-confirmed)



> **Note:** **Important:** The Adaptive Platform API is not available for new integrations. PayPal provides this documentation to support existing integrations. If you're starting an integration, [we recommend our latest solutions](/).

Sets up bank accounts as funding sources for PayPal accounts.

## SetFundingSourceConfirmed request [#setfundingsourceconfirmed-request]

### SetFundingSourceConfirmed request fields [#setfundingsourceconfirmed-request-fields]

| Field<br />              | Description                                                                                                                                                                                                                                                                                                |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `accountId`<br />        | `xs:string`<br /&#x3E; &#x2A;(Optional)* The merchant account Id of the PayPal account to which the funding source was added in the AddPaymentCard or AddBankAccount request. You must specify either the `accountId` or `mailAddress` when making this request, but never both in the same request.<br /> |
| `emailAddress`<br />     | `xs:string`<br /&#x3E; &#x2A;(Optional)* The email address of the PayPal account to which the funding source was added in the AddPaymentCard or AddBankAccount request. You must specify either the `accountId` or `mailAddress` when making this request, but never both in the same request.<br />       |
| `fundingSourceKey`<br /> | `xs:string`<br /> The funding source key returned in the AddBankAccount or AddPaymentCard response.<br />                                                                                                                                                                                                  |
| `requestEnvelope`<br />  | `common:RequestEnvelope`<br /&#x3E; &#x2A;(Required)* Information common to each API operation, such as the language in which an error message is returned.<br />                                                                                                                                          |

### RequestEnvelope fields [#requestenvelope-fields]

| Field<br />           | Description<br />                                                                                                                                                                                                            |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `detailLevel`<br />   | `common:DetailLevelCode`<br /> The level of detail required by the client application for component such as Item, Transaction. Value is:<br /> `ReturnAll` — This value provides the maximum level of detail (default)<br /> |
| `errorLanguage`<br /> | `xs:string`<br /> The RFC 3066 language in which error messages are returned; by default it is `en_US`, which is the only language currently supported<br />                                                                 |

## SetFundingSourceConfirmed response [#setfundingsourceconfirmed-response]

### ResponseEnvelope fields [#responseenvelope-fields]

| Field<br />           | Description<br />                                                                                                                                                                                                                                                                                                                               |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ack`<br />           | `common:AckCode`<br /> Acknowledgment code. Value is:<br /> `Success` — Operation completed successfully<br />`Failure` — Operation failed<br />`Warning` — warning<br />`SuccessWithWarning` — Operation completed successfully; however, there is a warning message<br />`FailureWithWarning` — Operation failed with a warning message<br /> |
| `build`<br />         | Build number; used only by Merchant Technical Support.<br />                                                                                                                                                                                                                                                                                    |
| `correlationId`<br /> | Correlation ID; used only by Merchant Technical Support.<br />                                                                                                                                                                                                                                                                                  |
| `timestamp`<br />     | The date on which the response was sent. The time is not supported.<br />                                                                                                                                                                                                                                                                       |

## SetFundingSourceConfirmed errors [#setfundingsourceconfirmed-errors]

| Variable     | Description                                                                                                                                                                                                                                |   |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | - |
| 500000<br /> | Framework failure. Retry.<br />                                                                                                                                                                                                            |   |
| 520002<br /> | Internal error                                                                                                                                                                                                                             |   |
| 520003<br /> | Invalid credentials.                                                                                                                                                                                                                       |   |
| 550001<br /> | User is not allowed to perform this action                                                                                                                                                                                                 |   |
| 560022<br /> | Invalid header.                                                                                                                                                                                                                            |   |
| 560029<br /> | The required \<name> header is missing from the HTTP request.                                                                                                                                                                              |   |
| 580001       | Invalid request:<br /> PayPal account specified in the request is locked<br />PayPal account specified in the request is closed<br />Operation is not supported: PA\_Replaceable\_Value<br />Invalid request: PA\_Replaceable\_Value<br /> |   |
| 580022       | Request parameter is invalid:<br /> Expired createAccountKey<br />Invalid request parameter: PA\_Replaceable\_Value<br />Invalid request parameter: createAccountKey<br />Invalid request parameter: ipAddress<br />                       |   |
| 580023<br /> | The argument is inconsistent with the rest of the request<br /> Account cannot be confirmed with the request parameter provided<br />Account associated with createAccountKey is different from the one provided in the request<br />      |   |
| 580027<br /> | The parameter is not supported.<br />                                                                                                                                                                                                      |   |

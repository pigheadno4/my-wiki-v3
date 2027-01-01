<!-- Source URL: https://developer.paypal.com/api/nvp-soap/check-compliance-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: CheckComplianceStatus API operation
badges:
  - type: neutral
    text: API
---

# CheckComplianceStatus API operation (/api/nvp-soap/check-compliance-status)



> **Note:** **Important:** The Adaptive Platform API is not available for new integrations. PayPal provides this documentation to support existing integrations. If you're starting an integration, [we recommend our latest solutions](/).

Determines whether a PayPal account has achieved the level of compliance required for a given capability, such as Cash In/Cash Out.

> **Note:** **Note:** Only authorized, tier 1 partners may make this call. If you want to use this API, please contact your PayPal integration manager for permission.

## CheckComplianceStatusRequest message [#checkcompliancestatusrequest-message]

The `CheckComplianceStatusRequest` message supplies information identifying the PayPal account for which to check compliance status.

### CheckComplianceStatusRequest fields [#checkcompliancestatusrequest-fields]

| Field               | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `accountIdentifier` | `aa:AccountIdentifierType`<br /&#x3E; &#x2A;(Required)* Identifies the PayPal account for which to check compliance status. Must be one (and only one) of these account identifier types:`emailAddress`, `xs:string`<br /> (*Optional*) Email address of the PayPal account holder`mobilePhoneNumber`, `xs:string`<br /> (*Optional*) Mobile phone number of the PayPal account holder`accountId`, `xs:string`<br /> (*Optional*) Account Id of the PayPal account holder |
| `requestEnvelope`   | `common:RequestEnvelope`<br /&#x3E; &#x2A;(Required)* Information common to all API operations, such as the language in which an error message is returned. See [RequestEnvelope Fields](#id098QF70J0QN) for details.                                                                                                                                                                                                                                                     |

### RequestEnvelope fields [#requestenvelope-fields]

| Field           | Description                                                                                                                                                                                                                |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `detailLevel`   | `common:DetailLevelCode`<br /> The level of detail required by the client application for components such as Item, Transaction. Allowed values are:`ReturnAll` - This value provides the maximum level of detail (default) |
| `errorLanguage` | `xs:string`<br /> The RFC 3066 language in which error messages are returned; by default, this language is `en_US` - the only language currently supported.                                                                |

## CheckComplianceStatusResponse message [#checkcompliancestatusresponse-message]

The `CheckComplianceStatusResponse` message returns the compliance status of the PayPal account identified in the request.

### CheckComplianceStatusResponse fields [#checkcompliancestatusresponse-fields]

| Field              | Definition                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `denialReason`     | `xs:string`<br /> The reason that `execStatus` is `DENY`. Possible values:<br />`CLIENT_NOT_SUPPORTED` - The specified partner is not authorized to call `CheckComplianceStatus`.`COUNTRY_NOT_SUPPORTED` - The `CheckComplianceStatus` API does not work in the specified country.`VERIFICATION_NOT_COMPLETED` - Compliance verification has not yet been completed; a user action may be required.`DOCUMENTS_UNDER_REVIEW` - Compliance verification is under agent review.`DENIED` |
| `execStatus`       | `xs:string`<br /> Indicates whether to allow the requested action. Possible values:<br />`ALLOW` - Allow the requested the action`DENY` - Deny the requested action                                                                                                                                                                                                                                                                                                                  |
| `responseEnvelope` | `common:ResponseEnvelope`<br /> Common response information, including a timestamp and the response acknowledgment status. See [ResponseEnvelope Fields](#id098QF50F04Y) for details.                                                                                                                                                                                                                                                                                                |

### ResponseEnvelope fields [#responseenvelope-fields]

| Field           | Description                                                                                                                                                                                                                                                                                                        |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `ack`           | `common:AckCode`<br /> Acknowledgment code. Possible values:`Success` - Operation completed successfully`Failure` - Operation failed`Warning` - Warning`SuccessWithWarning` - Operation completed successfully; however, there is a warning message.`FailureWithWarning` - Operation failed with a warning message |
| `build`         | Build number - Used only by Merchant Technical Support.                                                                                                                                                                                                                                                            |
| `correlationId` | Correlation ID - Used only by Merchant Technical Support.                                                                                                                                                                                                                                                          |
| `timestamp`     | The date on which the response was sent. The time is not supported.                                                                                                                                                                                                                                                |

## CheckComplianceStatus errors [#checkcompliancestatus-errors]

| Error Code | Error Message                                                                                                | Additional Information                                                                                                                                                                                                                                                         |
| ---------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 500000     | Framework failure. Retry.                                                                                    |                                                                                                                                                                                                                                                                                |
| 520002     | Internal error                                                                                               |                                                                                                                                                                                                                                                                                |
| 520003     | Invalid credentials                                                                                          |                                                                                                                                                                                                                                                                                |
| 550001     | User is not allowed to perform this action                                                                   | The user does not have permission to call the `CheckComplianceStatus` API.                                                                                                                                                                                                     |
| 560022     | Invalid header                                                                                               |                                                                                                                                                                                                                                                                                |
| 560029     | The required &#x2A;\<name>* header is missing from the HTTP request                                          |                                                                                                                                                                                                                                                                                |
| 580001     | Invalid request                                                                                              |                                                                                                                                                                                                                                                                                |
| 580022     | Invalid request parameter: &#x2A;\<name>*&#x61;ccountId with value user's inputaccountIdentifieremailAddress | <br /><br />The format of the account Id passed for accountIdentifier is invalid.The specified accountIdentifier (email address, account Id, or mobile phone number) was not found in PayPal's system.The format of the email address passed for accountIdentifier is invalid. |
| 580023     | The argument is inconsistent with the rest of the request                                                    |                                                                                                                                                                                                                                                                                |
| 580027     | The parameter is not supported                                                                               |                                                                                                                                                                                                                                                                                |
| 580029     | Missing required request parameter: accountIdentifier                                                        | The request message did not contain an accountIdentifier field. This field is required.                                                                                                                                                                                        |

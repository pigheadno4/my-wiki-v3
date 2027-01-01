<!-- Source URL: https://developer.paypal.com/api/nvp-soap/update-compliance-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: UpdateComplianceStatus API operation
badges:
  - type: neutral
    text: API
---

# UpdateComplianceStatus API operation (/api/nvp-soap/update-compliance-status)



> **Note:** **Important:** The Adaptive Platform API is not available for new integrations. PayPal provides this documentation to support existing integrations. If you're starting an integration, [we recommend our latest solutions](/).

Sets the compliance status of a PayPal account. In addition, this API lets you supply basic audit trail information.

> **Note:** **Note:** Currently, this API works for Japanese PayPal accounts only.

## UpdateComplianceStatusRequest message [#updatecompliancestatusrequest-message]

The `UpdateComplianceStatusRequest` message supplies information for setting the compliance status of the specified the PayPal account.

### UpdateComplianceStatusRequest fields [#updatecompliancestatusrequest-fields]

| **Field**           | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `accountIdentifier` | `aa:AccountIdentifierType`&#x2A;<br />(Required)* Identifies the PayPal account for which to set compliance status. Must be one (and only one) of these account identifier types:`emailAddress`, `xs:string`<br /> (*Optional*) Email address of the PayPal account holder`mobilePhoneNumber`, `xs:string`<br /> (*Optional*) Mobile phone number of the PayPal account holder`accountId`, `xs:string`<br /> (*Optional*) Account Id of the PayPal account holder |
| `auditDetails`      | `aa:AuditDetailsType`<br /&#x3E; &#x2A;(Required)* A structure containing information about the audit performed to establish compliance. See [AuditDetailsType Fields](#type_audit_details) for details.                                                                                                                                                                                                                                                          |
| `auditeeInfo`       | `aa:AuditeeInfoType`<br /&#x3E; &#x2A;(Required)* A structure containing information describing the customer that was audited. See [AuditeeInfoType Fields](#type_auditee_info) for details.                                                                                                                                                                                                                                                                      |
| `auditorList`       | `aa:AuditorList`<br /&#x3E; &#x2A;(Optional)* A structure containing information identifying the officer(s) that performed the audit. See [AuditorList Fields](#type_auditor_list) for details.                                                                                                                                                                                                                                                                   |
| `requestEnvelope`   | `common:RequestEnvelope`<br /&#x3E; &#x2A;(Required)* Information common to all API operations, such as the language in which an error message is returned. See [RequestEnvelope Fields](#id098QF70J0QN) for details.                                                                                                                                                                                                                                             |

### AuditDetailsType fields [#auditdetailstype-fields]

| Field           | Description                                                                                                                                              |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `data`          | `aa:TupleType`<br /&#x3E; &#x2A;(Optional)* A structure containing any number of name-value pairs. See [TupleType Fields](#type_tuple_type) for details. |
| `level`         | `xs:string`<br /&#x3E; &#x2A;(Required)* Audit level                                                                                                     |
| `method`        | `xs:string`<br /&#x3E; &#x2A;(Required)* Audit method                                                                                                    |
| `policyVersion` | `xs:string`<br /&#x3E; &#x2A;(Optional)* Version of the audit policy used                                                                                |
| `reason`        | `xs:string`<br /&#x3E; &#x2A;(Required)* Reason for the audit                                                                                            |
| `status`        | `xs:string`<br /&#x3E; &#x2A;(Required)* Status of the audit                                                                                             |

### AuditeeInfoType fields [#auditeeinfotype-fields]

| Field               | Description                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `accountIdentifier` | `aa:AccountIdentifierType`<br /&#x3E; &#x2A;(Required)* Identifies the PayPal account that was audited. Must be one (and only one) of these account identifier types:`emailAddress`, `xs:string`<br /> (*Optional*) Email address of the PayPal account holder`mobilePhoneNumber`, `xs:string`<br /> (*Optional*) Mobile phone number of the PayPal account holder`accountId`, `xs:string`<br /> (*Optional*) Account Id of the PayPal account holder |
| `data`              | `aa:TupleType`<br /&#x3E; &#x2A;(Optional)* A structure containing any number of name-value pairs. See [TupleType Fields](#type_tuple_type) for details.                                                                                                                                                                                                                                                                                              |
| `document`          | `aa:DocumentType`<br /&#x3E; &#x2A;(Optional)* A structure containing information about an audit document. See [DocumentType Fields](#type_document_type) for details.                                                                                                                                                                                                                                                                                |

### AuditorList fields [#auditorlist-fields]

| Field     | Description                                                                                                                                               |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `auditor` | `aa:Auditor`<br /&#x3E; &#x2A;(Required)* A structure containing any number of Auditor structures. See [Auditor Fields](#type_auditor) for details.<br /> |

### TupleType fields [#tupletype-fields]

| Field   | Description                                                                       |
| ------- | --------------------------------------------------------------------------------- |
| `name`  | `xs:string`<br /&#x3E; &#x2A;(Required)* The name component of a name-value pair  |
| `value` | `xs:string`<br /&#x3E; &#x2A;(Required)* The value component of a name-value pair |

### DocumentType fields [#documenttype-fields]

| Field      | Description                                                                 |
| ---------- | --------------------------------------------------------------------------- |
| `filename` | `xs:string`<br /&#x3E; &#x2A;(Required)* The file name of an audit document |
| `type`     | `xs:string`<br /&#x3E; &#x2A;(Required)* The type of audit document         |

### Auditor fields [#auditor-fields]

| Field    | Description                                                                                     |
| -------- | ----------------------------------------------------------------------------------------------- |
| `action` | `xs:string`<br /&#x3E; &#x2A;(Required)* Action taken by the auditor                            |
| `id`     | `xs:string`<br /&#x3E; &#x2A;(Required)* Value that identifies an auditor within his company    |
| `name`   | `xs:string`<br /&#x3E; &#x2A;(Required)* Auditor's name                                         |
| `notes`  | `xs:string`<br /&#x3E; &#x2A;(Optional)* Notes from auditor pertaining to the compliance update |

### RequestEnvelope fields [#requestenvelope-fields]

| Field           | Description                                                                                                                                                                                                                |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `detailLevel`   | `common:DetailLevelCode`<br /> The level of detail required by the client application for components such as Item, Transaction. Allowed values are:`ReturnAll` - This value provides the maximum level of detail (default) |
| `errorLanguage` | `xs:string`<br /> The RFC 3066 language in which error messages are returned; by default, this language is `en_US`—the only language currently supported.                                                                  |

## UpdateComplianceStatusResponse message [#updatecompliancestatusresponse-message]

The `UpdateComplianceStatusResponse` message returns the results of the update compliance status request.

### UpdateComplianceStatusResponse fields [#updatecompliancestatusresponse-fields]

| Field              | Definition                                                                                                                                                                            |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `execStatus`       | `xs:string`<br /> Indicates whether to allow the requested action. Possible values:<br />`ALLOW` - Allow the requested the action.`DENY` - Deny the requested action.                 |
| `responseEnvelope` | `common:ResponseEnvelope`<br /> Common response information, including a timestamp and the response acknowledgment status. See [ResponseEnvelope Fields](#id098QF50F04Y) for details. |

### ResponseEnvelope fields [#responseenvelope-fields]

| Field           | Description                                                                                                                                                                                                                                                                                                        |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `ack`           | `common:AckCode`<br /> Acknowledgment code. Possible values:`Success` - Operation completed successfully`Failure` - Operation failed`Warning` - Warning`SuccessWithWarning` - Operation completed successfully; however, there is a warning message.`FailureWithWarning` - Operation failed with a warning message |
| `build`         | Build number - Used only by Merchant Technical Support.                                                                                                                                                                                                                                                            |
| `correlationId` | Correlation ID - Used only by Merchant Technical Support.                                                                                                                                                                                                                                                          |
| `timestamp`     | The date on which the response was sent. The time is not supported.                                                                                                                                                                                                                                                |

## UpdateComplianceStatus errors [#updatecompliancestatus-errors]

| Error Code | Error Message                                                                                                                                                                                                                                                                                | Additional Information                                            |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| 550001     | User is not allowed to perform this action                                                                                                                                                                                                                                                   | The user does not have permission to call this API.               |
| 580022     | Invalid request parameter: accountIdentifier                                                                                                                                                                                                                                                 | Invalid accountIdentifier information                             |
| 580027     | The parameter is not supported: auditDetails.level                                                                                                                                                                                                                                           | The supplied audit details level is not supported by the API call |
| 580029     | Missing required request parameter: &#x2A;\<name>*<br /> accountIdentifierauditDetails.levelauditDetails.statusauditDetails.methodauditDetails.reasonauditDetails.data.sales\_channelauditDetails.data.verification\_action\_takenauditDetails.data.callee\_nameauditDetails.data.call\_data | Missing required request parameter: &#x2A;\<name>*                |

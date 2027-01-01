<!-- Source URL: https://developer.paypal.com/api/nvp-soap/mark-invoice-as-refunded.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: MarkInvoiceAsRefunded API operation
badges:
  - type: neutral
    text: API
---

# MarkInvoiceAsRefunded API operation (/api/nvp-soap/mark-invoice-as-refunded)



> **Note:** **Important:** The Adaptive Platform API is not available for new integrations. PayPal provides this documentation to support existing integrations. If you're starting an integration, [we recommend our latest solutions](/).

Marks an invoice as refunded. This API operation canonly be used for full refunds.

## MarkInvoiceAsRefundedRequest message [#markinvoiceasrefundedrequest-message]

Use the `MarkInvoiceAsRefundedRequest` message to mark an invoice as refunded.

### RequestEnvelope fields [#requestenvelope-fields]

| Field           | Description                                                                                                                                                                                                                                                                                                                                                                  |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `detailLevel`   | `common:DetailLevelCode&#x60; &#x2A;(Optional)* Level of detail required by the client application pertaining to a particular data component. The detail level is specified as a detail level code, which has all the enumerated values of the detail level for the component. By default, the detail level code is `ReturnAll`, which provides the maximum level of detail. |
| `errorLanguage` | `xs:string&#x60; &#x2A;(Required)* RFC 3066 language in which error messages are returned; by default it is `en_US`, which is the only language currently supported.                                                                                                                                                                                                         |

### MarkInvoiceAsRefundedRequest fields [#markinvoiceasrefundedrequest-fields]

| Field             | Description                                                                                                                                           |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `invoiceID`       | `xs:string&#x60; &#x2A;(Required)* ID of the invoice to mark as refunded.                                                                             |
| `refundDetail`    | `inv:OtherPaymentRefundDetailsType&#x60; &#x2A;(Required)* Details of the refund made against this invoice.                                           |
| `requestEnvelope` | `common:requestEnvelope&#x60; &#x2A;(Required)* Information common to each API operation, such as the language in which an error message is returned. |

## MarkInvoiceAsRefundedResponse message [#markinvoiceasrefundedresponse-message]

The `MarkInvoiceAsRefundedResponse` message marks an invoice as refunded.

### ResponseEnvelope fields [#responseenvelope-fields]

| Field           | Description                                                                                                                                                                                                                                                                                                                                    |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ack`           | `common:AckCode` Acknowledgment code. Value is:<br />`Success` — The operation completed successfully.`Failure` — The operation failed.`SuccessWithWarning` — The operation completed successfully; however, there is a warning message.`FailureWithWarning `— The operation failed with a warning message.                                    |
| `build`         | `xs:string` Build number. It is used only by PayPal Merchant Technical Support.                                                                                                                                                                                                                                                                |
| `correlationId` | `xs:string` Correlation identifier. It is a 13-character, alphanumeric string (for example, `db87c705a910e`) that is used only by PayPal Merchant Technical Support. > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues. |
| `timestamp`     | `xs:datetime` Date on which the response was sent, for example: `2012-04-02T22:33:35.774-07:00` > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues.                                                                      |

### MarkInvoiceAsRefundedResponse fields [#markinvoiceasrefundedresponse-fields]

| Field              | Description                                                                                                          |
| ------------------ | -------------------------------------------------------------------------------------------------------------------- |
| `responseEnvelope` | `common:ResponseEnvelope` Common response information, including a timestamp and the response acknowledgment status. |
| `invoiceID`        | `xs:string` ID of the invoice marked as refunded.                                                                    |
| `invoiceNumber`    | `xs:string` Number of the invoice marked as refunded.                                                                |
| `invoiceURL`       | `xs:string` The URL of the details page of the invoice that was marked as refunded.                                  |

## PPFault message [#ppfault-message]

The `PPFaultMessage` returns `ErrorData` and the `ResponseEnvelope` information to your application if an error occurs.

### FaultMessage fields [#faultmessage-fields]

| Field              | Description                                                                                                          |
| ------------------ | -------------------------------------------------------------------------------------------------------------------- |
| `error`            | `common:ErrorData` Detailed error information.                                                                       |
| `responseEnvelope` | `common:ResponseEnvelope` Common response information, including a timestamp and the response acknowledgment status. |

### ErrorData fields [#errordata-fields]

| Field         | Description                                                                                                                                                                                                                        |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `category`    | `common:ErrorCategory` The location where the error occurred. Value is:<br />`System` — The system encountered errors; try again`Application` — The application encountered errors; try again`Request` — The request was incorrect |
| `domain`      | `xs:string` The domain to which this service belongs.                                                                                                                                                                              |
| `errorId`     | `xs:long` A 6-digit number that uniquely identifies a particular error.                                                                                                                                                            |
| `exceptionID` | This field is not used.                                                                                                                                                                                                            |
| `message`     | `xs:string` A description of the error.                                                                                                                                                                                            |
| `parameter`   | `common:ErrorParameter` Represents contextual information about the error.                                                                                                                                                         |
| `severity`    | `common:ErrorSeverity` The severity of the error encountered. Value is:<br />`Error` — Processing of the request was interrupted`Warning` — Processing of the request was completed                                                |
| `subdomain`   | This field is not used.                                                                                                                                                                                                            |

### ResponseEnvelope fields [#responseenvelope-fields-1]

| Field           | Description                                                                                                                                                                                                                                                                                                                                    |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ack`           | `common:AckCode` Acknowledgment code. Value is:<br />`Success` — The operation completed successfully.`Failure` — The operation failed.`SuccessWithWarning` — The operation completed successfully; however, there is a warning message.`FailureWithWarning `— The operation failed with a warning message.                                    |
| `build`         | `xs:string` Build number. It is used only by PayPal Merchant Technical Support.                                                                                                                                                                                                                                                                |
| `correlationId` | `xs:string` Correlation identifier. It is a 13-character, alphanumeric string (for example, `db87c705a910e`) that is used only by PayPal Merchant Technical Support. > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues. |
| `timestamp`     | `xs:datetime` Date on which the response was sent, for example: `2012-04-02T22:33:35.774-07:00` > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues.                                                                      |

## MarkInvoiceAsRefunded API errors [#markinvoiceasrefunded-api-errors]

| Code   | Message                                                                                                                                                       | Additional Information |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| 520002 | Internal error.                                                                                                                                               |                        |
| 520003 | Authentication failed. API credentials are incorrect.                                                                                                         |                        |
| 520009 | Account is restricted.                                                                                                                                        |                        |
| 550026 | Partner did not create the invoice but attempted to access or modify it; a merchant's invoice can be accessed or modified only by the partner who created it. |                        |
| 550027 | Merchant cannot access or modify an invoice they did not create; an invoice can only be accessed or modified by the party who created it.                     |                        |
| 570058 | Authentication failed. User account is not confirmed.                                                                                                         |                        |
| 580022 | This error code corresponds to validation error messages that deal with errors of supplied parameters.                                                        |                        |
| 580047 | Invoice does not exist.                                                                                                                                       |                        |

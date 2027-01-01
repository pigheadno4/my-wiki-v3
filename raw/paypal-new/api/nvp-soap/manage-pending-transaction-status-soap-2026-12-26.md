<!-- Source URL: https://developer.paypal.com/api/nvp-soap/manage-pending-transaction-status-soap.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: ManagePendingTransactionStatus API operation (SOAP)
badges:
  - type: neutral
    text: API
---

# ManagePendingTransactionStatus API operation (SOAP) (/api/nvp-soap/manage-pending-transaction-status-soap)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We
> accept new integrations and support existing integrations, but there are
> newer solutions. If you're starting an integration,
> [we recommend our latest solutions](/).

Accepts or denies a pending transaction held by Fraud Management Filters.

## ManagePendingTransactionStatus request message [#managependingtransactionstatus-request-message]

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/ManagePendingTransactionStatusRequestType1.gif" />

> **Note:** **Note:** Only the fields described in this documentation are
> available for use.

### ManagePendingTransactionStatus request fields [#managependingtransactionstatus-request-fields]

| Field                 | Description                                                                                                                                                                                                                                |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `TransactionID`<br /> | *(Required)* The transaction ID of the payment transaction.<br /> Character length and limitations: 17 characters. [Orders](/archive/paypal-payments-standard/admin/auth-capture#types-of-authorizations) transactions have 19 characters. |
| `Action`<br />        | *(Required)* The operation to perform on the transaction. Value is:<br /> `Accept` — Accepts the payment`Deny` — Rejects the payment                                                                                                       |

## ManagePendingTransactionStatus response message [#managependingtransactionstatus-response-message]

### ManagePendingTransactionStatus response fields [#managependingtransactionstatus-response-fields]

| Field                 | Description                                                                                                                                                                                                                                                                   |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `TransactionID`<br /> | *(Optional)* The transaction ID of the transaction with the denied or accepted payment.<br /> Character length and limitations: 17 characters. [Orders](/archive/paypal-payments-standard/admin/auth-capture#types-of-authorizations) transactions have 19 characters.        |
| `Status`<br />        | Displays in the following message:<br /> `The Status of the transaction after running your action (accept/deny) is TransactionStatus.` TransactionStatus is one of these values:<br /> PendingProcessingCompletedDeniedReversedDisplay OnlyPartially RefundedCreated Refunded |

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)

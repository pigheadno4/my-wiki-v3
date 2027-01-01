<!-- Source URL: https://developer.paypal.com/api/nvp-soap/manage-pending-transaction-status-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: ManagePendingTransactionStatus API operation (NVP)
badges:
  - type: neutral
    text: API
---

# ManagePendingTransactionStatus API operation (NVP) (/api/nvp-soap/manage-pending-transaction-status-nvp)



Accepts or denies a pending transaction held by Fraud Management Filters.

## ManagePendingTransactionStatus request message [#managependingtransactionstatus-request-message]

### ManagePendingTransactionStatus request fields [#managependingtransactionstatus-request-fields]

| Field                 | Description                                                                                                                                                                                                                                |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `METHOD`<br />        | *(Required)* Must be `ManagePendingTransactionStatus`.<br />                                                                                                                                                                               |
| `TRANSACTIONID`<br /> | *(Required)* The transaction ID of the payment transaction.<br /> Character length and limitations: 17 characters. [Orders](/archive/paypal-payments-standard/admin/auth-capture#types-of-authorizations) transactions have 19 characters. |
| `ACTION`<br />        | *(Required)* The operation you want to perform on the transaction. Value is:<br /> `Accept` — Accepts the payment<br />`Deny` — Rejects the payment<br />                                                                                  |

## ManagePendingTransactionStatus response message [#managependingtransactionstatus-response-message]

### ManagePendingTransactionStatus response fields [#managependingtransactionstatus-response-fields]

| Field                 | Description                                                                                                                                                                                                                                                                                                                           |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `TRANSACTIONID`<br /> | *(Optional)* The transaction ID of the transaction with the denied or accepted payment.<br />                                                                                                                                                                                                                                         |
| `STATUS`<br />        | Displays in the following message:<br /> `The Status of the transaction after running your action (accept/deny) is TransactionStatus.` TransactionStatus is one of the following values:<br /> Pending<br />Processing<br />Completed<br />Denied<br />Reversed<br />Display Only<br />Partially Refunded<br />Created Refunded<br /> |

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)

<!-- Source URL: https://developer.paypal.com/api/nvp-soap/get-balance-soap.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: GetBalance API operation (SOAP)
badges:
  - type: neutral
    text: API
---

# GetBalance API operation (SOAP) (/api/nvp-soap/get-balance-soap)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Shows the available balance for a PayPal account.

## GetBalance request message [#getbalance-request-message]

![](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/GetBalanceRequestType1.gif)

> **Note:** **Note:** Only the fields described in this documentation are available for use.

### GetBalance request fields [#getbalance-request-fields]

| Field<br />                 | Description<br />                                                                                                                                                                                                                                                                                                                                                                     |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ReturnAllCurrencies`<br /> | `xs:string`<br /&#x3E; &#x2A;(Optional)* Indicates whether to return all currencies. Value is:<br /> `0` — Return only the balance for the primary currency holding.<br />`1` — Return the balance for each currency holding.<br /> > **Note:** &#x2A;*Note:** This field is available since `version` `51`. Prior versions return only the balance for the primary currency holding. |

## GetBalance response message [#getbalance-response-message]

![GetBalanceResponseType,Diagram](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/GetBalanceResponseType1.gif)

> **Note:** **Note:** Only the fields described in this documentation are available for use.

### GetBalance response fields [#getbalance-response-fields]

| Field<br />              | Description<br />                                                                                                                                                                                                     |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Balance`<br />          | `ebl:BasicAmountType`<br /> Available balance and associated [currency code](/api/nvp-soap/currency-codes/) for the primary currency holding.<br />                                                                   |
| `BalanceTimeStamp`<br /> | `xs:dateTime`<br /> Time that the balance was reported.<br />                                                                                                                                                         |
| `BalanceHoldings`<br />  | `ebl:BasicAmountType`<br /> Available balance and associated [currency code](/api/nvp-soap/currency-codes/) for each currency held, including the primary currency. The first currency is the primary currency.<br /> |

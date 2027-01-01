<!-- Source URL: https://developer.paypal.com/api/nvp-soap/get-balance-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: GetBalance API operation (NVP)
badges:
  - type: neutral
    text: API
---

# GetBalance API operation (NVP) (/api/nvp-soap/get-balance-nvp)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Shows the available balance for a PayPal account.

## GetBalance request message [#getbalance-request-message]

### GetBalance request fields [#getbalance-request-fields]

| Field<br />                 | Description<br />                                                                                                                                                                                                                                                                                                                                         |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `METHOD`<br />              | *(Required)* Must be `GetBalance`.<br />                                                                                                                                                                                                                                                                                                                  |
| `RETURNALLCURRENCIES`<br /> | *(Optional)* Indicates whether to return all currencies. Value is:<br /> `0` — Return only the balance for the primary currency holding.<br />`1` — Return the balance for each currency holding.<br /> > **Note:** &#x2A;*Note:** This field is available since `version` `51`. Prior versions return only the balance for the primary currency holding. |

## GetBalance response message [#getbalance-response-message]

### GetBalance response fields [#getbalance-response-fields]

| Field<br />             | Description<br />                                                                                                       |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `L_AMTn`<br />          | Available balance and associated [currency code](/api/nvp-soap/currency-codes/) for the primary currency holding.<br /> |
| `L_CURRENCYCODEn`<br /> | Currency code, such as USD, associated with the holding.<br />                                                          |

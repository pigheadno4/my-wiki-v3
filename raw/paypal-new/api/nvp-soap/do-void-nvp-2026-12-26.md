<!-- Source URL: https://developer.paypal.com/api/nvp-soap/do-void-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: DoVoid API operation (NVP)
badges:
  - type: neutral
    text: API
---

# DoVoid API operation (NVP) (/api/nvp-soap/do-void-nvp)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Voids an order or an authorization.

## DoVoid request message [#dovoid-request-message]

### DoVoid request fields [#dovoid-request-fields]

| Field                   | Description                                                                                                                                                                                                                                                                                                                                                                                                        |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `METHOD`<br />          | *(Required)* Must be `DoVoid`.<br />                                                                                                                                                                                                                                                                                                                                                                               |
| `AUTHORIZATIONID`<br /> | *(Required)* Original authorization ID specifying the authorization to void or, to void an order, the order ID.<br />  > **Note:** &#x2A;*Important:** If you are voiding a transaction that has been reauthorized, use the ID from the original authorization, and not the reauthorization. Character length and limitations: 19 single-byte characters<br />                                                     |
| `NOTE`<br />            | *(Optional)* Informational note about this void that is displayed to the buyer in email and in their transaction history.<br /> Character length and limitations: 255 single-byte characters<br />                                                                                                                                                                                                                 |
| `MSGSUBID`<br />        | (*Optional*) A message ID used for idempotence to uniquely identify a message. This ID can later be used to request the latest results for a previous request without generating a new request. Examples of this include requests due to timeouts or errors during the original request.<br /> Character length and limitations: 38 single-byte characters<br /> This field is available since version 94.0.<br /> |

## DoVoid response message [#dovoid-response-message]

### DoVoid response fields [#dovoid-response-fields]

| Field                   | Description                                                                                                                                                                                                                                                                                                                                                                                           |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AUTHORIZATIONID`<br /> | *(Optional)* Authorization identification number you specified in the request.<br /> Character length and limitations: 19 single-byte characters<br />                                                                                                                                                                                                                                                |
| `MSGSUBID`<br />        | A message ID used for idempotence to uniquely identify a message. This ID can later be used to request the latest results for a previous request without generating a new request. Examples of this include requests due to timeouts or errors during the original request.<br /> Character length and limitations: 38 single-byte characters<br /> This field is available since version 94.0.<br /> |

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)

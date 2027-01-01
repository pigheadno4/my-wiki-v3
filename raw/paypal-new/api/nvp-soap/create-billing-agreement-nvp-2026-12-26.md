<!-- Source URL: https://developer.paypal.com/api/nvp-soap/create-billing-agreement-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: CreateBillingAgreement API operation (NVP)
badges:
  - type: neutral
    text: API
---

# CreateBillingAgreement API operation (NVP) (/api/nvp-soap/create-billing-agreement-nvp)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Creates a billing agreement with a PayPal account holder. Valid for reference transactions only.

## CreateBillingAgreement request message [#createbillingagreement-request-message]

### CreateBillingAgreement request fields [#createbillingagreement-request-fields]

| Field          | Description                                                                                                                                                                                                                |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `METHOD`<br /> | *(Required)* Must be `CreateBillingAgreement`.<br />                                                                                                                                                                       |
| `TOKEN`<br />  | *(Required)* The time-stamped token returned in the `SetExpressCheckout` response.<br /> > **Note:** &#x2A;*Note:** The token expires after three hours. Character length and limitations: 20 single-byte characters<br /> |

## CreateBillingAgreement API response message [#createbillingagreement-api-response-message]

### CreateBillingAgreement response fields [#createbillingagreement-response-fields]

| Field                | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `BILLINGAGREEMENTID` | Identification number of the billing agreement. When the buyer approves the billing agreement, it becomes valid and remains valid until it is canceled by the buyer.<br />                       > **Note:** &#x2A;*Note:** For [reference transactions](/archive/express-checkout/integration-guide/ECReferenceTxns), you can pass a billing agreement ID in the `ReferenceID` request field; also, a billing agreement ID is returned in the transaction response when the transaction referenced is a billing agreement.                      Character length and limitations: 19 single-byte alphanumeric characters<br /> |

## Additional information [#additional-information]

* [API error codes](/api/nvp-soap/errors/)

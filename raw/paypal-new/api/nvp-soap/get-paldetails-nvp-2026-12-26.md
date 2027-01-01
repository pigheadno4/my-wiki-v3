<!-- Source URL: https://developer.paypal.com/api/nvp-soap/get-paldetails-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: GetPalDetails API operation (NVP)
badges:
  - type: neutral
    text: API
---

# GetPalDetails API operation (NVP) (/api/nvp-soap/get-paldetails-nvp)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Gets your PayPal ID, which is the PayPal–assigned merchant account number, and other information about your account. You need the encrypted account number when working with [dynamic versions of PayPal buttons and logos](/archive/express-checkout).

## GetPalDetails request fields [#getpaldetails-request-fields]

| Field<br />    | Description<br />                           |
| -------------- | ------------------------------------------- |
| `METHOD`<br /> | *(Required)* Must be `GetPalDetails`.<br /> |

## GetPalDetails response fields [#getpaldetails-response-fields]

| Field<br />    | Description<br />                                                                               |
| -------------- | ----------------------------------------------------------------------------------------------- |
| `PAL`<br />    | The PayPal–assigned merchant account number.<br />                                              |
| `LOCALE`<br /> | A five–character locale code representing the merchant's default locale, such as `en_US`.<br /> |

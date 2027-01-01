<!-- Source URL: https://developer.paypal.com/api/nvp-soap/get-paldetails-soap.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: GetPalDetails API operation (SOAP)
badges:
  - type: neutral
    text: API
---

# GetPalDetails API operation (SOAP) (/api/nvp-soap/get-paldetails-soap)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

Gets your PayPal ID, which is the PayPal–assigned merchant account number, and other information about your account. You need the encrypted account number when working with [dynamic versions of PayPal buttons and logos](/archive/express-checkout).

## GetPalDetails request fields [#getpaldetails-request-fields]

![GetPalDetails,Request,diagram](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/GetPalDetailsRequestType1.gif)

| Field<br />    | Description<br />                           |
| -------------- | ------------------------------------------- |
| `Method`<br /> | *(Required)* Must be `GetPalDetails`.<br /> |

## GetPalDetails response fields [#getpaldetails-response-fields]

![GetPalDetails,Request,diagram](https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/GetPalDetailsResponseType2.gif)

| Field<br />    | Description<br />                                                                                                 |
| -------------- | ----------------------------------------------------------------------------------------------------------------- |
| `Pal`<br />    | `xs:string`<br /> The PayPal–assigned merchant account number.<br />                                              |
| `Locale`<br /> | `xs:string`<br /> A five–character locale code representing the merchant's default locale, such as `en_US`.<br /> |

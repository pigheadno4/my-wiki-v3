<!-- Source URL: https://developer.paypal.com/reference/guidelines/psd2-compliance.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Payment Services Directive 2 (PSD2) compliance
description: Understand PSD2 goals, PayPal's XS2A implementation, and how
  third-party providers connect to PayPal.
---

# Payment Services Directive 2 (PSD2) compliance (/reference/guidelines/psd2-compliance)



Review the Payment Services Directive 2 (PSD2) requirements and how PayPal implements them so you can connect to PayPal as a third-party provider.

PSD2 regulates online payment services and providers in Europe. PSD2 supports open banking by introducing Access to Account (XS2A). XS2A gives customers the option to use the services of third-party providers to access account information or initiate transactions on their behalf. PSD2 gives providers a regulated, open market to compete in, while providing customers more payment options and increased security.

## PSD2 goals [#psd2-goals]

The following list describes some of the goals of PSD2:

* **Defining third-party license types**: To facilitate XS2A account access, PSD2 defines two types of third-party providers (TPPs) regulated by National Competent Authorities:
  * Account Information Service Providers (AISPs): Service providers that aggregate and display the customer's online account information of one or more accounts held at one or more account servicing payment service providers (ASPSPs).
  * Payment Initiation Service Providers (PISPs): Service providers that initiate payment transactions on behalf of the customer.
* **Increasing customer security**: PSD2 includes Strong Customer Authentication (SCA), an authentication process that validates the identity of the user of a payment service or a payment transaction. For more information, see [PSD2](https://www.paypal.com/uk/webapps/mpp/psd2).
* **Increasing communication security with TPPs**: PSD2 requires TPPs to use electronic Identification, Authentication, and trust Services (eIDAS) certificates for electronic signatures and electronic seals. Qualified Trust Service Providers (QTSPs) issue the eIDAS certificates, further ensuring security.

## PayPal's XS2A implementation [#paypals-xs2a-implementation]

PayPal supports XS2A use cases for TPPs through PayPal's REST stack. TPPs use PayPal's APIs to access the same PayPal systems that power all of PayPal's merchant and consumer products.

PayPal provides interfaces and documentation for TPPs that explain XS2A use cases, such as:

* Accessing a PayPal user's account information, such as account balances and transaction history.
* Initiating payments from a PayPal user's account to another PayPal user.

**Contact us**

If you are an AISP or PISP and want to connect to PayPal, [contact us](mailto:dl-pp-TPP@paypal.com) or [register as a third-party provider with PayPal](https://www.paypal.com/partnerexp/tppLanding). After you register, PayPal verifies your TPP License Certificate, enables PayPal XS2A Scopes on your REST Client ID, and sends an email to your registered TPP email address. You can then start integrating and testing PayPal XS2A, and go live.

> **Note:** **Note**: If you are a UK-based TPP, you can programmatically register your application using [Dynamic Client Registration](/reference/guidelines/psd2-compliance/dynamic-client-registration/).

**Interface performance**

PayPal's XS2A interface uses PayPal's [REST API stack](/api) for TPP access. Review PayPal's interface performance data in the [XS2A interface performance datasheet](https://www.paypalobjects.com/devdoc/Performance-data-of-paypal-XS2A-interface.pdf).

**PayPal UK Ltd under the payment services regulations**

From November 1, 2023, PayPal UK must also publish information on the performance and availability of dedicated interfaces for third-party access. Review PayPal UK Ltd's interface performance data in the [interface performance datasheet](https://www.paypalobjects.com/ppdevdocs/versionchange.pdf).

## PSD2 glossary [#psd2-glossary]

The following table lists commonly used PSD2 terms.

| Term   | Definition                                                                                |
| ------ | ----------------------------------------------------------------------------------------- |
| API    | Application Programming Interface                                                         |
| AISP   | Account Information Service Providers                                                     |
| ASPSPs | Account Servicing Payment Service Providers                                               |
| EEA    | European Economic Area                                                                    |
| eIDAS  | Electronic Identification, Authentication and Trust Services                              |
| EU     | European Union                                                                            |
| NCA    | National Competent Authority                                                              |
| PISP   | Payment Initiation Service Providers                                                      |
| PSD2   | Payment Services Directive 2                                                              |
| QTSPs  | Qualified Trust Service Providers                                                         |
| RTS    | Regulatory Technical Standards on Strong Consumer Authentication and Secure Communication |
| SCA    | [Strong Customer Authentication](/platforms/checkout/advanced/customize/3d-secure/api)    |
| TPPs   | Third-Party Providers                                                                     |
| XS2A   | Access to Account                                                                         |

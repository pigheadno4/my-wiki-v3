<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/3d-secure-overview.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: 3D Secure for Payflow
---

# 3D Secure for Payflow (/api/nvp-soap/payflow/3d-secure-overview)



3D Secure, also known as a payer authentication, is a security protocol created by Visa and Mastercard to help prevent online credit and debit card fraud. Payer authentication is based on the following three-domain (3-D) model:

* **The issuer domain**— (Card Issuers and Cardholders): Card issuers enroll and activate cardholder accounts to participate in the payer authentication programs. The card issuer is responsible for authenticating the cardholder during the checkout process.

* **The acquirer domain**— (Acquirers and Merchants): Merchants communicate with Payflow to initiate the authentication process. Once authentication is completed, the authentication data is appended to the financial transaction sent to the gateway or processor.

* **The interoperability domain**— (Allows the Issuer Domain to interoperate with the Acquirer Domain): Payflow communicates with the various directory servers to facilitate communication between cardholder and issuer. Once the cardholder is redirected to the card issuer's authentication site, the cardholder is prompted for authentication credentials.

Payflow supports the following 3D Secure protocols:

* Visa Secure

* Mastercard SecureCode

* American Express SafeKey

* Discover ProtectBuy, which includes JCB cards

## 3D Secure authentication options with Payflow [#3d-secure-authentication-options-with-payflow]

Using Payflow, you can authenticate cardholders with the 3D Secure protocol using a [3rd-Party Merchant Plug-in (MPI)](/api/nvp-soap/payflow/3d-secure-mpi/)— Requires you to collect authentication data using an MPI and passing that information to Payflow.

> **Note:** **Tip:** [3D Secure 2](https://3dsecure2.com/) (3DS2) and payment services directive 2 (PSD2) customer verification support include 3-D Secure and the following:
>
> * [Card on file](/api/nvp-soap/payflow/integration-guide/card-on-file/) (CoF)
>
> * [Strong customer authentication (SCA)](/api/nvp-soap/payflow/sca-exemptions/)

> **Note:** **Important:** The Payflow Buyer Authentication Service is deprecated and access is no longer available as of October 14, 2022.

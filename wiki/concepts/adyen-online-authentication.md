---
title: "Adyen Online Payment Authentication"
type: concept
category: technology
tags: [adyen, online-authentication]
---

## Definition

For online card payments, Adyen combines risk assessment and authentication tools to limit unnecessary challenges and support strong customer authentication (SCA). Successful authentication can shift liability from you to the issuer. The wiki flags a difference between the December 27 overview’s categorical statement for successful required SCA or identity verification and the more specific Google SPA and scheme passkey guides. Even in a challenge flow, the scheme can downgrade the shift during authorization. The final outcome is determined afterward. [[source-adyen-docs-online-payments-authentication-google-secure-payment-authentication]] [[source-adyen-docs-online-payments-authentication-scheme-passkeys]] [[source-adyen-docs-online-payments-authentication]]

**Google Secure Payment Authentication.** Google SPA avoids a redirect to the issuer, but the shopper still visits the Google web front end and returns. Use a redirect 3D Secure 2 integration. Opening the redirect URL in an iFrame is unsupported. [[source-adyen-docs-online-payments-authentication-google-secure-payment-authentication]]

> [!warning] Contradiction
> **Scheme passkey pilot.** The wiki finds that the opening of the December 27 guide overstates passkey reuse and liability shift. When the same shopper returns with the same device and saved card, Adyen can still select another method. If Adyen selects the passkey flow, the shopper can authenticate using a device PIN or registered biometrics. The card scheme can downgrade liability shift during authorization. [[source-adyen-docs-online-payments-authentication-scheme-passkeys]]

## Sources

- [[source-adyen-docs-online-payments-authentication]] — 2026-12-27 · Adyen’s guide explains risk-based challenge decisions and automatic authentication method selection for online card payments.
- [[source-adyen-docs-online-payments-authentication-google-secure-payment-authentication]] — 2026-12-27 · Adyen’s guide covers Google SPA biometric authentication for eligible online card payments on Android in the UK and Poland.
- [[source-adyen-docs-online-payments-authentication-scheme-passkeys]] — 2026-12-27 · Adyen’s guide covers its UK and EEA scheme passkey pilot for authenticating online Mastercard network-tokenized payments.

## Related

- [[adyen]]

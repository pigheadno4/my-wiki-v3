---
title: "Adyen · Scheme passkeys"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/authentication/scheme-passkeys"
raw_files:
  - "adyen/docs/online-payments/authentication/scheme-passkeys/2026-12-27.md"
tags: [adyen, online-authentication, docs]
---

## Overview

Adyen’s scheme passkey pilot lets returning shoppers authenticate online card payments using a device PIN or registered biometrics. This form of Strong Customer Authentication (SCA) can avoid another issuer challenge when the shopper returns with the same device and saved card and Adyen selects the passkey flow (lines 17–26, 70, 76–86).

## Key takeaways

The December 27 guide limits the pilot to selected merchants. Reach out to your Adyen contact to request inclusion. To test the shopper experience in TEST, you must contact your account manager (lines 19–20, 47).

Use Adyen for both authentication and authorization. Support redirect 3D Secure 2 without opening the redirect URL in an iFrame. For Sessions, set authenticationData.threeDSRequestData.nativeThreeDS to disabled in POST /sessions. For Advanced flow, implement redirect 3D Secure 2 and send the applicable 3D Secure 2 parameters in POST /payments. Add the payment methods you want to accept in your Customer Area (lines 34–45).

The guide lists the UK and EEA as supported regions. It covers Mastercard network-tokenized transactions and requires the integration to support network tokenization. Supported flows include payments with shopperInteraction set to Ecommerce and recurring customer-initiated transactions. Recurring merchant-initiated transactions are excluded, including those with recurringProcessingModel set to Subscription or UnscheduledCardOnFile (lines 38–39, 92, 100–102).

All operating systems are listed, but the device must support WebAuthn. The listed browser minimums are Chrome 67, Firefox 60, Safari 13 and Edge 18 (lines 96–99).

On the first purchase, the shopper enters card details and you submit a payment request through the redirect integration. When the Authentication Engine requires a challenge, the shopper must successfully complete the issuer’s 3D Secure 2 challenge before Adyen offers passkey creation. The shopper registers biometric data, the passkey is saved on their device and Adyen continues the payment flow (lines 26, 55–72).

On a subsequent purchase with the same device and card, you still use the redirect integration. When a challenge is required, the shopper is offered the registered passkey only if the Authentication Engine considers that method eligible and optimal. You cannot force selection. Otherwise Adyen chooses another method, such as 3D Secure 2. Successful authentication lets Adyen continue the payment flow (lines 35, 76–88).

Successful scheme passkey authentication can shift liability from your company to the issuer. For transactions authenticated with 3D Secure 2, the Electronic Commerce Indicator reflects authentication status and indicates whether liability can shift. The card scheme can downgrade the shift during authorization. The outcome is final only after authorization, and shoppers can still raise disputes or chargebacks (lines 104–112).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 guide. The opening description implies passkey use for every future saved-card purchase and a liability shift on successful authentication (lines 26–28). The detailed instructions qualify both claims. Adyen can select another authentication method even for a returning shopper, and the card scheme can downgrade liability shift during authorization (lines 35, 76–88, 106–112).

## Related

- [[adyen]] · [[adyen-online-authentication]]

## Raw Sources

- [[raw/adyen/docs/online-payments/authentication/scheme-passkeys/2026-12-27|December 27, 2026 snapshot]]

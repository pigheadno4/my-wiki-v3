---
title: "Adyen · Google Secure Payment Authentication (Google SPA)"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/authentication/google-secure-payment-authentication"
raw_files:
  - "adyen/docs/online-payments/authentication/google-secure-payment-authentication/2026-12-27.md"
tags: [adyen, online-authentication, docs]
---

## Overview

Adyen’s Google Secure Payment Authentication (Google SPA) guide describes how shoppers can authenticate online card payments with device biometrics through the Google web front end. Google SPA supports Strong Customer Authentication (SCA), including PSD2 requirements, and avoids redirecting the shopper to the card issuer for 3D Secure authentication (lines 24–26).

## Key takeaways

The December 27 guide limits access to a specific group of merchants. Contact your Adyen contact to request inclusion. You must use Adyen for both authentication and authorization, support redirect 3D Secure 2 and add the payment methods you want to accept in your Customer Area. Opening the redirect URL in an iFrame is unsupported, and you cannot test the Google SPA shopper experience in TEST (lines 19–20, 32–43).

For Sessions, 3D Secure 2 support is built in, but you must set authenticationData.threeDSRequestData.nativeThreeDS to disabled in POST /sessions. For Advanced flow, implement redirect 3D Secure 2 and send the applicable 3D Secure 2 parameters for your integration in POST /payments (lines 38–41, 47–50).

The guide lists the UK and Poland, Android with Chrome, Microsoft Edge, Brave or Samsung Internet, and Mastercard or Visa Funding Primary Account Number (FPAN) transactions with the shopper’s card tokenized in Google Wallet. Supported flows include payments with shopperInteraction set to Ecommerce and recurring customer-initiated transactions. Recurring merchant-initiated transactions are excluded, including subscriptions and unscheduled card-on-file payments with recurringProcessingModel set to Subscription or UnscheduledCardOnFile (lines 36, 61–71).

The Authentication Engine determines whether a challenge is required and selects Google SPA only when it considers it optimal. You cannot force selection. If Google SPA is ineligible or another method is preferable, Adyen chooses another method such as 3D Secure 2. If Google SPA authentication fails, Adyen falls back to 3D Secure 2 (lines 34, 52–55).

After the shopper clicks Pay on your website, Adyen redirects them to the Google web front end for biometric verification and then back to your website. Adyen continues the payment flow after successful authentication (lines 57, 75–85).

Successful Google SPA authentication can shift liability from your company to the issuer under the same fraud protection rules as Google Pay DPAN transactions. For 3D Secure 2 transactions, the Electronic Commerce Indicator (ECI) indicates authentication status and whether liability can shift. The final outcome is determined after authorization because the card scheme can downgrade liability shift during authorization. Shoppers can still raise disputes or chargebacks (lines 89–95).

> [!info] Scope and limitations
> The December 27 guide describes an issuer redirect being avoided, while its shopper flow explicitly includes redirects to the Google web front end and back. Google SPA still requires a redirect 3D Secure 2 integration, and opening the redirect URL in an iFrame is unsupported (lines 26, 33, 38–41, 77–85).

## Related

- [[adyen]] · [[adyen-online-authentication]]

## Raw Sources

- [[raw/adyen/docs/online-payments/authentication/google-secure-payment-authentication/2026-12-27|December 27, 2026 snapshot]]

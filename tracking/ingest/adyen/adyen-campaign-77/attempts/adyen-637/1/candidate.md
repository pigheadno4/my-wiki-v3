---
title: "Adyen · Authentication"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/authentication"
raw_files:
  - "adyen/docs/online-payments/authentication/2026-12-27.md"
tags: [adyen, online-authentication, docs]
---

## Overview

Adyen’s guide explains how to integrate shopper authentication into online card payments and combine Dynamic 3D Secure, risk-based authentication, the Authentication Engine and Adyen Uplift to reduce unnecessary checkout challenges while supporting strong customer authentication (SCA).

## Key takeaways

SCA requires shoppers to verify their identity for card-not-present transactions. The guide identifies mandates in the EEA under PSD2 and in the UK under the Payment Services Regulations 2017. Issuers can still use authentication data to assess risk in markets without a mandate (lines 19–23).

You need an online payments integration. To use the Authentication Engine, support redirect 3D Secure 2 and add the payment methods you want to accept in your Customer Area. Sessions has built-in 3D Secure 2 support, but you must set `nativeThreeDS` to `disabled` in POST `/sessions`. For Advanced flow, implement redirect 3D Secure 2 and send the applicable 3D Secure 2 parameters for your integration type in POST `/payments` (lines 39, 44–49, 55–58).

To use the optimized flow, omit `authenticationData.attemptAuthentication`, `threeDS2RequestData.threeDSRequestorChallengeInd`, `scaExemption` and `threeDSVersion` from the payment request. They override Adyen’s authentication decisions and limit optimization (lines 40–43).

Adyen uses Dynamic 3D Secure and risk-based authentication to assess whether issuer requirements call for a challenge. With Protect premium, real-time risk signals, machine learning rules and your custom risk rules inform the assessment. In the combined flow, low-risk transactions follow a PSD2 exemption, frictionless 3D Secure 2 or 3D Secure 2 data-only flow. In the data-only flow, you share shopper data directly with the scheme, which handles authentication. High-risk transactions require the shopper to complete an SCA challenge. Very-high-risk transactions are declined outright. Adyen Uplift analyzes transactions and recommends improvements (lines 29–33, 60–70).

When SCA or identity verification is required, the Authentication Engine automatically selects a method based on the shopper’s browser, payment method and other eligibility criteria. The guide lists Google Secure Payment Authentication for Chrome / Android, scheme passkeys for web / mobile redirect and 3D Secure 2 for web, iOS and Android. Scheme passkeys use one-time 3D Secure 2 registration followed by device biometrics at subsequent checkouts. The guide describes payment authorization after the shopper successfully completes the challenge (lines 74–82).

> [!info] Scope and limitations
> The introduction says successful authentication can shift liability from you to the issuer, while the Authentication Engine section describes a shift after successful authentication when SCA or identity verification is required. The wiki reads the latter statement in that narrower context. The guide does not establish an unconditional liability shift for every online card payment (lines 19, 74).

## Related

- [[adyen]] · [[adyen-online-authentication]]

## Raw Sources

- [[raw/adyen/docs/online-payments/authentication/2026-12-27|December 27, 2026 snapshot]]

---
title: "Stripe Issuing cardholder authentication with 3D Secure"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/3d-secure"
raw_files:
  - "stripe-issuing-3d-secure-2026-11-07.md"
tags: [stripe, issuing, 3d-secure, authentication, sca]
---

## Overview

This November 2026 [[stripe|Stripe]] Issuing guide describes merchant-triggered 3D Secure (3DS) for online card-not-present transactions and the cardholder challenge on enrolled Issuing cards. It says fraud liability usually shifts to the issuer when a merchant triggers 3DS, including for cards without enrollment. That liability statement concerns the trigger rather than proof of a completed challenge. The guide separately says acquirer-claimed exemptions that Stripe honors leave loss liability with the acquirer (raw lines 9–27 and 85–95). See [[stripe-3d-secure#When 3DS Triggers|merchant-side 3DS]] and [[stripe-issuing#Cardholders and cards|Stripe Issuing]].

## Enrollment and authentication

US enrollment is optional and requested through Stripe Support. It covers active cards and future cards for cardholders with phone or email on file. Removing the contact information that makes a cardholder reachable unenrolls the card, and updating contact details automatically re-enrolls it. UK/EU cards enroll by default and require a valid cardholder phone. UK/EU OTP uses SMS and the guide describes an additional transaction-recognition question. In the US, a phone number takes precedence over email when both are on file (raw lines 29–55).

English is the default. Set ordered `preferred_locales` using the supported list in the guide. Stripe also describes support-enabled native iOS and Android authentication in the US. Three consecutive incomplete attempts within an unspecified short period disable 3DS on the cardholder's cards for 60 minutes (raw lines 60–83). See [[source-stripe-api-issuing-cardholders-object#Contact, locale and cardholder type|Cardholder contact and locale schema]].

## Exemptions, verification and testing

The dated Issuing guide allows Stripe to consider US-only transaction risk analysis or low-value payments below 30 GBP/EUR or converted equivalent. It says the low-value exemption stops after five uses since successful authentication or after the previous exempted total exceeds 100 GBP or EUR. The separate [[stripe-3d-secure#SCA Exemptions (EEA / Switzerland / UK)|merchant-side guidance]] lists UK limits of 25 GBP and 85 GBP alongside EUR 30 and 100. The UK difference remains unresolved across the two scopes. UK/EU virtual-only programs can ask Stripe about a possible Secure Corporate Payment exemption (raw lines 85–132).

In an Issuing Authorization, `verification_data.three_d_secure` is null when 3DS was not attempted. An applied exemption instead reports `authentication_exemption` with its claimant and also leaves `three_d_secure` null. The two fields cannot both hold a result. Stripe automatically denies authorizations after failed authentication. The guide distinguishes `attempt_acknowledged`, `authenticated` and `required` outcomes. Successful authentication is an input to the subsequent decision and does not establish authorization approval (raw lines 134–148).

The Issuing guide's Checkout Session test flow is live-mode only. It documents `request_three_d_secure=challenge` or `any` and explicitly says a challenge is not guaranteed. Keep this separate from merchant-side sandbox test guidance (raw lines 150–191).

## Raw Sources

- [[raw/stripe-issuing-3d-secure-2026-11-07|November 7, 2026 capture]]

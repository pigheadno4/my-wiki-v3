---
title: "Stripe Issuing — Issuer-app authentication"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/issuer-app-authentications"
raw_files:
  - "stripe-issuing-controls-issuer-app-authentications-2026-11-07.md"
tags: [stripe, issuing, 3ds, authentication, sca]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes a custom issuer-operated application flow for an online 3D Secure challenge. It limits issuer-app authentication to eligible US Issuing users and says enrollment might be required. Stripe's default flow uses an email or phone OTP or asks the cardholder to identify a past transaction. In this custom flow the app performs the challenge and successful Authentication reaches the ordinary Issuing authorization stage. See [[stripe-issuing#Authorizations and transactions]], the [[source-stripe-issuing-3d-secure|Issuing 3DS guide]], and the separate [[stripe-3d-secure#Definition|merchant-side 3DS routes]] (raw lines 9–18, 20–33).

## App challenge and Authentication decision

1. Stripe sends `issuing_authentication.requires_api_approval` when it receives the challenge request and awaits an Authentication decision. The issuer’s app notifies the cardholder (raw lines 20–25).
2. Retrieve the Authentication by the webhook’s `data.object.id`, or list authentications for the card with `status=requires_api_approval`. The list route is the guide’s recovery path for missed notifications (raw lines 26–28).
3. The cardholder reviews the transaction details and completes the challenge directly in the app. The application must perform two-factor SCA with factors from different domains, and the guide prohibits approval on the cardholder’s behalf. The backend calls the Authentication Approve or Decline endpoint based on the challenge outcome. Approve sets `approved` and permits the subsequent authorization flow. Decline sets `failed` and ends this path before authorization (raw lines 29–39).
4. The guide suggests displaying `merchant_amount`, `merchant_currency`, and `merchant_data`. The Authentication amount is provisional, can change by authorization, and has no direct effect on account transaction volume or balance (raw lines 41–61).

## Failed and canceled outcomes

The guide says `status_reason=rejected` identifies a failure from the Decline API. Cardholder cancellation or abandonment yields `status=failed` with `status_reason=canceled`. The cancellation sentence names the webhook `issuing_authentication.updated`, and its link points to the `issuing_authentication.requires_api_approval` fragment. The capture leaves that link mismatch unresolved (raw lines 63–72).

## Raw Sources

- [[raw/stripe-issuing-controls-issuer-app-authentications-2026-11-07|November 7, 2026 capture]]

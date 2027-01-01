---
title: "Adyen Revolut Pay overview"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/revolutpay"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/revolutpay/2026-12-27.md"
  - "adyen/docs/payment-methods/revolutpay/2026-09-15.md"
tags: [adyen, revolut-pay, wallet, pilot, closed-beta, authentication]
---

## Overview

The 2026-12-27 guide describes Revolut Pay as a digital wallet for payments from a shopper’s Revolut account. It classifies the payment flow as Redirect. Revolut Pay remains a closed-beta pilot. Merchants can email Adyen to request access. Adyen will contact eligible applicants to discuss next steps. A request does not establish approval or account enablement (lines 23–25, 32–38).

## Key takeaways

On mobile, shoppers are redirected to the Revolut app. If the app is absent, they can sign in and check out in a browser. On desktop or laptop, a new tab offers QR code, email, SMS or passkey sign-in and payment through the app or browser. Sign-in alone does not confirm payment (2026-12-27, lines 27–30).

The table marks recurring payments, refunds, partial and multiple partial refunds, separate and partial captures, and chargebacks as supported. Multiple partial captures are marked unsupported with an unexplained “See note.” The country and currency labels are International and Multiple, without individual lists (lines 32–34).

The guide links pre-built UI options for Web, iOS and Android and an API-only option for building a custom UI on those platforms (lines 40–64).

> [!warning] Contradiction
> Conflict. The 2026-09-15 table classified the flow as Direct and marked recurring payments and multiple partial refunds unsupported (lines 32–34). The 2026-12-27 table classifies it as Redirect and marks both features supported (lines 32–34). Both tables mark multiple partial captures unsupported with an unexplained “See note” and retain the other feature marks. The shopper handoffs and conditional closed-beta access remain unchanged (both captures, lines 23–30 and 36–38). The 2026-09-15 integration section listed only API only (lines 40–46). The 2026-12-27 section retains that custom UI route and adds pre-built Web, iOS and Android routes (lines 40–64). These documentation changes establish neither a rollout date nor merchant eligibility.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen overview presents Revolut Pay as a Revolut-account digital wallet and explicitly labels it a **pilot-phase, closed-beta** offering with an eligibility-based access request. It describes mobile and desktop shopper sign-in/checkout paths, a capability table, and an API-only child route. The captured page does not prove present availability, merchant eligibility, beta approval or a completed payment. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Access gate:** the page says Revolut Pay is in a pilot phase and still a closed beta. It invites a request for access and says Adyen will discuss next steps **if eligible**. The historical invitation is not evidence that any account is enabled or that the pilot terms remain current. (raw lines 23, 36–38)
- **Shopper paths:** the page describes payment directly from a Revolut account with an authentication flow. On mobile it says the shopper is redirected to the Revolut app, with browser sign-in/checkout if the app is absent. On desktop/laptop it says a new tab offers QR, email, SMS or passkey sign-in, followed by app or browser payment channels. The table separately labels the payment flow **Direct**; that label does not erase the described app/new-tab handoff or specify Checkout API action handling. Neither sign-in nor app redirection proves authorization or settlement. (raw lines 25–34)
- **Capability snapshot:** the table labels wallet, **International** countries and **Multiple** currencies without enumerating supported jurisdictions or currencies. It marks recurring unavailable, refunds/partial refunds and separate/partial captures available, multiple partial refunds and multiple partial captures unavailable, and chargebacks available. The two multiple-partial x marks say “See note,” but no explanatory note appears on this captured page; use a more specific authority before acting on limits. These marks do not prove merchant-specific eligibility or actual transaction behavior. (raw lines 32–38)
- **Implementation route:** this overview links an **API-only** child guide for building a website/iOS/Android UI. It gives no request fields, API/SDK version, return URL, webhook outcome, capture procedure or refund execution here. (raw lines 40–53)

### Detail locators · 2026-09-15

- Pilot/closed-beta identity and eligibility request: pinned raw lines 15–25 and 36–38.
- Mobile and desktop shopper paths and Direct-flow table label: pinned raw lines 25–34.
- Country/currency labels and feature marks, including unresolved “See note”: pinned raw lines 32–34.
- API-only platform route and general navigation: pinned raw lines 40–53.

### Related · 2026-09-15

- [[adyen-online-payments]] — main provider payment-method context
- [[adyen]] — provider

## Raw Sources

- [[raw/adyen/docs/payment-methods/revolutpay/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/revolutpay/2026-09-15|Revolut Pay overview, 2026-09-15]]

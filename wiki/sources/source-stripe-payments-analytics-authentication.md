---
title: "Stripe — Authentication analytics"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/analytics/authentication"
raw_files:
  - "stripe-payments-analytics-authentication-2026-11-07.md"
tags: [stripe, payments-analytics]
---

## Overview

The November 7, 2026 guide explains how to use the Dashboard’s Authentication page after setting up 3D Secure (3DS) for card payments. It defines authentication and challenge rates, distinguishes raw attempts from final payment outcomes, and explains how to interpret request reasons, authentication outcomes and Strong Customer Authentication (SCA) exemptions.

## Key takeaways and detail locators

- **Configure your data set** — Filters apply to all metrics, charts and tables. Metrics and charts exclude 3DS requests during card validation, digital wallet payments and Data Only authentication requests. Data Only does not lead to a 3DS challenge or liability shift.
- **Specify currency** and **Download authentication data** — Without a currency filter, the Dashboard displays all payments in the default settlement currency. Selecting a currency restricts the data to payments made in that currency. Chart CSV downloads reflect the selected filters and default to settlement currency.
- **Specify data as Raw or Deduplicated** — `Raw` is the default and includes retries. Raw rate calculations exclude invalid API requests. `Deduplicated` retains only the final outcome of attempts belonging to the same payment.
- **Specify Connect** — Platforms can include or exclude connected account data. Stripe aggregates direct charge activity across connected accounts. Platforms must enable Platform controls to see Standard account data.
- **Key metrics** — Authentication rate measures payments with a 3DS attempt against all payments. Authentication success rate measures successful 3DS completions against all 3DS attempts. Challenge rate measures payments where the customer received a challenge against all 3DS attempts. Challenge success rate measures successful challenges against payments that both required and received a challenge.
- **3D Secure authentication outcomes** — Frictionless success includes payments successfully exempted through 3DS. Challenge success requires additional customer input. A failed challenge can reflect abandonment or bank rejection. `3DS unavailable` indicates lack of bank support or an issuer error. `3DS not actioned` means the customer never entered the flow or the integration failed to act on the attempt.
- **3D Secure authentication request reasons** — The chart distinguishes manual API requests, matching Radar rules, Stripe requests for regulatory or optimization reasons, and bank requests through the `authentication_required` soft decline. Radar is the default way to request 3DS dynamically. Stripe’s SCA rules run automatically even when the integration requests 3DS manually.
- **Strong Customer Authentication** — The guide describes SCA requirements for customer-initiated online payments in Europe and the UK. It states that the chart is visible only to businesses based in Europe. The chart counts SCA exemptions as in scope and excludes out-of-scope payments such as merchant-initiated payments, as well as digital wallet payments.
- **Strong Customer Authentication** — Stripe may request exemptions for qualifying in-scope payments. It will not attempt to request an exemption when the integration explicitly requests 3DS through the API. Exempted payments receive no liability shift.

## Related

- [[stripe]]
- [[stripe-payments-analytics]]

## Raw Sources

- [[raw/stripe-payments-analytics-authentication-2026-11-07|payments/analytics/authentication · 2026-11-07]]

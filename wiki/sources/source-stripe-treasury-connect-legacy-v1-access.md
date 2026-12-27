---
title: "Stripe — Get started with API access to Treasury for platforms (legacy v1)"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/access"
raw_files:
  - "stripe-treasury-connect-legacy-v1-access-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described sandbox access, testing and separate live approval for legacy v1 Treasury for platforms and Issuing. It warned against building a new v1 integration because v1 lacked many features introduced in v2 (L9–L11).

## Key takeaways and detail locators

- Treasury for platforms was limited to the United States, and platforms could offer its features only to connected accounts (L13–L15, L23–L25).
- Platform onboarding required an account administrator. The guide directed administrators to create and switch to a sandbox, then activate Issuing and Treasury for platforms in the Dashboard (L27–L32).
- The access overview named `issuing` and `treasury` as connected-account capabilities. The Treasury-only instructions used `card_issuing` for Issuing and directed platforms to request `treasury` without `card_issuing`. Activation allowed independent capability requests (L21, L46–L48).
- Creating financial accounts and cards linked to them required the API or sample app. After creation, the Dashboard supported viewing activity, copying routing and account numbers, moving funds from the platform financial account balance into the financial account and making test card authorizations (L38–L44).
- To verify sandbox access, the guide directed users to **Connect** > **Stripe Treasury** in the Dashboard. An inaccessible Treasury page indicated that access had not been enabled (L50–L52).
- Sandbox activation enabled basic testing. Live configuration required approval for a supported business use case through sales. The sandbox retained existing test financial accounts and cards. Stripe advised speaking to sales before building a full API integration because functionality could change (L54–L60).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-access-2026-11-07|treasury/connect/legacy/v1/access · 2026-11-07]]

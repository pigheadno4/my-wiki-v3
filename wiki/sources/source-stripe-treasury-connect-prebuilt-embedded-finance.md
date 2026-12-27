---
title: "Stripe — Prebuilt embedded finance"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/prebuilt-embedded-finance"
raw_files:
  - "stripe-treasury-connect-prebuilt-embedded-finance-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described a US private preview combining Treasury and Issuing for Connect platforms. Its embeddable components offered branded financial accounts, transaction history, bill payments, recipient management and card issuing. Platforms could request preview access through a waitlist (L5–L11, L25–L59, L416–L428).

## Key takeaways and detail locators

- The guide required a Connect platform using Accounts v2 and API version `2026-06-24.preview` or later. A platform could specify a v1 Account in a v2 endpoint to enable Treasury for platforms (L13–L17).
- Sandbox secret keys worked with the documented APIs. Live requests from the platform and connected accounts required a restricted API key with Money Management Financial Accounts read access and Payout Methods and Outbound Payments write access. Full-access secret keys did not work in live mode (L19–L23).
- Shared features such as `send_money` had to use the same setting across all components rendered in one Account Session. The component table required `money_manager` capabilities for financial accounts, a `payments` financial account for transaction history, and both `money_manager` and `card_creator` capabilities for the Issuing card list. Bills required a `storage` financial account and `money_manager` capabilities. Recipients required a `payments` financial account and `money_manager` capabilities (L25–L59).
- The demos differed from live components and showed less functionality. The guide said connected accounts without Stripe Dashboard access required no user authentication in production (L61–L75).
- Platforms had to choose the card program Stripe enabled for them. The account creation examples used `2026-10-28.preview` and illustrated a Celtic Bank spend card or a Cross River Bank prepaid card (L90–L103, L151–L178, L225–L238).

> [!warning] Contradiction
> The Issuing card list prerequisites required active `money_manager` capabilities before requesting `card_creator` capabilities (L47–L52). The setup instructions and both account creation examples requested the two configurations’ capabilities together (L90–L105, L151–L164, L166–L179, L225–L238). The guide did not resolve the request order.

- Stripe returned verification requirements after capability requests. Platforms had to collect the requested information from connected accounts and could use embedded onboarding with `collectionOptions.only` to limit collection to those requirements (L77–L88, L240–L263).
- The server created an AccountSession with the desired components and features. The example used `/v1/account_sessions` with `2026-10-28.preview` and `embedded_connect_beta=v2`. The front end initialized ConnectJS with a publishable key, the session client secret and appearance settings (L265–L295, L321–L351).
- Unmet component requirements produced an HTTP `400` during session creation. The guide directed servers to handle errors before returning the client secret, add missing account configurations or request missing capabilities, and contact support for a missing v2 `payments` financial account because it indicated a provisioning issue (L297–L307).
- For a missing `send_money` capability, the error table listed `outbound_payments.bank_accounts` or `outbound_payments.cards`, or both (L305). The account examples instead requested `outbound_payments.bank_accounts` and `outbound_payments.financial_accounts` (L123–L130, L197–L204).
- Platforms could render each finance component only after its required capabilities became active. They could show the standard balances component while capabilities were absent or onboarding was underway. The onboarding exit handler checked activation before updating which components to render. A financial account modal could trigger its exit handler on completion or exit (L353–L383, L385–L414).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-prebuilt-embedded-finance-2026-11-07|treasury/connect/prebuilt-embedded-finance · 2026-11-07]]

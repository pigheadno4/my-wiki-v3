---
title: "Stripe — Enable financial account-funded Issuing"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/onboard-with-card-creator"
raw_files:
  - "stripe-treasury-connect-onboard-with-card-creator-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 US guide described how Connect platforms using Accounts v2 could onboard connected accounts for Treasury for platforms and Issuing, then create cards funded by a financial account balance through embedded components or the Issuing API. It covered sandbox development with private preview access (L5–L19, L362–L390).

## Key takeaways and detail locators

- The guide required API version `2026-06-24.preview` or later and access to the Prebuilt Embedded Finance private preview. It instructed platforms to begin in a sandbox with access to both Treasury for platforms and Issuing and use that sandbox’s test API keys for every request (L11–L19).
- Connected accounts needed both `money_manager` and `card_creator` configurations and active capabilities to use the components. Platforms generally requested `money_manager` before or alongside `card_creator`. For `issuing_cards_list`, they had to wait for `money_manager` capabilities to become active before requesting `card_creator` (L21–L23).
- Platforms created or updated the Accounts v2 connected account using the program Stripe had enabled for them. The Celtic Bank spend card and Cross River Bank prepaid card examples both set `dashboard` to `none`, default currency to USD and the fee and loss collectors to `application` (L35–L45, L116–L145, L216–L237).
- Platforms had to collect the information Stripe returned for verification. The embedded example enabled onboarding through `/v1/account_sessions` and limited collection with `collectionOptions.only`. Custom onboarding checked `requirements.entries` and supplied missing information through Accounts v2 (L25–L33, L241–L302). Platforms also had to record the connected account’s acceptance of the required Issuing agreements in `identity.attestations.terms_of_service.card_creator` (L304–L338).
- The guide identified webhooks for monitoring both configurations. On retrieving the Accounts v2 account, platforms were to verify active inbound USD business storage, bank account received credits and the selected card program, along with an empty `requirements.entries` (L239, L340–L360).
- After capability activation, the embedded flow used a v1 Account Session with `card_management` for `financial_accounts` or `issuing_cards_list`. The example specified `2026-06-24.preview` with `embedded_connect_beta=v2`. After the connected account created a card, the platform was to confirm that the issued card showed the financial account as its funding source (L362–L384).
- The custom flow used the connected account ID in `Stripe-Context` for v1 Issuing requests. It created a cardholder, then a virtual card with `financial_account_v2` set to the financial account ID. The example used USD. The guide mentioned financial account creation without detailing that procedure (L9, L386–L421).
- Card activation was a separate step. Omitting card status defaulted the card to `inactive`, and the platform had to activate it before the connected account could authorize spending (L423–L430).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-onboard-with-card-creator-2026-11-07|treasury/connect/onboard-with-card-creator · 2026-11-07]]

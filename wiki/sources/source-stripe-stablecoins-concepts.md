---
title: "Stripe — Key stablecoin concepts"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stablecoins/concepts"
raw_files:
  - "stripe-stablecoins-concepts-2026-11-07.md"
tags: [stripe, stablecoins]
---

## Overview

The November 7, 2026 guide explained stablecoin workflows, asset and network compatibility, wallet custody and issuer responsibilities. It described both prebuilt Stripe workflows and individual capabilities that businesses could combine with existing infrastructure.

## Key takeaways and detail locators

- Common uses included storing, spending, moving, converting and accepting stablecoins, earning on eligible stablecoin balances and issuing a custom stablecoin (L11–21).
- Stablecoins tracking the same currency could differ in issuer, reserves, availability and network support. The guide advised verifying support for both the asset and the network before sending funds (L27–33).
- An external wallet was an onchain destination outside Stripe. An embedded wallet was integrated into an application and could use either custody model. A licensed provider controlled a custodial wallet. With a non-custodial wallet, the end user or business controlled the credentials, and the provider could not move assets without the owner’s authorization (L34–45).
- An onramp converted fiat into crypto or stablecoins. An offramp converted crypto into fiat or delivered its value through a traditional financial account (L46–47).
- Stablecoin issuers defined minting, redemption, reserve management and circulation. The guide distinguished this role from card issuance, often called Issuing (L48–50).
- The guide described Bridge for transfers, conversions and custom stablecoin issuance, and Privy for in-app wallets. Link let eligible recipients receive, manage and use funds without first supplying an external crypto wallet. Businesses could adopt capabilities individually (L52–57, L64).

## Related

- [[stripe]]
- [[stripe-stablecoins]]

## Raw Sources

- [[raw/stripe-stablecoins-concepts-2026-11-07|stablecoins/concepts · 2026-11-07]]

---
title: "Stripe — Treasury"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury"
raw_files:
  - "stripe-treasury-2026-11-07.md"
tags: [stripe, treasury]
---

## Overview

The November 7, 2026 overview described how eligible businesses could use financial accounts to receive settled Stripe earnings and hold, spend, convert or send their own funds. It directed platforms offering Treasury to connected accounts to a separate guide (L9–L15).

## Key takeaways and detail locators

- Financial accounts supported physical and virtual cards, currency conversion and international outbound payments through Global Payouts. Stripe listed no monthly fees or minimum balance requirements to open or maintain an account. Eligible businesses could access accounts through the Dashboard or its iOS and Android app (L11–L15).
- In the US, a checking account used a demand deposit account (DDA) with the business as the bank’s account holder of record. A business account used a for-benefit-of (FBO) arrangement under which Stripe tracked and reconciled the business’s share of funds held at the bank. Both supported the same Treasury features (L20–L36).
- Dashboard labels alone established neither legal rights nor insurance eligibility. The guide directed businesses to review their Dashboard agreements and disclosures for the bank, legal account holder and terms governing access to funds (L20, L38).
- Treasury was in public preview in the US and UK and private preview in Australia, where businesses could request access by entering their email address. DDA-backed checking accounts were US-only. Account structures elsewhere could differ (L42–L59).
- Fiat balance examples included USD, EUR and GBP. Eligible financial accounts could hold OUSD or USDC and use stablecoins to receive, store, convert and send funds in markets without fiat Treasury. Stablecoin balances were in public preview in the US and private preview in other eligible countries (L13, L63–L65).
- In the US, USD held in a checking account could qualify for ordinary FDIC deposit insurance because the business held the account directly. USD held in an FBO business account could qualify for pass-through insurance only where FDIC rules permitted it (L67–L73, L80).
- Pass-through eligibility excluded primary accounts, accounts with a v1 `Balance` whose `type` was null, accounts with a v2 `FinancialAccount` whose `type` was `payments`, and accounts marked ineligible for pass-through insurance in the Dashboard (L73–L78).
- The FDIC limit was 250,000 USD per depositor per financial institution for deposits in the same ownership category. Coverage protected only against failure of an FDIC-insured depository institution. Stripe was neither a bank nor an FDIC-insured depository institution. Fifth Third Bank, National Association, Member FDIC, exclusively provided checking accounts and held funds eligible for pass-through insurance (L80–L82, L88).
- Administrator access was required to add funds and manage financial account settings (L84–L86).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-2026-11-07|treasury · 2026-11-07]]

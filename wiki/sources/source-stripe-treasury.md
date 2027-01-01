---
title: "Stripe — Treasury"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury"
raw_files:
  - "stripe-treasury-2026-12-29.md"
  - "stripe-treasury-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Treasury

Eligible businesses can use Stripe Treasury financial accounts to receive settled Stripe earnings and hold, spend, convert or send their own funds. The December 29, 2026 guide describes opening multiple accounts and warns that adding a stablecoin prevents account closure even at zero balance.

- In Dashboard Treasury, select **Add account or currency**, choose an account type and complete setup. Multiple accounts of the same type are permitted. Administrator access is required to add funds and manage financial account settings (L44–L48, L137).
- US bank accounts are USD-only demand deposit accounts (DDAs) held directly by the business. For-benefit-of (FBO) business accounts use Stripe’s records to allocate funds. Review Dashboard agreements and disclosures for ownership and access terms. Labels alone do not establish rights or FDIC eligibility (L22–L40, L82).
- Only one financial account per Stripe account can have a stablecoin balance. Eligible accounts can hold OUSD or USDC. Once added, the stablecoin cannot be removed and the account cannot be closed, even at zero balance. Stablecoin balances remain in public preview in the US and private preview in other eligible countries (L114–L116).

November 7, 2026 called the US DDA a checking account and marked US and UK Treasury as public preview (L20–L28, L42–L59). December 29, 2026 calls it a bank account, specifies USD only, drops those two preview labels without establishing a rollout, and adds private preview for businesses in 21 listed European countries (L24–L30, L52–L57, L82–L110). December also adds monthly statement navigation, multiple-account setup and stablecoin restrictions (L17, L42–L48, L116). Australian private preview, stablecoin preview tiers, US insurance conditions and administrator requirements are unchanged (November L46–L49, L63–L88, December L56–L60, L112–L139).

Evidence — [[raw/stripe-treasury-2026-12-29|Treasury, December 29]] · December 29, 2026 L9–L17 for scope and statements, L20–L48 for account selection and setup, L50–L116 for markets and stablecoin restrictions, L118–L139 for US FDIC exclusions, limits and permissions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-treasury-2026-12-29|December 29, 2026 · Treasury]]

- [[raw/stripe-treasury-2026-11-07|treasury · 2026-11-07]]

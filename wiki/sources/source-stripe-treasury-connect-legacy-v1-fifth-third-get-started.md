---
title: "Stripe — Treasury for platforms legacy v1 with Fifth Third Bank"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/fifth-third-get-started"
raw_files:
  - "stripe-treasury-connect-legacy-v1-fifth-third-get-started-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide documented Fifth Third Bank compliance requirements, financial account features, transfer cutoffs and payout timing for Treasury for platforms legacy v1. Despite its setup-oriented title, it explicitly warned against building a new v1 integration and pointed to Treasury for platforms v2, which introduced many features unavailable in v1 (L5–L13).

## Key takeaways and detail locators

- Stripe described immediate sandbox access independent of bank partners and recommended testing before live account creation. Test financial accounts could neither move real money nor generate live routing and account information. Test onboarding requirements could be satisfied with test values (L17–L23).
- Live Fifth Third access required submitting bank-related UX and marketing, FDIC eligibility mentions, balance disclosures, statements and transaction history to Stripe compliance for approval. Platforms had to submit planned updates through the Compliance Intake Form and publish approved disclosures only after review and live access. All Treasury compliance guidelines applied, including regulatory receipts, complaints and marketing (L25–L35).
- Platforms had to disclose that Fifth Third held the funds wherever they referenced Treasury for platforms. L39–L41 gives the required wording. Every mention of FDIC pass-through eligibility required the approved language at L45–L47. Unless otherwise indicated, USD balances could qualify only under applicable FDIC rules and pass-through requirements, up to 250,000 USD per depositor per financial institution for deposits held in the same ownership capacity. Platforms supporting multiple balances had to show them separately in dashboards and servicing communications disclosing balances (L37–L51).
- The guide described using the existing v1 APIs and receiving a platform financial account at Fifth Third. It listed connected account onboarding, financial account creation and API closure, and optional externally addressable ABA details for receiving credits and debits (L59–L63, L83–L85).
- Connected accounts could send `OutboundTransfer` funds from Fifth Third to Evolve or Fifth Third financial accounts over Stripe’s network. Outbound credits used `OutboundTransfer` or `OutboundPayment` over standard or same-day ACH or wire. `InboundTransfer` drew funds by standard or same-day ACH from accounts the connected account owned (L64–L66).
- Remote check deposit capture was in private preview. The guide listed incoming ACH debits and `DebitReversal` returns, Issuing card funding and reassignment. Accounts migrated to Fifth Third did not yet support `CreditReversals`. Requests for unreleased Fifth Third features returned an error. Stripe made no commitment to feature delivery or timing (L67–L79).
- Outbound transfer cutoffs in Eastern time were later at Fifth Third than at Evolve. Wires had a 5:00 pm cutoff versus 4:00 pm, ACH 8:30 pm versus 7:00 pm, and same-day ACH 1:00 pm versus noon (L87–L93).
- Platforms or connected accounts could pay Stripe Payments funds into a Fifth Third financial account and use instant payouts to access pending funds. Receiving payouts required requesting `intra_stripe_flows` on the financial account (L68–L69, L95–L97).
- For standard manual payouts to external bank accounts or Evolve financial accounts, settled funds arrived in approximately 1 day and acquired funds approximately 2–3 days after pay-in capture, with availability limited to business hours. At Fifth Third, settled funds arrived within 2 hours and acquired funds approximately 1–2 days after capture, with availability at any time including weekends and holidays (L99–L101).
- Instant manual payouts were listed as arriving within 1 hour for all three destinations (L99–L102).
- Automatic payouts were available only on business days for all three destinations. With `delay_days=2`, settled funds arrived approximately 2–3 days after pay-in capture for external and Evolve accounts and approximately 1–2 days after capture for Fifth Third. With `delay_days=1`, settled funds arrived approximately 1 day after capture for all three destinations (L99–L104).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-fifth-third-get-started-2026-11-07|treasury/connect/legacy/v1/fifth-third-get-started · 2026-11-07]]

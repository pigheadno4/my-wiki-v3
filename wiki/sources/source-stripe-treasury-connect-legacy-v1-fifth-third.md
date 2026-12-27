---
title: "Stripe — Integrate with Fifth Third Bank"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/fifth-third"
raw_files:
  - "stripe-treasury-connect-legacy-v1-fifth-third-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described adding Fifth Third Bank to an existing legacy Treasury for platforms v1 integration, including connected-account approval, financial account creation, money movement, payouts and card migration. Stripe warned against building new v1 integrations because v1 lacked many Treasury for platforms v2 features (L5–L17).

## Key takeaways and detail locators

- Each connected account could hold up to three financial accounts across bank partners unless Stripe approved a higher limit. Each financial account belonged to one bank partner. Existing Connect identity and compliance information could be reused (L21–L26).
- New connected accounts required `transfers`, `treasury` and `treasury_fifth_third` alongside their usual capabilities. Existing Treasury-enabled accounts needed a request for `treasury_fifth_third`. The guide said Accounts v2 did not support Treasury workflows and directed platforms to Accounts v1 to manage `treasury` and `card_issuing` for accounts created with Accounts v2 (L60–L73).
- Fifth Third required a US-based account representative and either a URL or a product description of at least 10 characters. Stripe expected a URL when available and recommended descriptions of at least 30 characters. Platforms could preview requirements on each live connected account. Stripe could request further evidence, decline support or reassess approval after a URL or description change (L75–L93). URL errors and remedies appear at L95–L105.
- With the required capabilities active, platforms created a financial account through `POST /v1/treasury/financial_accounts` using the connected account ID in `Stripe-Account` and `features[financial_addresses][aba][bank]=fifth_third` in the request body. The bank choice was permanent. All existing financial accounts for that connected account needed balances of at least 0 USD to avoid a `404`. Requesting an externally addressable account and routing number required `features[financial_addresses][aba][requested]=true`, although the creation example set it to `false` (L111–L135).
- The guide described eligibility for FDIC pass-through insurance and listed remote check deposit as a private preview (L42–L50). Financial account updates, closure, retrieval and feature-status webhooks appear at L138–L151.
- `OutboundTransfer` moved funds between accounts with the same owner. `OutboundPayment` sent funds to a different holder. `InboundTransfer` pulled funds by ACH from an account the connected account owned. Received credits brought funds in, while received ACH debits took funds out (L47–L49, L168–L175, L181–L185, L203–L205). The guide illustrated moving existing funds into Fifth Third using the destination financial account ID over the Stripe network (L308–L321).
- Fifth Third's published cutoffs were 5 pm ET for wires, 8:30 pm ET for ACH and 1 pm ET for same-day ACH. Processing shortly after cutoff was possible but unguaranteed. Fifth Third used CHIPS when the receiving bank accepted it and the wire was sent during operating hours, otherwise FedWire. Evolve used FedWire (L185–L199).
- Payouts from the Payments balance and top-ups from a financial account required an external `BankAccount` and a request for `intra_stripe_flows`. Platforms used the Dashboard for their own account and the external accounts API for connected accounts. Manual payouts used the bank account ID as `destination`. Automatic payouts used `default_for_currency=true` on the new external account. Payout reversals required an active ABA feature on the destination financial account (L256–L302).
- Standard manual payouts drew only on settled funds. The Fifth Third table estimated arrival within two hours for settled funds, including weekends and holidays. Stripe did not guarantee precise timing. Instant manual payouts could include pending and settled funds in `instant_available` (L224–L237). For US businesses on daily automatic schedules, the guide estimated 1–2 business days after capture with `delay_days=2` and about one business day with `delay_days=1` (L243–L254).
- Accelerated access carried fees and could increase platform risk. Platforms without accelerated or instant payouts already enabled needed one-time platform credit risk approval (L216–L218).
- For external transactions, a `DebitReversal` had to be created within 24 hours. Stripe directed users to email support for credit reversals and said late reversals were unsupported. An extension of the debit reversal window was only planned (L323–L331).
- The guide described issuing new cards against a Fifth Third financial account using `card_issuing` and the financial account ID. It said existing authorizations remained tied to the original financial account after redirection, with subsequent events affecting its balance. Incremental authorizations could occur up to 30 days later depending on spend category (L358–L398).
- Fifth Third introduced additional `complaint_channel` values. Stripe said no action was required until it supplied an updated complaints tracker (L400–L414).
- The platform's own financial account remained at Evolve. A second platform account at Fifth Third was only planned. The guide described Stripe network transfers from that Evolve platform account to connected accounts at Fifth Third as instant, while its general instructions for transfers to another platform-owned financial account stated arrival within an hour (L183, L416–L418).

> [!warning] Contradiction
> The guide claimed feature parity with Evolve but also mentioned possible interim received-debit limits and errors for unreleased Fifth Third features (L34–L38, L119). It listed and illustrated redirecting existing Issuing cards without reissue while also saying redirection was currently impossible (L55–L56, L335–L358). It restricted acceleration to pending card funds yet referred readers to sales for cards or ACH (L216–L218). The instant manual payout table said within one hour, while the prose expected a few hours (L226–L237). The capture did not resolve these differences.

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-fifth-third-2026-11-07|treasury/connect/legacy/v1/fifth-third · 2026-11-07]]

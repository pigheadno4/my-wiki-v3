---
title: "Stripe — Stablecoins in Treasury"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/stablecoins"
raw_files:
  - "stripe-treasury-stablecoins-2026-12-29.md"
  - "stripe-treasury-stablecoins-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Stablecoins in Treasury

Adding OUSD or USDC to a Stripe Treasury financial account prevents removal of that stablecoin and closure of the financial account, even at zero balance. Only one financial account per Stripe account can have a stablecoin balance.

- The December 29 guide describes US public preview and private preview in the listed other business countries. Eligible private-preview businesses can request access by email. To enable the balance, open Treasury in the Dashboard and add OUSD or USDC to the chosen financial account (L18–L132, L179–L185).
- External fiat must first reach a supported Stripe fiat balance. Conversion requires both balances in the same account. Stripe converts bank payouts to local currency. Bank and wallet destinations have separate country lists, and feature support varies by country, stablecoin and network (L13–L16, L138–L147, L164–L175).
- The inbound and outbound lists and diagram include OUSD alongside USDC and USDC.e for external wallets. The accompanying prose still names only USDC and USDC.e (L139–L142, L149, L155–L158).

November 7, 2026 directed businesses to Dashboard Balances and listed USDC and USDC.e for external wallets (L128–L157). December 29, 2026 directs them to Treasury, adds the one-account limit and irreversible enablement warning, and includes OUSD in both wallet directions in the lists and diagram, though the prose retains the earlier pair (L128–L159). Bank payout links moved from Treasury transfers to Global Payouts, while wallet country links stayed with Treasury transfers (November 7 L15–L16, L141, L169–L170, December 29 L15–L16, L143, L171–L172). Preview markets and fiat conversion prerequisites remained unchanged (November 7 L18–L126, L145, L168, December 29 L18–L126, L147, L170).

Evidence — [[raw/stripe-treasury-stablecoins-2026-12-29|Stablecoins in Treasury, December 29]] · Enable a stablecoin balance L128–L132, How funds move L134–L160, Stablecoin functionality L162–L175

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how an eligible business could enable an OUSD or USDC balance in its own Treasury financial account through the Dashboard, receive and convert funds, and use the balance for payouts or card spending. Stablecoin balances were in public preview in the United States and private preview in the other listed business countries (L7–L9, L18–L24, L128–L145).

## Key takeaways and detail locators

- The private preview business-country codes were AD, AG, AI, AM, AO, AR, AZ, BA, BB, BH, BJ, BM, BN, BO, BS, BT, BW, BZ, CL, CM, CO, CR, CV, DJ, DM, DO, EC, FJ, FM, GA, GG, GM, GN, GQ, GT, GW, GY, HN, IM, JM, JO, KG, KI, KM, KN, KY, KZ, LC, LK, LR, LS, MC, MD, ME, MG, MH, MN, MR, MS, MU, MV, MW, NA, NR, OM, PA, PE, PG, PW, PY, QA, RS, SA, SB, SC, SL, SM, SN, SR, ST, SV, SZ, TC, TG, TJ, TL, TM, TO, TR, TT, TV, TZ, UG, UZ, VA, VC, VG, VN, VU, WS and ZM (L22–L126).
- Eligible businesses in private preview were directed to enter an email address to request access to stablecoin balances and payouts. To enable a balance, the guide instructed eligible businesses to open Balances in the Dashboard and add OUSD or USDC as a financial account currency (L128–L130, L177–L191).
- The financial account held US dollar-backed OUSD or USDC, including in some markets without a fiat balance. Direct transfers to and from external crypto wallets used USDC or USDC.e (L9, L136–L140, L147–L157).
- External fiat funds had to reach a supported Stripe fiat balance before conversion to stablecoin. An external bank account or Stripe payments balance could fund that fiat balance. Conversion between fiat and stablecoin required both balances in the same account (L136–L145, L168).
- Businesses could also convert stablecoins back to a supported Stripe fiat balance, fund card spending or pay out to a bank account with Stripe converting the funds to local currency. The guide linked separate destination-country lists for bank and wallet payouts, distinct from the business-country eligibility list (L13–L16, L139–L143, L169–L170).
- Feature support varied by country, stablecoin and blockchain network. Card issuance was country-specific. The guide listed the United States for stablecoin balance rewards and stablecoin-backed card cashback (L162–L173).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-stablecoins-2026-12-29|December 29, 2026 · Stablecoins in Treasury]]

- [[raw/stripe-treasury-stablecoins-2026-11-07|treasury/stablecoins · 2026-11-07]]

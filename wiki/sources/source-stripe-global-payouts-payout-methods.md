---
title: "Stripe Global Payout Methods and Limits"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/payout-methods"
raw_files:
  - "stripe-global-payouts-payout-methods-2026-12-29.md"
  - "stripe-global-payouts-payout-methods-2026-11-07.md"
tags: [stripe, global-payouts, payout-methods, limits]
---

## December 29, 2026 · Payout methods and limits

Choose a Stripe Global Payouts method by sender and recipient country, then check both the sending amount and the amount the recipient receives after conversion. The December 29, 2026 guide adds US sender options for domestic RTP and eurozone SEPA Instant, plus network-dependent stablecoin limits.

- For US senders, domestic `bank_accounts.rtp` and eurozone `bank_accounts.sepa_instant` have expected arrival in seconds to minutes. US USD RTP payouts range from 0.01 to 1,000,000 USD. Instant cards have a 9,999 USD maximum.
- The US sender table lists public-preview USDC and OUSD payouts to existing crypto wallets in eligible countries and directs New York businesses to request early access. For each token, the US sending minimum and global receiving minimum range from 0.01 to 1 depending on network. The US sending maximum is 10,000,000 tokens. One token equals `1000000` API minor units.
- An unlisted receiving currency has no receiving maximum. Sending limits still apply when a receiving maximum or minimum is absent. Check wire minima separately from API minima in Chile, Ghana and Laos.

November 7, 2026 listed US crypto wallet payouts but omitted stablecoin amount rows, domestic RTP and eurozone SEPA Instant (lines 27–47, 68–88, 113–212). December 29 adds those rails and stablecoin limits, expands receiving tables and explicitly preserves sending limits when a receiving minimum is absent (lines 27–44, 69–81, 92–236). Madagascar’s minimum remains 132,300 MGA, but its API amount changes from `13230000` to `132300` (November 7 line 167, December 29 line 185). UK methods and sending limits remain unchanged (November 7 lines 49–60, 81–88, December 29 lines 46–57, 83–90).

Evidence — [[raw/stripe-global-payouts-payout-methods-2026-12-29|Payout methods and limits, December 29]] · December 29, 2026 lines 27–57 cover sender capabilities and expected arrival, lines 59–90 cover amount checks and sending limits, and lines 92–236 cover receiving limits. See lines 147, 163 and 179 for wire exceptions and line 185 for MGA.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 sender rails and capabilities

The November 7 Global Payouts guide lists rails and expected arrival by sender and recipient location. Speed and cost vary by sender country, recipient country and method (raw lines 5–13).

| Sender | Recipient and rail | Capability and expected arrival |
| --- | --- | --- |
| US | US bank account via ACH or Fedwire | `bank_accounts.ach`, typically up to one business day. `bank_accounts.fedwire`, typically one business day. |
| US | US debit card | `cards`, immediate. Eligible debit cards in Apple Wallet can receive Apple Pay payouts in private preview. |
| US | UK FPS and eurozone SEPA | `bank_accounts.fps`, seconds to minutes. `bank_accounts.sepa`, typically one business day. |
| US | Eligible non-US local bank or wire | `bank_accounts.local` or `bank_accounts.swift`, typically one to seven days depending on country. |
| US | Crypto wallet in listed markets | Public-preview payouts in USDC or OUSD to existing crypto wallets use `crypto_wallets`. The table points New York businesses to an early-access request for the wallet path and lists expected arrival in minutes. The same row separately lists `link` for payouts to Link users. |
| UK | UK FPS or debit card | `bank_accounts.fps`, seconds to minutes. `cards`, immediate. |
| UK | Eligible non-UK local bank or wire | `bank_accounts.local` or `bank_accounts.swift`, typically one to seven business days depending on country. |

See the [US sender table](../../raw/stripe-global-payouts-payout-methods-2026-11-07.md#L27-L47) and [UK sender table](../../raw/stripe-global-payouts-payout-methods-2026-11-07.md#L49-L60) for exact recipient scope. The timing entries describe expected arrival.

## Sending and receiving amount limits

Apply both sides of the amount test. The sending limit depends on the sender country, sending currency and method. The receiving limit depends on the currency and applicable recipient row. The guide illustrates sending USD to South Africa: 3 USD passes the 0.01 USD sending minimum but converts in the example to approximately 55.63 ZAR, below the receiving minimum of 100 ZAR. Use the minor-unit amounts in parentheses for API requests (raw lines 62–70 and 197).

The listed sending minima are 0.01 in the sending currency. For US USD payouts, the maxima in the capture are 10,000,000 USD for wire, 1,000,000 USD for standard and private-preview paper checks, and 9,999 USD for instant cards. For UK senders, standard GBP, EUR and USD each have a maximum of 1,000,000 in their respective currencies. Instant cards have a 9,999 GBP maximum in the UK table. See the [sending limits tables](../../raw/stripe-global-payouts-payout-methods-2026-11-07.md#L68-L88).

For a currency unlisted in the [receiving maximum table](../../raw/stripe-global-payouts-payout-methods-2026-11-07.md#L90-L111), the guide says no receiving maximum applies. Applicable sending limits still apply. Check the [receiving minimum table](../../raw/stripe-global-payouts-payout-methods-2026-11-07.md#L113-L212) separately by recipient country and currency. For example, USD receiving minima are 1 USD in Ecuador, 30 USD in El Salvador, 50 USD in Panama and 0.01 USD in the US. The guide gives no general rule for an unlisted receiving minimum (raw lines 90–117, 141–142, 183 and 210).

## Related Pages

- [[stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-global-payouts#November 2026 Stripe Global Payouts overview]]
- [[source-stripe-global-payouts-recipient-countries#November 2026 recipient countries and currencies]]
- [[source-stripe-global-payouts-recipient-requirements#November 2026 Global Payouts recipient requirements]]
- [[source-stripe-global-payouts-send-money-stablecoins#Public preview crypto wallet payouts]]
- [[source-stripe-global-payouts-send-money-link#November 2026 Stripe Global Payouts to Link]]

## Raw Sources

- [[raw/stripe-global-payouts-payout-methods-2026-12-29|December 29, 2026 · Payout methods and limits]]

- [[raw/stripe-global-payouts-payout-methods-2026-11-07|November 2026 payout methods and limits guide]]

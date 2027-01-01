---
title: "Stripe Global Payouts Recipient Requirements"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/recipient-requirements"
raw_files:
  - "stripe-global-payouts-recipient-requirements-2026-12-29.md"
  - "stripe-global-payouts-recipient-requirements-2026-11-07.md"
tags: [stripe, global-payouts, recipients, onboarding]
---

## December 29, 2026 · Recipient requirements

Use Stripe’s Global Payouts matrix to determine what information to collect when onboarding a recipient. Match the sender country, recipient country, recipient business type, currency and payout method.

- For API creation or updates, set `identity.country` to the recipient’s two-letter ISO 3166-1 alpha-2 code. Request access before sending payouts in currencies marked private preview (lines 13–15).
- For US senders paying individuals in Bangladesh in BDT, local bank payouts require email, name, date of birth, NID or e-TIN and address. Wires require email, name, ID and phone number. The UK sender table lists only the wire method for BDT (lines 193–194 and 503–505).
- The USDC and OUSD public-preview rows cover US businesses outside New York and recipients with crypto wallets in supported countries and regions. New York businesses are directed to request early access. Collect email, individual or company name and address. Use the recipient’s actual country code instead of `Global` (lines 639–648).

> [!warning] Contradiction
> Recipient requirements lists Bangladesh BDT and Brazil BRL Pix without private-preview markers (December 29, 2026, lines 34–36, 44, 192–194, 202, 352–353 and 503–504). Supported recipient countries places both currencies in its private-preview column, directs senders to request API access before sending payouts and limits Pix to US senders (December 29, 2026, lines 17–21, 31, 44 and 51). The onboarding rows alone do not establish unrestricted access.

On November 7, 2026, Bangladesh had only private-preview USD wire rows, Brazil had no Pix row and Bahamas BSD wires required an address without an explicit PO box exclusion (lines 30–38, 168–176, 308–316 and 444–452). On December 29, 2026, the expanded tables add Bangladesh BDT wires for both sender countries, BDT local bank payouts and Brazil BRL Pix for US senders, and explicitly exclude PO boxes for Bahamas BSD wires across all four tables (lines 32–45, 190–203, 350–360 and 501–511). The API country-code and private-preview access instructions remain unchanged (both captures, lines 13–15). Supported recipient countries classifies BDT and BRL as private preview despite the missing markers in the December onboarding rows (December 29, 2026, lines 17, 31, 44 and 51).

Evidence — [[raw/stripe-global-payouts-recipient-requirements-2026-12-29|Recipient requirements, December 29]] · December 29, 2026, lines 17–175 and 177–333 for US senders, 335–486 and 488–637 for UK senders, with companies first in each pair. Stablecoin payouts appear at lines 639–648. For the BDT and BRL preview discrepancy, see Supported recipient countries, December 29, 2026, lines 17–21, 31, 44 and 51.

Related December 29 guidance — [[source-stripe-global-payouts-recipient-countries#December 29, 2026 · Supported recipient countries|Supported recipient countries]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Global Payouts recipient requirements

Choose the row by sender country, recipient country, recipient business type, receiving currency and payout method. For API create and update, use the recipient's two-letter ISO 3166-1 alpha-2 code as `identity.country`. The guide says marked private-preview currencies are available through the API and directs the sender to request access (raw lines 5–15).

| Sender | Recipient business type | Requirements lookup |
| --- | --- | --- |
| United States | Company | [US sender, company recipients](../../raw/stripe-global-payouts-recipient-requirements-2026-11-07.md#L17-L155) |
| United States | Individual | [US sender, individual recipients](../../raw/stripe-global-payouts-recipient-requirements-2026-11-07.md#L157-L293) |
| United Kingdom | Company | [UK sender, company recipients](../../raw/stripe-global-payouts-recipient-requirements-2026-11-07.md#L295-L431) |
| United Kingdom | Individual | [UK sender, individual recipients](../../raw/stripe-global-payouts-recipient-requirements-2026-11-07.md#L433-L567) |

For US senders paying US recipients by USD card, the company row lists email, company name and address. The individual row lists email and name. In the UK sender tables, the USD local bank method for US recipients lists an address for both recipient types. These rows describe their respective configurations only (raw lines 150–152, 288–290, 428 and 564).

## Stablecoin payout scope

The separate public-preview crypto rows list USDC and OUSD payouts from US businesses outside New York to wallets in supported recipient countries and regions. New York businesses are directed to request early access. The rows require email, individual or company name as applicable, and address. **Global** groups multiple recipient countries in the table. Submit the actual recipient's country code in `identity.country`. See the separate wallet guide for its recipient-country list (raw lines 569–578).

## Related Pages

- [[stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-global-payouts-recipient-creation#November 2026 Global Payouts recipient creation]]
- [[source-stripe-global-payouts-recipient-countries#November 2026 recipient countries and currencies]]
- [[source-stripe-global-payouts-payout-methods#November 2026 sender rails and capabilities]]
- [[source-stripe-global-payouts-send-money-stablecoins#Public preview crypto wallet payouts]]
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#Timing, risk and recipient setup]]

## Raw Sources

- [[raw/stripe-global-payouts-recipient-requirements-2026-12-29|December 29, 2026 · Recipient requirements]]

- [[raw/stripe-global-payouts-recipient-requirements-2026-11-07|November 2026 recipient requirements matrix]]

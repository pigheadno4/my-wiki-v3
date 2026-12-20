---
title: "Stripe Global Payouts Recipient Requirements"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/recipient-requirements"
raw_files:
  - "stripe-global-payouts-recipient-requirements-2026-11-07.md"
tags: [stripe, global-payouts, recipients, onboarding]
---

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

- [[raw/stripe-global-payouts-recipient-requirements-2026-11-07|November 2026 recipient requirements matrix]]

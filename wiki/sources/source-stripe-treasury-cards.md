---
title: "Stripe — Create and manage Treasury cards"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/cards"
raw_files:
  - "stripe-treasury-cards-2026-11-07.md"
tags: [stripe, treasury]
---

## Overview

The November 7, 2026 guide described how a business could create and manage physical and virtual prepaid debit cards in the Stripe Dashboard using its own financial account balance. It covered card activation, replacement, fraud response, disputes and spending restrictions, with separate preview conditions and limits for stablecoin-backed cards (L9–L25, L40–L86, L129–L182).

## Key takeaways and detail locators

- The guide limited each cardholder to 6 physical and 20 virtual cards, with 100 cards total per account. Businesses could contact support for more cards. Creation required confirmation of the cardholder’s agreement to the Terms of Service. Cashback depended on transaction eligibility (L13–L25).
- Delivery estimates for fiat-funded cards were 4–5 business days to the US and 3–4 to the UK. Stablecoin-funded cards had estimates of 4–5 business days to the US and 9–10 internationally. Estimates began at creation or, for cards replaced on the cardholder’s behalf, at shipping address confirmation. They excluded weekends and applicable holidays and were not guaranteed. Review or fulfillment holds, customs, printer incidents and carrier delays could extend delivery (L27–L38).
- Cards required activation before use. Virtual cards could be activated immediately and added to Apple, Google or Samsung wallets. UK cardholders needed a successful chip and PIN transaction before contactless payments were enabled (L19–L25, L40–L50, L88–L96).
- Freezing blocked all authorizations. A lost or stolen card could be replaced or canceled. Stripe canceled all authorizations on canceled cards. A replacement could be activated immediately for online or digital wallet use or upon physical delivery (L52–L78).
- Stripe automatically declined suspected fraud. If the cardholder replied by SMS that they had not initiated the transaction, Stripe deactivated the card and canceled it after 14 days. Stripe automatically replaced virtual and physical cards, but required shipping address confirmation before sending a physical replacement (L80–L86, L143–L148).
- Stripe assigned a random PIN at creation. Viewing it could require phone verification and displayed it for 5 seconds. A new four-digit PIN took effect within an hour for US cardholders. For UK cardholders, the update required successful use of the previous PIN or three declined PIN attempts at the same terminal. The guide also described an ATM update option for UK cardholders (L102–L127).
- Cardholders could dispute unauthorized transactions from the Transactions page, provide an explanation and supporting evidence, and track the dispute on the Cards page. Resolution typically took 30–90 days. Stripe could request more information or grant credit before resolution at its discretion (L129–L139).
- The general per-authorization and daily limits were each 30,000 USD or 5,000 GBP. Card spending controls and blocked categories could also cause declines. ATM withdrawals were limited to 1,000 USD daily and unsupported for UK-issued cards. Cards could not accept cash deposits. Businesses could request authorization limit adjustments or ATM limit increases from support (L143–L157).
- ATM operators could charge surcharges or apply a conversion markup when the cardholder selected the card’s default currency. The guide stated that neither Stripe nor the ATM provider applied cash advance fees or APR to withdrawals (L159–L166).
- Cards drawing from a stablecoin balance were in US public preview. Outside the US, availability varied by country, with private preview access by invitation. Eligible cards could earn cashback. The limits were 30,000 USD per pre-authorization, 30,000 USD in daily spending and 1,000 USD in daily ATM withdrawals. Support accepted requests for increases without guaranteeing approval (L168–L182).
- For more complex API-based card management, the guide directed readers to [Issuing for your business](https://docs.stripe.com/issuing/for-your-business.md) (L184–L192).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-cards-2026-11-07|treasury/cards · 2026-11-07]]

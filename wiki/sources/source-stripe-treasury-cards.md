---
title: "Stripe — Create and manage Treasury cards"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/cards"
raw_files:
  - "stripe-treasury-cards-2026-12-29.md"
  - "stripe-treasury-cards-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Create and manage cards

Businesses can create physical and virtual prepaid debit cards in the Stripe Dashboard to spend their financial account balance. For suspected fraud declines, the December guide directs readers to check both SMS and email and says Stripe records the first response.

- Select or create a cardholder, choose the card type, supply shipping details for a physical card and confirm the cardholder’s agreement to the Terms of Service. Activate before use. Limits are 6 physical and 20 virtual cards per cardholder and 100 cards per account. UK cardholders need a successful chip and PIN transaction before contactless use (L13–L25, L40–L50).
- Freezing blocks all authorizations. Stripe cancels all authorizations on canceled cards. If you report by SMS that you didn’t initiate a transaction, Stripe deactivates the card and cancels it after 14 days. Stripe automatically replaces both card types but requires address confirmation before shipping a physical replacement (L52–L63, L80–L86, L147–L148).
- General per-authorization and daily spending limits are each 30,000 USD or 5,000 GBP. ATM withdrawals are limited to 1,000 USD daily and unsupported for UK-issued cards. Cards cannot accept cash deposits. Stablecoin-backed cards were in US public preview, with country-specific, invitation-only private preview outside the US. Their limits were 30,000 USD per pre-authorization, 30,000 USD daily spending and 1,000 USD daily ATM withdrawals. Support accepts requests for limit increases (L154–L158, L169–L183).

On November 7, 2026, the suspected fraud instructions mentioned SMS only. On December 29, 2026, they added email and specified that Stripe records the first response. Both captures retained the SMS-based replacement shipping instructions (both L82–L86, L147). The December limitations section now lists daily spending alongside per-authorization limits and explicitly directs readers to support for increases. November’s decline guidance already gave both limits and the support route. The amounts stayed the same (November 7 L145–L157, December 29 L145–L158).

Evidence — [[raw/stripe-treasury-cards-2026-12-29|Create and manage cards, December 29]] · December 29, 2026, Create a card L11–L25, Ship a card replaced on your behalf L80–L86, Investigate declined transactions L141–L148, Limitations L152–L158 and Stablecoin-backed cards L169–L183.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-treasury-cards-2026-12-29|December 29, 2026 · Create and manage cards]]

- [[raw/stripe-treasury-cards-2026-11-07|treasury/cards · 2026-11-07]]

---
title: "Adyen Docs: PayPal chargeback process for marketplaces"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/risk-management/chargeback-guidelines/paypal-chargebacks"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/risk-management/chargeback-guidelines/paypal-chargebacks/2026-12-27.md"
  - "adyen/docs/risk-management/chargeback-guidelines/paypal-chargebacks/2026-09-15.md"
tags: [adyen, paypal, marketplaces, disputes, chargebacks]
---

## Overview

Adyen’s December 27, 2026 guide covers PayPal disputes for marketplaces. Adyen cannot identify the seller from PayPal’s notification. The marketplace must implement its own logic to manage disputes for sellers through the Disputes API or Customer Area (lines 19–28).

## Key takeaways

Only nonreceipt and not-as-described disputes can start as inquiries. The Request for Information (RFI) response period is 20 days, subject to shopper escalation. A dispute can also start directly as a claim (lines 32–55, 84–89).

Full acceptance creates a chargeback and closes defense. The marketplace can make one partial offer per dispute through Customer Area or /acceptDispute. API offers require amount.currency as a three-character ISO code and amount.value in minor units, capped at the original payment. Shopper acceptance and PayPal approval produce a partial chargeback. An ended Adyen defense period alone does not establish resolution (lines 44–46, 95–103, 181–183).

The wiki identifies conflicting refund instructions. The inquiry section lists a full refund, but the guide expressly says to avoid refunding an open dispute and follow the dispute process through resolution (lines 42, 193–195).

After Notification of Chargeback (NoC), the marketplace has 10 days to accept the chargeback and forfeit defense or submit reason-specific evidence once. The API’s RFI defense reason code requirement does not authorize earlier document submission. PayPal’s rejection leads to a final debit without further defense (lines 48–55, 107–115, 132, 146–160).

> [!warning] Contradiction
> Conflict identified by the wiki within both captures concerns refunds. The October 12, 2026 wiki summary overstated the availability of a full inquiry refund. The September 15, 2026 guide (lines 40–44, 183–187) and December 27, 2026 guide (lines 40–44, 191–195) both list that action but expressly instruct readers not to refund a payment while a dispute is open. Refund requests can fail across payment methods. Follow the dispute process through resolution.
>
> The wiki also identifies an apparent tension between the API requirement to provide a defense reason code when responding to an RFI and the restriction on defense documents. Providing a reason code establishes neither permission to defend an inquiry nor a separate submission deadline. Both guides prohibit submitting defense documents before NoC (September 15, lines 48, 107, 124 and December 27, lines 48, 115, 132).
>
> September 15 already documented partial offers through Customer Area or /acceptDispute (lines 93–95). December 27 adds the API amount object, three-character ISO currency code and minor-unit value. The offer may be below the disputed amount but cannot exceed the original payment (lines 97–103). These additions establish no launch or enforcement date.
>
> The October 12 wiki summary also omitted shopper acceptance from the conditions for a partial chargeback. Both captures specify shopper acceptance and PayPal approval (line 46 in each). The one-offer limit and PayPal’s escalation to claim after shopper rejection remain unchanged (September 15, lines 173–175, 191 and December 27, lines 181–183, 199).

## Related

- [[adyen]] · [[adyen-risk-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide describes PayPal dispute handling for a marketplace's sellers through Adyen's Disputes API or Customer Area. A buyer can dispute a PayPal payment through a bank/card issuer or with the seller or PayPal Resolution Center. When PayPal informs Adyen, Adyen says it cannot identify the relevant marketplace seller, so the marketplace must implement seller-level dispute handling and respond on the seller's behalf. PayPal decides the defense outcome; the Adyen webhooks, journals, and reports reflect that process. This is a 2026-09-15 documentation snapshot, not proof of current case eligibility, fee terms, or a specific outcome.

### Key takeaways · 2026-09-15

- A PayPal dispute can begin at inquiry/Request for Information (RFI) or claim/Notification of Chargeback (NoC), depending on reason code. At inquiry, the seller and shopper can discuss resolution; the marketplace can fully refund, fully accept, offer a PayPal-approved partial acceptance, or wait for claim. A full refund creates an Adyen refund, while full acceptance creates an Adyen chargeback. The guide says an RFI has a 20-day response period before claim escalation, which the shopper may also initiate. Defense is unavailable until claim. See **How PayPal disputes work → Inquiry stage**.
- At NoC/claim, the marketplace can accept the chargeback and lose defense rights, or submit evidence. The guide says there are 10 days to respond before escalation and only one attempt to submit all defense information after NoC; documents then cannot be changed. The response should address the particular reason code, not merely recap the order. See **Claim stage**, **Notification of Chargeback**, and **Defend a dispute**.
- Once Adyen forwards the submitted documents to PayPal, PayPal either accepts the defense (`PREARBITRATION_WON`) or rejects it, leading to a final `CHARGEBACK` that debits the account and cannot be defended again. See **Information supplied** and **Chargeback**.
- The page's **Defend a dispute** subsection also says an API response to an RFI needs a defense reason code, while its inquiry and NoC sections say defense documents cannot be submitted until NoC. Preserve this internal wording conflict; it does not establish an RFI defense submission path. The evidence and reason-code tables are raw snapshot locators, not a universal PayPal dispute taxonomy.
- Operational edge cases matter: PayPal can send multiple disputes for one payment, for which the guide says to respond to the most recent; a partial offer can leave Adyen showing "Dispute Defense Period Ended" while PayPal remains open; and Adyen freezes its expiration at case creation even if PayPal's period later changes. An active dispute can block a refund, so the guide directs merchants to follow the dispute process. See **Common dispute scenarios**.
- Dispute fees are recorded as `PaymentCost`: the page describes an administration fee and an extra lost-dispute fee, with no dispute fee when Seller Protection covers the case. It says PayPal may occasionally hold funds for a prospective chargeback, subject to account confirmation. See **Dispute fees**; these statements are source and account qualified.

### Detail locators · 2026-09-15

- **Opening, lines 19–28** — buyer, seller, marketplace, PayPal, and Adyen roles; response urgency.
- **How PayPal disputes work, lines 30–55** — inquiry versus claim, RFI versus NoC, refund/accept/offer effects, and response periods.
- **Request for Information / Notification of Chargeback, lines 75–107** — webhooks, Customer Area routes, reason codes, one-time defense, and loss on acceptance.
- **Defend a dispute / Information supplied / Chargeback, lines 107–152** — evidence examples, RFI-wording conflict, final document submission, PayPal decision, and final debit.
- **Dispute fees, lines 154–159** — `PaymentCost`, Seller Protection qualification, and possible account-specific hold.
- **Common dispute scenarios, lines 161–191** — multiple cases, partial offers, differing expiration periods, blocked refunds, and offer rejection.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-risk-management]]
- [[disputes]]
- [[source-adyen-docs-risk-management-disputes-api]]

## Raw Sources

- [[raw/adyen/docs/risk-management/chargeback-guidelines/paypal-chargebacks/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/risk-management/chargeback-guidelines/paypal-chargebacks/2026-09-15|Adyen Docs — PayPal chargeback process for marketplaces (2026-09-15)]]

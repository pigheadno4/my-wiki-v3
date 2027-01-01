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

Only nonreceipt and not-as-described disputes can start as an inquiry. A Request for Information (RFI) gives 20 days to respond, although the shopper can escalate. A dispute can also start directly as a claim (lines 32–55, 84–89).

Full acceptance creates a chargeback and closes defense. For one partial offer per dispute, use Customer Area or /acceptDispute with amount.currency and amount.value in minor units. The offer may fall below the disputed amount but cannot exceed the original payment. Shopper acceptance and PayPal approval produce a partial chargeback. Adyen’s defense period ending alone does not establish resolution (lines 44–46, 95–103, 181–183).

The inquiry section lists a full refund, but the guide also explicitly prohibits refunding an open dispute because the request can fail across payment methods (lines 42, 193–195).

After Notification of Chargeback (NoC), respond within 10 days. Acceptance forfeits defense. Submit reason-specific evidence only once, after NoC. PayPal’s rejection leads to a final debit with no further defense (lines 55, 107–115, 146–160).

> [!warning] Contradiction
> Conflict within both captures concerns refunds and the timing of defense. The wiki’s October 12 summary of the September 15, 2026 guide presented a full refund as an available inquiry action and understated the prohibition on refunding an open dispute. Both the September 15 guide (lines 40–44, 183–187) and December 27, 2026 guide (lines 40–44, 191–195) list a full refund at inquiry but explicitly say to follow the dispute process through resolution instead of refunding an open payment dispute. Both mention a defense reason code for an API response to an RFI while barring defense documents until NoC (September 15, lines 48, 107, 124 and December 27, lines 48, 115, 132).
>
> September 15 already allowed partial offers through Customer Area or /acceptDispute (lines 93–95). December 27 adds the API amount object, three-character ISO currency code, minor-unit value and original-payment ceiling (lines 95–103). The earlier wiki’s description of a PayPal-approved offer also omitted shopper acceptance. Both captures require shopper acceptance and PayPal approval for the partial chargeback (line 46 in each). The one-offer limit and escalation after shopper rejection remain unchanged (September 15, lines 173–175, 191 and December 27, lines 181–183, 199). The added request details do not establish when the API began enforcing them.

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

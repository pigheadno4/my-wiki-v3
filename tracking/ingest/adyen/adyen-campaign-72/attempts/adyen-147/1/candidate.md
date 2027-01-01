---
title: "Adyen Capital webhook structures and event types"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/webhook-types"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/webhook-types/2026-12-27.md"
  - "adyen/docs/capital/webhook-types/2026-09-15.md"
tags: [adyen, capital, platforms, webhooks, grants, transfers]
---

## Overview

The 2026-12-27 Adyen Capital guide describes three webhook families a balance platform can subscribe to. Capital webhooks report offer creation and grant lifecycle changes, Transfer webhooks track fund movements, and Transaction webhooks confirm balance-account bookings. The event type identifies the event and status indicates its outcome. Grant initiation status updates generate only Capital notifications (lines 19–33).

## Key takeaways

Adyen sends balancePlatform.capital.dynamicOffer.created or balancePlatform.balanceAccountHolder.capitalOffer.created when dynamic or static offers are created for an account holder. The balancePlatform.grants.created and balancePlatform.grants.updated events report grant creation and updates. Offer creation alone does not establish acceptance or disbursement (lines 37–60).

Use balancePlatform.transfer.created for fund movements and balancePlatform.transfer.updated for transfer status changes. Look for category grants and distinguish the transfer type from the event type. From the balance account’s perspective, disbursement is incoming grant and regular repayment is outgoing repayment. Unscheduled repayment involves both capitalFundsCollection and repayment, with incoming and outgoing directions. The counterparty can identify a balance account or transfer instrument (lines 62–83).

Adyen sends balancePlatform.transaction.created after a transfer is booked in a balance account. To identify a grant deposit or booked payment towards a grant, match transfer.id to the fund movement’s transfer ID and transfer.reference to the grant ID in the related transfer (lines 85–98).

> [!info] Documentation changes
> On 2026-09-15, lines 17–21 described business financing events and lines 29 and 87 described funds credited for grant repayment. On 2026-12-27, lines 17–21 name Capital and link to the grant definition, while lines 29 and 87 explicitly describe a payment towards the grant being booked. The related Repayment link became Repayment and fulfillment at the same destination (2026-09-15 line 103 and 2026-12-27 line 103). Both captures already place the Transaction event after balance-account booking and require the same transfer ID and grant reference matches (2026-09-15 lines 91–98 and 2026-12-27 lines 91–98). The Capital-only initiation rule, event names and transfer classifications also remain unchanged (2026-09-15 lines 33–83 and 2026-12-27 lines 33–83). The wording clarifies booking without establishing a new trigger or proving that a payment fulfills the entire grant.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital navigation/reference page maps business-financing events to **Capital offer/grant**, **Transfer** and **Transaction** webhook families. An offer or grant lifecycle notification has a different subject from a grant-related funds movement or booked balance-account transaction. The page identifies event names and correlation fields; it supplies no specific user's successful offer, funded grant, debt outcome or bank receipt.

### Key takeaways · 2026-09-15

- Capital webhooks include dynamic-offer `balancePlatform.capital.dynamicOffer.created`, static-offer `balancePlatform.balanceAccountHolder.capitalOffer.created`, and grant `balancePlatform.grants.created`/`balancePlatform.grants.updated`. Offer creation is for an account holder and does not mean an offer was accepted or a grant paid out. The page says **grant initiation status updates generate only Capital notifications**, not Transfer or Transaction notifications.
- Grant-related movement uses `balancePlatform.transfer.created` and `balancePlatform.transfer.updated`. Identify relevant transfers with `category=grants`, then preserve the **transfer's** `type` and `direction`: grant disbursement is `grant`/incoming; regular repayment is `repayment`/outgoing; unscheduled repayment involves `capitalFundsCollection` **and** `repayment` with incoming and outgoing directions. The counterparty can identify a balance account or transfer instrument. The envelope event `type` and the nested transfer `type` answer different questions.
- `balancePlatform.transaction.created` is described as a transaction notification after a transfer is **booked in a balance account**, used to confirm when grant funds are deposited into a user's balance or credited for repayment. The stated join is `transfer.id` to the grant-fund-movement transfer ID, and `transfer.reference` to the grant ID listed in the related transfer. A transaction event needs matching identifiers, account/direction and real event state before inferring its meaning; it is not evidence of an external bank's receipt.
- The overview says the webhooks have a `type` and a `status` field to differentiate event and outcome, but this hub page does **not** enumerate status values or full payload schemas. Follow its child Capital/grant and fund-transfer pages or API references for stage semantics. It does not list a Configuration webhook or a deprecation/migration rule for any event name; do not infer either from this taxonomy.

### Detail locators · 2026-09-15

- Opening and `## Capital dynamic offer webhook` / `## Capital static offer webhook` / `## Capital grant webhook`: event families, offer/grant subjects and initiation-notification boundary.
- `## Transfer webhook`: transfer-created/updated event names; grant-related category, subtype, direction and counterparty matrix.
- `## Transaction webhook`: post-booking event and transfer-ID/grant-reference join fields.
- `## Next steps`: detailed grant-lifecycle and fund-transfer webhook children.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept.
- [[source-adyen-docs-capital-webhook-types-capital-webhooks]] — grant/offer child reference.
- [[source-adyen-docs-capital-webhook-types-fund-transfers-webhooks]] — fund-transfer child reference.
- [[adyen-platforms]] — platform webhook context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/webhook-types/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/webhook-types/2026-09-15|Adyen Capital webhook types guide (fetched 2026-09-15)]]

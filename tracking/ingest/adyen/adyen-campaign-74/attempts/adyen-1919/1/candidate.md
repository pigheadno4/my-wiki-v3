---
title: "Adyen for Platforms in-person payments"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/in-person-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/in-person-payments/2026-12-27.md"
  - "adyen/docs/platforms/in-person-payments/2026-09-15.md"
tags: [adyen, platforms, in-person-payments, terminal-api, split-payments, balance-accounts]
---

## Overview

Adyen for Platforms lets a platform process point-of-sale payments on behalf of its users. The platform must define how to allocate funds and fees between users’ balance accounts and its liable balance account (2026-12-27, lines 15–19 and 39–43).

## Key takeaways

For integrated payments, connect the POS app to Terminal API and use payment terminals or a Mobile solution. Obtain Transfers API credentials and any additional credentials the integration requires. Configure the server to receive and accept standard webhooks, subscribe to Transfer or Transaction webhooks and ensure account holders have both receivePayments and receiveFromPlatformPayments. Setup checklists vary by integration (2026-12-27, lines 27–37).

Link a profile containing conditions and booking rules to the user’s store. For individual integrated transactions, send a formatted string in saleToAcquirerData for authorization or refund, or a splits array for capture. Standalone payments support profiles only, even on integrated terminals operating in fallback mode (2026-12-27, lines 33, 51–52 and 65–69).

Request instructions take priority over the store profile. If neither supplies applicable instructions, Adyen checks transaction-specific fallback rules. Only if none applies does Adyen book the full amount and fees to the platform’s liable balance account (2026-12-27, line 61). The USD 620 example illustrates booking, settlement and payout without confirming any actual payment or receipt (lines 71–92).

> [!warning] Contradiction
> Conflict. On 2026-09-15, lines 45–48 said that without profile or request instructions, the full transaction amount and fees went to the platform’s liable balance account. The 2026-09-15 summary accurately reflected that passage, but its unconditional default would now be misleading. On 2026-12-27, lines 59–63 retain request priority over the store profile and insert transaction-specific fallback rules when neither supplies applicable instructions. Only if no fallback applies does Adyen book the full amount and fees to the liable balance account. Compared with 2026-09-15, lines 43–46, the 2026-12-27 guide at lines 51–52 also explains profile conditions and booking logic, optional balance-platform chargeback defaults and the different request formats for authorization, refund and capture. The integration prerequisites, standalone profile-only restriction and illustrative USD 620 flow remain unchanged (2026-09-15, lines 27–37 and 52–79, compared with 2026-12-27, lines 27–37 and 65–92). The captures do not establish when processing behavior changed.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-last-modified [[adyen]] for Platforms page, captured 2026-09-15, explains processing point-of-sale payments on behalf of platform users and booking each payment's funds, commission and fees between the users' balance accounts and the platform's liable balance account. It is a Platforms in-person channel guide, not a merchant-of-record ruling, current country/product eligibility decision, or evidence that a particular terminal payment, settlement or payout completed. [[adyen-platforms]]

### Requirements and split behavior · 2026-09-15

- The stated integration path uses a POS app integrated with **Terminal API**, then payment terminals or a Mobile solution; a **standalone solution** can serve as fallback. The page requires Transfers API credentials, with additional credentials dependent on the chosen integration. It calls for a server that receives/accepts Standard webhooks and subscription to Transfer or Transaction webhooks, and account-holder capabilities **receivePayments** and **receiveFromPlatformPayments**. Listed POS design/checklist requirements differ for terminals, Android Mobile, iOS Mobile and standalone. The guide does not show that any account holder currently has those capabilities.
- Funds and fees must be booked to the correct user and platform liable balance accounts. The platform can set automatic split-configuration profiles on a user's store or supply transaction-specific split instructions in API requests; request instructions **override** profile instructions. If neither exists, the page says the **whole transaction amount and fees** book to the platform liable balance account. This default is financially material and is not an automatic user payout or commission split.
- Terminal API integrations with payment terminals or a Mobile solution can use profile or per-request splits. The standalone solution supports **profiles only** and cannot split individual payment or refund requests. Do not infer standalone request-level split support from the general POS/Terminal API statement.
- The USD 620 flow of funds is an **example**: USD 600 to a user's balance account, USD 20 commission to the liable balance account, USD 5 fees deducted there, then illustrated settlement and USD 600/USD 15 payouts to separate transfer instruments. Those values, currency and depicted lifecycle are not merchant-specific configuration, proof of an authorized/captured payment, actual settlement, or bank receipt. The page provides no country-specific availability rule or API version for this Platforms scenario; follow the linked channel guides for implementation details.

### Detail locators · 2026-09-15

- **Platforms/user in-person scope and distinct balance-account destinations:** raw lines 15–19.
- **Terminal/Mobile/standalone, credential, webhook and capability prerequisites:** raw lines 21–37.
- **Profile/request split precedence and no-instructions liable-account default:** raw lines 39–50.
- **Standalone-only profile limitation:** raw lines 52–56.
- **Illustrative USD pay-in, book, settle and payout diagram:** raw lines 58–79.

### Related · 2026-09-15

- [[adyen-platforms]]
- [[adyen-terminal-api]] — POS message/integration context
- [[adyen-payouts]] — separate payout outcome

## Raw Sources

- [[raw/adyen/docs/platforms/in-person-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/in-person-payments/2026-09-15|Adyen Platforms in-person payments — collected 2026-09-15]]

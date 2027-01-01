---
title: "Adyen POS Donations Using Giving"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/donate"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/donate/2026-12-27.md"
  - "adyen/docs/point-of-sale/donate/2026-09-15.md"
tags: [adyen, point-of-sale, giving, donations, terminal-api, nonprofit, webhooks]
---

## Overview

Adyen Giving lets shoppers donate during an eligible in-store purchase on a standalone or Terminal API terminal. If the shopper opts in, the terminal initiates a separate transaction using the purchase payment method. Adyen covers fees and settles the full donation directly to the nonprofit’s bank account (2026-12-27, lines 25–27, 35–43, 145–166, 309).

## Key takeaways

In the company Customer Area, a campaign manager selects an onboarded nonprofit, participating merchant accounts and stores, and donation settings. Start the inactive campaign to activate it. An ended campaign cannot restart. Terminal updates follow the usual configuration process without a stated schedule (lines 36–43, 75–83, 93–126).

Check model, software, region, currency and payment method eligibility (lines 571–637). Eligible prompts can be automatic, including on standalone terminals. For request-controlled prompting, contact Support and use AskGiving in the Terminal API payment request. One-step requires one card presentation. Two-step requires a second presentation to donate and alone supports Terminal API donation receipt retrieval (lines 138–166, 217–229, 346–352).

Gift card payments skip the prompt. Offline, the terminal still prompts eligible shoppers but declines attempted donations even if the purchase can proceed offline (lines 170–172). Check the Adyen Giving merchant DONATION webhook for the outcome. Purchase approval alone does not establish donation success (lines 304–309, 532–539).

> [!warning] Contradiction
> Conflict identified by the wiki in both captures concerns the two-step Terminal API receipt path. The 2026-10-13 wiki summary of the 2026-09-15 guide presented RepeatedMessageResponse.PaymentReceipt as the receipt locator without qualification. The guide’s prose uses that shorthand, but its JSON places PaymentReceipt under RepeatedMessageResponse.RepeatedResponseMessageBody.PaymentResponse in both captures (2026-09-15, lines 448, 468–487, and 2026-12-27, lines 450, 470–489). The shorter path is unsafe as a literal JSON lookup.
>
> For campaign edits and state changes, the 2026-09-15 guide said terminals pick up updates at the next maintenance call, usually overnight (line 124). The 2026-12-27 guide refers to the usual terminal configuration process without specifying timing (line 126). This establishes neither immediate application nor a change in actual delay. December adds Giving > Nonprofit library to the earlier Customer Area directions while retaining the country and industry filters and onboarding requirement (2026-09-15, lines 73–81, and 2026-12-27, lines 75–83). The inactive start, irreversible end and configurable screen timeouts remain unchanged. Neither guide equates timeout with an explicit Cancel action. Both describe Not now as the shopper’s choice to skip donating (2026-09-15, lines 107–122, 168, 180, and 2026-12-27, lines 109–124, 170, 182).

## Related

- [[adyen]] · [[adyen-giving]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide covers Giving at a payment terminal after an in-store purchase. The shopper can make a **separate donation transaction** using the same payment method as the original purchase; the nonprofit is the donation beneficiary, and Adyen says it settles the full donation amount directly to the nonprofit's bank account while covering fees. The merchant selects an onboarded nonprofit and participating merchant accounts/stores in a Customer Area campaign, then the terminal offers eligible shoppers a donation. The 2026-09-15 snapshot lists `last_modified` 2025-04-07. This is the POS Terminal API or standalone route; online Giving's Web Components, Sessions and Advanced-flow implementations have separate evidence.

### Key takeaways · 2026-09-15

- A campaign starts **inactive** after creation; it must be started, and an ended campaign cannot be restarted. The nonprofit must already be onboarded or selected from Adyen's pre-approved library; availability is constrained by the participating legal entities and regions. Viewer and manager Customer Area donation roles have distinct campaign permissions and do **not** grant access to payment information. Campaign edits/state changes reach terminals on the next maintenance call, usually overnight.
- The base terminal-software requirement is **1.109 or later**, with model and option gates at 1.110 or later; the terminal table adds a **1.124** gate for combined round-up plus fixed amount in one-step and a **1.125** one-step gate for SFO1. Use the exact terminal/model row. Region, currency, nonprofit and original payment method also constrain prompting; the source says gift-card payments do not prompt. Its POS method table does not imply ecommerce Giving support.
- The campaign can prompt automatically after a payment, including standalone, or a Terminal API merchant can ask through `AskGiving` in `SaleData.SaleToAcquirerData` after contacting Support for that option. The **one-step** shopper interaction needs one card presentation and displays purchase and donation together, but still comprises two transactions. The **two-step** interaction needs a second card presentation, supports more listed methods and lets a Terminal API POS retrieve the donation response for a receipt. Fixed amount, round-up and combined donation types have campaign/model qualifications.
- The purchase `PaymentResponse` does not itself report the donation outcome because the terminal initiates the separate donation transaction. In the two-step flow, its `AdditionalResponse` supplies `adyen_giving_sale_id` and `adyen_giving_service_id` for a later `TransactionStatusRequest`; using `AdyenGiving` without the donation service ID selects the latest donation on that terminal, while the service ID targets a particular donation. This response retrieval is available only for two-step. The Adyen Giving merchant webhook with `eventCode: DONATION` reports donation outcome and `originalReference` links it to the original purchase; the shown success payload is a TEST example.
- Donations cannot complete while internet is down, even if offline purchase payments are enabled: the terminal may still prompt, but shows the donation as declined while the offline purchase follows its own processing path. This guide does not state a POS donation refund mechanism or that a purchase refund automatically reverses its separate donation.

### Detail locators · 2026-09-15

- `## Requirements`, `## How it works`, `## Nonprofit organizations` — POS integration, roles/webhooks, onboarded nonprofit and campaign/store choices, supported-scope gates.
- `## Donation campaigns` — company-account Customer Area setup, inactive-to-started lifecycle, irreversible end, terminal maintenance timing.
- `## Donation options` — automatic versus request-triggered moment, one/two-step interaction, gift-card/offline behavior and fixed/round-up choices.
- `## (Optional) Ask for a donation through a payment request` — Terminal API `AskGiving` formats and `AdditionalResponse` identifiers; JSON/Java are examples, not SDK-version proof.
- `## (Optional) Get the two-step donation response` — `TransactionStatusRequest` and `RepeatedMessageResponse.PaymentReceipt`; omitted service ID selects latest terminal donation.
- `## Giving webhook` — merchant `DONATION` event, `success`, `originalReference` and example payload.
- `## Supported terminals and donation options`, `## Supported regions and currencies`, `## Supported payment methods and flows` — model/software, nonprofit-region/currency, method and one/two-step tables; Apple Pay/Google Pay one-step requires a supporting card in the wallet, Cartes Bancaires in-person requires a French nonprofit, and Singapore fundraising requires a local nonprofit.

### Related · 2026-09-15

- Company: [[adyen]]
- Giving concept, including separately evidenced online flows: [[adyen-giving]]
- POS message and status-request context: [[adyen-terminal-api]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/donate/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/donate/2026-09-15|2026-09-15 Adyen POS Giving guide snapshot]]

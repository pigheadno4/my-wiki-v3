---
title: "Dynamic in-person surcharge | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/in-person-payments/surcharge/dynamic"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/platforms/in-person-payments/surcharge/dynamic/2026-12-27.md"
  - "adyen/docs/platforms/in-person-payments/surcharge/dynamic/2026-09-15.md"
tags: [adyen, platforms, in-person-payments, surcharge, terminal-api, split-payments]
---

## Overview

The December 27, 2026 Adyen for Platforms guide covers dynamic in-person surcharges through Terminal API on payment terminals running software 1.118 or later. The platform obtains the surcharge from its own calculation system or a third party, then submits the payment request directing the entire surcharge to one of its user's balance accounts (lines 21–31, 59–61, 242–260).

## Key takeaways

Enable issuer-country or region identifiers in responses and webhooks and ask Adyen Support to enable single tap. Standard webhooks carrying surcharge data in AUTHORISATION are recommended (lines 34–37).

Adyen recommends card acquisition for calculation inputs. The guide suggests considering skipping it in Australia and says Mobile solutions lack acquisition support. The documented payment request still requires the acquisition timestamp and transaction ID. No alternative is explained (lines 49–61, 105, 210–214, 381–382).

Customers can accept the surcharge or cancel. Mobile solutions and integrations hiding the confirmation screen require alternative disclosure. Check the settings response and allow time for changes to take effect on the terminal (lines 63–99).

Send surchargeFee in ordinary currency units alongside a Surcharge split in SaleData.SaleToAcquirerData. Base64-encoded JSON requires a string fee. RequestedAmount excludes surcharge, gratuity and adjustments (lines 242–265, 317, 378–382). After customer acceptance and successful payment, TotalFeesAmount reports the surcharge and AuthorizedAmount includes it (lines 63–67, 423–436, 453–478).

> [!warning] Contradiction
> Conflict in the historical summary and worked examples. The overview based on 2026-09-15 incorrectly implied that a third-party calculator could also submit the payment request. The platform obtains the calculation from its own system or a third party and then submits the Terminal API payment request in both captures (2026-09-15 lines 57–59, 234–241, 354–378 and 2026-12-27 lines 59–61, 238–245, 358–382). The historical locator for confirmation-screen credential roles incorrectly points to 2026-09-15 lines 67–95. Those lines describe configuration. The required Management API terminal settings roles appear at 2026-09-15 lines 30–31 and 2026-12-27 lines 32–33.
>
> On 2026-09-15, the guide described the settings returned after PATCH (lines 73–95). On 2026-12-27, it explicitly directs the platform to check the response and warns that new settings take time to take effect on the terminal (lines 75–99). The response alone cannot establish immediate activation. Neither capture specifies a waiting period.
>
> Both captures retain alternative disclosure for Mobile solutions or a hidden screen, the Australian qualification about skipping acquisition, Mobile's lack of acquisition support and the documented payment request's required acquisition reference (2026-09-15 lines 47–65, 377–378 and 2026-12-27 lines 49–67, 381–382). Both payment examples show an acquisition timestamp beginning 026- although the corresponding acquisition response begins 2026-. Use the returned timestamp and transaction ID (2026-09-15 lines 167–168, 377–378, 410–411 and 2026-12-27 lines 171–172, 381–382, 414–415). Both require the entire surcharge to go to one of the platform user's balance accounts (2026-09-15 lines 251–256 and 2026-12-27 lines 255–260). The unchanged paymentMethod=mc row illustrates a brand or scheme identifier and establishes no payment-method eligibility (2026-09-15 lines 215–226 and 2026-12-27 lines 219–230).

## Related

- [[adyen]] · [[adyen-surcharging]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] for Platforms guide explains dynamic **in-person** surcharging: the platform or a third-party service calculates a surcharge from transaction and card details, then sends the amount in a Terminal API payment request with split instructions that book the surcharge to one of its user's balance accounts. It is a dated integration guide, not evidence of account enablement, compliant pricing, authorization, booking, payout, or bank receipt. See [[adyen-platforms]] and [[adyen-surcharging]]; the online card pilot and general point-of-sale guides are separate routes.

### Key takeaways · 2026-09-15

- **Scope and prerequisites.** The page requires a Terminal API integration with payment terminals on software **1.118 or later**, in addition to its linked Platforms in-person and surcharge requirements. Before starting, it says to enable issuer-country/region identifiers in API responses and webhooks and ask Adyen Support to enable single tap. It recommends Standard webhooks with surcharge data in `AUTHORISATION`; live Management API terminal-settings calls have rate limits. These requirements do not prove a specific account's support or eligibility. [Raw: Requirements, lines 23–35]
- **Calculation and disclosure.** A Terminal API card-acquisition response supplies details such as brand, funding source, issuer country and transaction amount/currency for the platform's or third party's calculation. The guide recommends card acquisition, says an Australian flow can consider skipping it, and says Mobile solutions currently do not support card acquisition. Its worked payment path nevertheless requires a `PaymentData.CardAcquisitionReference`; it does not explain how to satisfy that reference when acquisition is skipped. The customer can accept the Adyen surcharge confirmation screen or cancel; when it is hidden or a Mobile solution is used, another form of disclosure is required. Check applicable country, scheme and legal requirements; this snapshot is not a current surcharge-permission determination. [Raw: How it works, lines 37–65; Show or hide the confirmation screen, lines 67–95; 1. Make a card acquisition request, lines 97–234]
- **Payment and booking.** `SaleData.SaleToAcquirerData` carries both split instructions and `surchargeFee`. Add a `Surcharge` split item directed to the `balanceAccountID` of **one** of the user's balance accounts; the page says the surcharge cannot be split across several balance accounts. `surchargeFee` is separate from the split fields and uses ordinary currency units, **not minor units**. The guide accepts an ampersand-separated key-value string or Base64-encoded JSON; the JSON example uses a string for the fee. `PaymentTransaction.AmountsReq.RequestedAmount` remains the goods/services amount before surcharge, gratuity or other adjustment. The worked request references the card-acquisition response's `POIData.POITransactionID`. [Raw: 2. Add a surcharge and book it to your user, lines 236–261, 311–343, 354–378]
- **Keep amounts and evidence distinct.** In the worked USD 620 goods/services plus USD 6 surcharge example, `split.totalAmount` is 62000 minor units and does not add the payment-fee or surcharge split; `surchargeFee` is `6.00`. The example books USD 600 sale and USD 6 surcharge to a user's balance account, USD 20 commission to the platform's liable account, and deducts the payment fee from the user sale. These are illustrative instructions, not observed bookings. For an accepted payment, the guide maps `TotalFeesAmount` to surcharge and `AuthorizedAmount` to original plus surcharge, while `AdditionalResponse.surchargeAmount` and `posAuthAmountValue` use minor units. The sample payment-request timestamp at raw line 410 starts `026-` while the acquisition response uses `2026-`; use the specified response timestamp/ID fields rather than copying that sample as a validated payload. [Raw: lines 263–270, 419–480]

### Detail locators · 2026-09-15

- Raw `Requirements` and `How it works` (lines 23–65): integration/version, identifiers, single tap, calculation, Mobile and disclosure boundaries.
- Raw `Show or hide the confirmation screen` (lines 67–95): `surcharge.askConfirmation`, Management API scope and credential roles.
- Raw `1. Make a card acquisition request` (lines 97–234): Terminal API `CardAcquisitionRequest`, card details and response identifiers; missing identifiers route to the linked receive-identifiers guide.
- Raw `2. Add a surcharge and book it to your user` (lines 236–481): surcharge split destination, units/encodings, amount arithmetic, response fields and illustrative payloads.

### Related · 2026-09-15

- [[adyen-platforms]] — platform/user balance-account context
- [[adyen-surcharging]] — surcharge methods and compliance boundary
- [[adyen-terminal-api]] — Terminal API message architecture
- [[source-adyen-docs-point-of-sale-surcharge-dynamic]] — separate general POS dynamic-surcharge guide
- [[source-adyen-docs-platforms-online-payments-surcharge]] — separate Platforms online-card pilot

## Raw Sources

- [[raw/adyen/docs/platforms/in-person-payments/surcharge/dynamic/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/in-person-payments/surcharge/dynamic/2026-09-15|Adyen Platforms dynamic in-person surcharge — collected 2026-09-15]]

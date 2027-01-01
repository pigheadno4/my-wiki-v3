---
title: "Adyen Titres-restaurant payment method overview"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/titres-restaurant"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/titres-restaurant/2026-12-27.md"
  - "adyen/docs/payment-methods/titres-restaurant/2026-09-15.md"
tags: [adyen, titres-restaurant, meal-vouchers, france, conecs, prepaid-cards]
---

## Overview

Adyen’s 2026-12-27 Titres-restaurant overview describes French prepaid meal-voucher cards that employers provide to employees for food and beverages. The guide gives a daily spending limit of EUR 25. Shoppers can pay any amount above that limit with another payment method. The cards cannot be used on Sundays or public holidays (line 19).

## Key takeaways

Merchants must activate each voucher they want to accept before processing it. The guide directs merchants to the France section of Meal vouchers in Europe for supported vouchers and activation steps. It also points to meal-voucher best practices (lines 25–29).

The FR/EUR feature table lists a direct prepaid and gift card flow. It marks separate captures as supported and recurring payments, full refunds, partial and multiple partial refunds, partial and multiple partial captures, and chargebacks as unsupported (lines 21–23).

The integration choices are Adyen’s Web UI, prebuilt iOS UI, API-only integration with a merchant-built website or app UI, and in-person payments through the Terminal API gift card guide (lines 31–55). These routes do not establish which issuers each channel supports.

> [!info] Documentation changes
> On 2026-09-15, the overview listed Bimpli, Sodexo and Up Déjeuner for online payments and Edenred for in-person payments, and described all meal-voucher cards as co-badged with Conecs (line 21). It required official authorization from the Mealvoucher National Comission and a separate contract with each chosen issuer. The commission supplied a Carte de domiciliation CONECS with the merchant’s CONECS MID (lines 27–34). On 2026-12-27, the overview requires activation of each chosen voucher, directs merchants to the France section of Meal vouchers in Europe for supported vouchers and activation steps, and adds a best-practices reference (lines 25–29). The revised overview does not establish whether issuer coverage, co-badging or individual prerequisites changed. The spending and calendar restrictions, option to pay the remainder separately, feature matrix and integration choices remain unchanged (2026-09-15 lines 19, 23–25 and 36–60, 2026-12-27 lines 19, 21–23 and 31–55).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen|Adyen]] payment-method overview, fetched 2026-09-15 and marked **last modified 2023-06-21**, describes French Titres-restaurant meal-voucher prepaid cards. Employers provide the cards to employees for food and beverages. The captured page states a **EUR 25 daily spending limit**, says any excess purchase amount may be paid with another method, and says the cards cannot be used on Sundays or public holidays. These are historical page claims, not verified current legal or issuer rules. See [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Issuer/channel distinction:** The page lists **Bimpli, Sodexo and Up Déjeuner** meal vouchers for online processing with Adyen, and **Edenred** for in-person processing. It says all meal-voucher cards are co-badged with **Conecs**. Do not infer online Edenred support or in-person support for every named online issuer from this overview.
- **Captured feature matrix:** The single row describes direct prepaid/gift-card payments in **FR/EUR**. It marks **separate captures supported**. Recurring, full/partial/multiple partial refunds, partial/multiple partial captures and chargebacks are marked unsupported. This matrix is a 2023-modified documentation snapshot, not account-specific eligibility or a guarantee of a particular issuer's current behavior.
- **Activation:** Before integration, the page says the merchant needs official authorization from the Mealvoucher National Comission, which provides a *Carte de domiciliation CONECS* and CONECS MID. A **separate contract with each issuer** to be accepted is also required; its activation steps name Bimpli, Sodexo and Up Déjeuner. The source's spelling of the commission is retained as written; current authorization criteria require fresh verification.
- **Integration routes:** The page links Web, iOS and API-only child guides, plus an in-person Terminal API gift-card route. Those links are navigation, not evidence that every issuer or merchant account is enabled on every channel.

### Detail locators · 2026-09-15

- Method identity, historical daily limit, split remainder and Sunday/holiday restriction: pinned raw lines 15–19. Issuer/channel and Conecs statements: line 21.
- FR/EUR direct prepaid/gift-card feature matrix: lines 23–25. Authorization, CONECS MID and issuer-contract steps: lines 27–34. Web, iOS, API-only and in-person routes: lines 36–60.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider integration concept

## Raw Sources

- [[raw/adyen/docs/payment-methods/titres-restaurant/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/titres-restaurant/2026-09-15|Titres-restaurant overview, fetched 2026-09-15]]

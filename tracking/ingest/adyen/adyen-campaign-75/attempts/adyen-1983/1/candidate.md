---
title: "Convert the currency of a refund | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/online-payments/currency-conversion/refunds"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/online-payments/currency-conversion/refunds/2026-12-27.md"
  - "adyen/docs/platforms/online-payments/currency-conversion/refunds/2026-09-15.md"
tags: [adyen, platforms, online-payments, currency-conversion, refunds, pilot]
---

## Overview

The 2026-12-27 Adyen for Platforms guide describes a limited-availability currency conversion pilot. Processes and documentation may change. Contact Adyen about participation (lines 19–20). When refunding a payment that involved conversion, the platform can convert again so the customer receives the original processing currency. In the example, the platform debits its user in CZK and credits the customer in PLN. Adyen applies the prevailing exchange rate plus a conversion markup (lines 24–26).

## Key takeaways

Rate changes and markup can leave a difference between the reconverted settlement amount and the original processing amount. The guide calls this the remainder. It describes a rate increase between payment and refund as producing a positive remainder and a decrease as producing a negative one. Same-day remainders are usually negative (2026-12-27, lines 30–32).

The platform can add a split item of type Remainder to its refund request to book the difference to its user or itself. Without booking instructions, the platform’s liable balance account receives the remainder. Adyen recommends the item for per-transaction reconciliation in the Balance Platform Accounting Report (lines 34–36).

The wiki flags a conflict. The Your platform description says to book the remainder to the customer, while the booking instructions and route labels offer only user or platform booking (lines 34, 40–48).

> [!warning] Contradiction
> Conflict in both captures. The Your platform description names the customer, although the body and next-step choices name the user or platform (2026-09-15, lines 32, 38–46 and 2026-12-27, lines 34, 40–48). The wiki treats this as inconsistent navigation, with no evidence of a third booking choice. The 2026-10-18 wiki summary at line 19 went beyond the September overview by specifying the user’s balance account. Both captures say the platform can book to its user and explicitly identify only the default account as the platform’s liable balance account (2026-09-15, line 32 and 2026-12-27, line 34). September described same-day remainders as usually negative (line 30). December retains that qualification and adds that a rate increase between payment and refund produces a positive remainder and a decrease produces a negative one (lines 30–32). Pilot status, conversion direction, markup and the reconciliation recommendation remain unchanged (2026-09-15, lines 19–26, 34 and 2026-12-27, lines 19–26, 36).

## Related

- [[adyen]] · [[adyen-currencies-and-fx]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-last-modified [[adyen]] for Platforms overview, captured 2026-09-15, describes a **limited-availability pilot** for converting a refund so a customer can receive it in the original payment, or **processing**, currency while the user's amount is debited in the **settlement** currency. In its illustration, the customer paid PLN and the user received CZK; a refund debits the user in CZK and credits the customer in PLN. Adyen says conversion uses the prevailing exchange rate plus a conversion markup. This page does not establish current pilot access, a guaranteed rate, refund execution, or bank receipt. [[adyen-currencies-and-fx]] [[adyen-platforms]]

### Remainder and booking choice · 2026-09-15

- Because exchange rates move and Adyen applies a markup, reconverting the settlement-currency refund amount may not equal the processing-currency amount originally paid. The difference is the **remainder**. The page says a same-day refund remainder is *usually* negative, not invariably so. The PLN/CZK figures are an illustration, not a rate or exact refund promise. See raw lines 24–30.
- A refund request can include a split item with `type: Remainder` to book that leftover amount to the user's balance account or the platform. If the request does not specify the remainder booking, it goes to the platform's liable balance account. Adyen recommends including the item for per-transaction reconciliation in the Balance Platform Accounting Report; this is advice, not a stated mandatory request field. This overview does not give the child routes' request shapes, rate adjustment details, or an outcome webhook. See raw lines 32–34.
- **Pinned navigation conflict:** the next-step label **Your platform** at raw line 44 points to the platform route, but its description at line 46 says to book the remainder “to the customer.” The body at line 32 instead offers user or platform booking and says the default is the platform liable account. Treat the line-46 description as inconsistent navigation text, not a third remainder destination; use the relevant child guide for implementation details. See raw lines 32 and 36–46.

### Detail locators · 2026-09-15

- **Pilot availability and change warning:** raw lines 19–20.
- **Original processing currency, user settlement currency, prevailing refund FX rate and markup:** raw lines 24–26.
- **Remainder cause, usual same-day sign, optional split choice, liable default and reconciliation recommendation:** raw lines 28–34.
- **User/platform next-step routes and conflicting customer description:** raw lines 36–46.

### Related · 2026-09-15

- [[adyen-currencies-and-fx]]
- [[adyen-platforms]]
- [[source-adyen-docs-platforms-online-payments-currency-conversion-refunds-your-user]] — separate user-booking route
- [[source-adyen-docs-platforms-online-payments-currency-conversion-refunds-your-platform]] — separate platform-booking route

## Raw Sources

- [[raw/adyen/docs/platforms/online-payments/currency-conversion/refunds/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/online-payments/currency-conversion/refunds/2026-09-15|Adyen Platforms refund currency-conversion overview — collected 2026-09-15]]

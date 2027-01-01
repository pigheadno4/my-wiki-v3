---
title: "Bizum for API only"
type: source
date_ingested: 2026-10-26
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/bizum/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/bizum/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/bizum/api-only/2026-09-15.md"
tags: [adyen, bizum, api-only, online-payments, redirect]
---

## Overview

The December 27, 2026 guide covers adding Bizum to an existing Web API-only Advanced flow that handles redirects. Activate Bizum to obtain a MID and Terminal ID and add it in Customer Area. The shopper selects Bizum on the merchant’s form, which requires no extra fields (lines 25–43).

## Key takeaways

For /paymentMethods, specify countryCode ES and amount.currency EUR (lines 47–54). For /payments, supply a unique alphanumeric reference of 4–125 characters. The printed regex has a stray closing parenthesis and the example placeholder contains underscores. The overview mentions purchase items, but the parameter table specifies no item fields (lines 38, 457–489).

Have the shopper’s browser POST action.data as form-encoded key-value pairs to action.url. Never include API keys or other sensitive information in that redirect. On return, POST the URL-decoded result as details.redirectResult to /payments/details (lines 922–986).

Display the returned resultCode. Authorised means the shopper completed the payment and it was sent to the bank for processing. Receipt of funds is not guaranteed. Manual capture still requires capture. For Pending, Received or no return, await the AUTHORISATION webhook. On success true, notify the shopper and proceed. On false, cancel the order and report failure (lines 1482–1500).

Tests use telephoneNumber 700 000 000. Amounts below 10 authorize and above 15 are refused. Outcomes from 10 through 15 are unspecified (lines 1502–1515).

> [!warning] Contradiction
> Conflict between the 2026-09-15 redirect example, which included an x-api-key header (lines 686–707), and the 2026-12-27 instruction, which explicitly prohibits sensitive information in the shopper’s browser POST and removes that header from the example (lines 943–965). Do not copy the September header into the redirect. December still shows API keys on the separate Checkout API requests (lines 63–66, 472–475, 978–980). Both redirect examples show a JSON-shaped body despite the continuing requirement for form-encoded key-value pairs. The September summary’s description of older details libraries applies only to those examples. September showed Java v40.0.1 for payments and v27.0.0 for details (lines 378, 731). December labels both latest examples v38.0.0 to latest and includes an earlier v27.0.0 to v37.0.0 details example (lines 494, 991, 1257). September’s curl, Java and Python discovery examples included amount.value and shopperLocale (lines 64–72, 91–99, 258–266). December’s latest curl example retains both, Java omits both and Python places value outside amount and omits shopperLocale (lines 68–76, 102–108, 280–287). These differences establish no new field requirements. The Web API-only prerequisites, ES/EUR discovery, reference rule, return handling, webhook outcomes, manual capture condition and test thresholds remain unchanged (2026-09-15 lines 23–52, 343–349, 709–711, 956–989 and 2026-12-27 lines 25–54, 457–463, 967–969, 1482–1515). Both captures describe Authorised as submission to the bank for processing, without confirming that processing has begun or guaranteeing receipt of funds (2026-09-15 line 964 and 2026-12-27 line 1490).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 Bizum guide adds the method to an existing Web API-only Advanced-flow integration. It covers method discovery, a Bizum `/payments` request, a POST redirect, `/payments/details` after return, and shopper-facing result handling. It is a documentation snapshot, not evidence of current merchant eligibility or a completed live transaction. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The existing integration must handle `action.type: redirect`. The guide directs activation to obtain a MID and Terminal ID and adding Bizum in Customer Area before starting (raw lines 23–30).
- For `/paymentMethods`, specify `countryCode: ES` and `amount.currency: EUR` to include Bizum in the response (lines 45–52). The response showing `type: bizum` is an example (lines 330–341), not a promise for every account.
- The form section states no additional fields are required (lines 39–43). The Bizum `/payments` section marks a unique alphanumeric `reference` of 4–125 characters required (lines 343–350); its example uses `paymentMethod.type: bizum` and a `returnUrl` (lines 351–373).
- The `/payments` response includes a redirect action (lines 661–684). The guide says to POST to `action.url` with action `data` key-value pairs using `x-www-form-urlencoded`, then send the URL-decoded `redirectResult` to `/payments/details` after the shopper returns (lines 686–711).
- Use the `/payments/details` `resultCode` for the shopper display, while the AUTHORISATION webhook conveys the asynchronous outcome; when the shopper does not return, wait for webhooks (lines 942–974). `Pending` or `Received` means the final result is unknown, and `Authorised` is described as sent to the bank for processing; manual capture still requires capture (lines 960–966).

### Detail locators · 2026-09-15

- Integration requirements and flow: raw lines 19–43.
- Discovery request, ES/EUR conditions, sample Checkout v72 and library versions: raw lines 45–341.
- `/payments` parameter table and examples: raw lines 343–657. The table prints a reference regex ending `$)`; use the prose length/character condition and verify the expression before implementing it.
- Redirect action, POST and details request: raw lines 659–940. The `/payments/details` examples use older library versions than the earlier `/payments` examples (for example Java v27.0.0 versus v40.0.1); they do not establish one combined library recipe.
- Results, webhook actions and test fixtures: raw lines 942–989. Test guidance names `telephoneNumber: 700 000 000`, although the form section says no additional fields and the displayed `/payments` request omits it. The test amounts have stated outcomes only for less than 10 and more than 15; the page gives no outcome for the interval between them.
- Source wording conflict: “How it works” says the payment request includes additional information about intended purchase items (raw line 36), but the method-specific `/payments` parameter table lists only `reference` (lines 343–350). Do not infer an item schema from this page.

### Related · 2026-09-15

- [[adyen-online-payments]] — main Adyen online-payments concept and route.

## Raw Sources

- [[raw/adyen/docs/payment-methods/bizum/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/bizum/api-only/2026-09-15|Bizum for API only, captured 2026-09-15]]

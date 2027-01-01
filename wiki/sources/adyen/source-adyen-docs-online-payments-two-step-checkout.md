---
title: "Adyen Docs: Two-step checkout"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/two-step-checkout"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/online-payments/two-step-checkout/2026-12-27.md"
  - "adyen/docs/online-payments/two-step-checkout/2026-09-15.md"
tags: [adyen, online-payments, two-step-checkout, web, advanced-flow]
---

## Overview

Adyen’s December 27 guide covers Web Drop-in and Components for both Sessions and Advanced flows. The steps depend on the integration’s flow and Web version. Each requires the Checkout webservice role. For methods that use review, selecting Continue with valid details triggers global `onReview` without submitting payment. The merchant stores the payment data on the server or in the shopper’s browser and opens the review page (lines 21–44, 85–101, 362–365, 406–424, 682–684, 725–741, 981–983, 1024–1042).

## Key takeaways

In Sessions, reuse the original session ID in the same browser. On Pay, pass stored data and any extra request parameters to `checkout.processPayment()`. Reviewed methods bypass `beforeSubmit`. Mount additional actions through `onAction` and handle completion or failure (lines 140–160, 193–216, 464–484, 517–540).

In Advanced, Pay triggers the merchant server’s POST `/payments`. Stored data expires after one hour. Using expired data fails and requires restarting checkout. Mount any returned action with `checkout.createFromAction()` or display the result if there is no action (lines 710–716, 805–854, 1009–1015, 1107–1156).

Some methods bypass review. An insufficient-balance gift card is charged at checkout, leaving an order for the remainder (lines 286–309, 606–629, 915–938, 1213–1236).

> [!warning] Contradiction
> Conflict with the earlier Advanced-only description of this guide. On 2026-09-15, lines 27–35, 39–43 and 68–113 required Advanced flow, hid the default Pay button and used merchant validation, server storage and a custom control also invoked through `onEnterKeyPressed`. On 2026-12-27, lines 21–29, 41–44, 85–101, 362–365, 406–424, 682–684, 725–741, 981–983 and 1024–1042 cover Sessions and Advanced for both Web integrations. For methods using review, the SDK validates on Continue and supplies payment data through `onReview`. Either server or browser storage is documented. The payment method is an example of information to display, not a required field on the review page (lines 23–27). Sessions now has separate same-browser submission instructions using `checkout.processPayment()` (lines 146–150, 193–216, 470–474, 517–540). Advanced still uses `/payments` on Pay, retains the one-hour expiry and restart rule, and distinguishes responses with and without an action (2026-09-15 lines 78, 127–145 and 2026-12-27 lines 805–854, 1107–1156). The Checkout webservice role and optional card display remain. September’s registration instruction applied only to Web Drop-in v6 or later imported with individual methods (2026-09-15 lines 27–28, 117–125, 148–157). December’s examples do not establish that this requirement was removed or that every Web version supports the new instructions (2026-12-27 lines 29, 165–187, 222–256, 812–841, 877–911).

## Related

- [[adyen]] · [[adyen-online-payments]] · [[adyen-review-page-checkout]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs page describes a two-step checkout for Web Drop-in or Components using the Advanced flow: after the shopper supplies payment details, the merchant sends them to an additional review page and makes the `/payments` request only when they select **Pay** there. The review page is a pre-payment user-interface step, not evidence that a payment has already been submitted, authorized, captured, or completed. See [[adyen]] and [[adyen-online-payments]].

This unversioned page documents a merchant-built Advanced-flow pattern. [[adyen-review-page-checkout]] separately covers the version-qualified SDK `onReview` lifecycle, including Sessions submission through `processPayment`; the two mechanisms and their payment-method support must not be treated as equivalent.

The captured guide requires an Advanced-flow integration and a Checkout webservice role. It is an unversioned webpage snapshot, not proof of current payment-method support, merchant eligibility, account configuration, or successful execution.

### Key takeaways · 2026-09-15

- The checkout page hides the default Pay button with `showPayButton: false`, validates the shopper's input through a custom control, stores the selected Drop-in or Component payment data on the merchant server, and redirects the shopper to the review page. The raw includes separate stored-data expressions for Drop-in and Components and an `onEnterKeyPressed` example.
- Stored payment data expires after one hour. A later `/payments` request fails, and the shopper must restart checkout from the beginning.
- On the review page, selecting **Pay** triggers `/payments` with the stored data. Response handling must distinguish a response with an `action`, which requires additional front-end actions, from one without an `action`, for which the integration handles the final state; both routes then obtain the payment outcome through the integration.
- Creating the review-page checkout instance has a version/import qualification: only Web Drop-in v6 or later imported with individual payment methods requires registering the methods used in Drop-in.
- For cards, optional `onBrand` and `onFieldValid` events can provide the detected brand and last four digits for review-page display. Event details and examples remain at the raw locator below.

### Detail locators · 2026-09-15

- `## Requirements`, lines 21–29 — Advanced-flow Web Drop-in/Components prerequisite and Checkout webservice credential role.
- `## How it works`, lines 30–35 — four-step checkout-to-review-to-`/payments` sequence.
- `## Modify your checkout page`, lines 37–113 — `showPayButton`, custom validation, Drop-in/Component data selection, one-hour expiry, redirect, and Enter-key callback.
- `## Implement a review page`, lines 115–146 — checkout creation, conditional v6 method registration, `/payments`, and response handling with or without `action`.
- `## Show additional information for cards`, lines 148–157 — optional card-brand and last-four-digit events.

### Related · 2026-09-15

- [[adyen]] — provider page.
- [[adyen-online-payments]] — provider-level online-payments architecture and source routes.
- [[adyen-review-page-checkout]] — separately version-qualified SDK `onReview` and Sessions lifecycle; not an assertion that it is equivalent to this manual Advanced-flow pattern.
- [[source-adyen-docs-online-payments-web-best-practices]] — separate Web guidance, including payment-method-specific custom-button restrictions not stated on this two-step-checkout page.

## Raw Sources

- [[raw/adyen/docs/online-payments/two-step-checkout/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/two-step-checkout/2026-09-15|Adyen Docs — Two-step checkout (2026-09-15 snapshot)]]

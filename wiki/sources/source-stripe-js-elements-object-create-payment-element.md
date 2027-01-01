---
title: "Stripe.js ordinary Payment Element factory"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/elements_object/create_payment_element"
raw_files:
  - "stripe-js-elements-object-create-payment-element-2026-12-29.md"
  - "stripe-js-elements-object-create-payment-element-2026-11-07.md"
tags: [stripe, stripe-js, elements, payment-element, billing-details, wallets, apple-pay]
---

## December 29, 2026 · Create the Payment Element

Browser code calls `elements.create('payment', options)` on a Stripe.js Elements group to create a Payment Element instance. Set `layout` to `'auto'` to let Stripe select the layout, or choose `'accordion'` or `'tabs'`.

- Passing a layout type alone uses its associated defaults. With `defaultCollapsed` undefined, Stripe chooses the experience it expects to convert best. Radios, spacing, visible item count and logo position apply only to accordion. The default limit is five methods before “More”. Set `visibleAccordionItemsCount` to `0` to show all available methods.
- Supply billing data disabled with `never` to `stripe.confirmPayment` or Stripe will reject the payment. Optional address fields omitted by `if_required` need no resubmission. Disabling address collection can adversely affect authorization rates and network fees for users on network cost plus pricing.

November 7, 2026 listed `'accordion'` and `'tabs'` as layout presets. December 29, 2026 also documents `'auto'` for Stripe-selected layout. Both use the selected layout’s defaults when only its type is supplied (both line 17). For Apple Pay deferred requests, both require `freeCancellationDate` and `freeCancellationDateTimeZone` together if either is set. December clarifies that the zone uses a tz database name and gives examples (November lines 258–261, December lines 258–263).

Evidence — [[raw/stripe-js-elements-object-create-payment-element-2026-12-29|Create the Payment Element, December 29]] · Create the Payment Element, lines 7–44 for creation and layout, 92–129 for billing collection and confirmation, and 247–263 for Apple Pay deferred requests.

Related — [[stripe]] · [[stripe-elements]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] browser reference documents `elements.create('payment', options)` on an ordinary [[source-stripe-js-elements-object|Elements group]]. For Checkout Sessions, use the separate [[source-stripe-js-custom-checkout-create-payment-element#Checkout Elements factory|Checkout SDK Payment Element factory]] reference.

- [[raw/stripe-js-react-stripe-js-elements-payment-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — payment element.

## Layout and initial values

- Layout accepts an accordion or tabs preset, or an options object. Radio controls, spaced items, visible item count and logo position are accordion-specific. Five items are visible by default and zero disables the “More” limit. See lines 16–44.
- `defaultValues.billingDetails` prefills applicable contact and address fields. Method-specific defaults include an iDEAL bank from the documented list and a PayTo PayID preference that leaves the BSB/account number toggle available. For a co-branded card, the first matching entry in the preferred network list becomes the default. The business name can populate mandate text. See lines 45–84.
- `paymentMethodOrder` arranges types on the associated PaymentIntent. Available types absent from the list follow the specified types. Listed types absent from the Intent are ignored. See lines 85–91.

## Billing fields and wallet contact

Top-level `fields.billingDetails` applies to all methods. A supported method's `fields[method].billingDetails` can override it. Supply data disabled through `never` to `stripe.confirmPayment` or the capture warns the payment will be rejected. Address mode `if_required` collects the necessary minimum and needs no reinjection for optional address fields it omits. The archived reference also flags potential authorization-rate and network-fee effects of disabling address collection for network cost plus pricing users. See lines 92–175 and 272–345, and the [[source-stripe-payment-element-billing-details#The Three Modes|billing-details collection guide]].

`walletOptions.emailRequired` and `walletOptions.phoneNumberRequired` can collect wallet contact data independently of the Payment Element field settings. PayPal provides no phone number even when requested. Google Pay and Link return phone on a best-effort basis. In the documented Intent-backed display, Apple Pay and Google Pay availability uses `card`, a supported platform and an active card. The `wallets` display control can suppress individual listed wallets with `never`. See lines 115–122 and 197–225.

## Apple Pay requests and terms display

The `applePay` options pass recurring, deferred and automatic-reload requests through to Apple Pay. Deferred requests require both `freeCancellationDate` and `freeCancellationDateTimeZone` when either is specified. See lines 226–270.

`terms` controls whether the Element displays mandates or other legal agreements, with `auto` displaying them as needed and `never` hiding them. The archive cautions that Stripe agreement, policy, legal and scheme obligations still apply. See lines 176–196.

## Raw Sources

- [[raw/stripe-js-elements-object-create-payment-element-2026-12-29|December 29, 2026 · Create the Payment Element]]

- [[raw/stripe-js-elements-object-create-payment-element-2026-11-07|Ordinary Payment Element factory (2026-11-07)]]

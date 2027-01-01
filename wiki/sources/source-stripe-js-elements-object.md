---
title: "Stripe.js Elements object"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/elements_object"
raw_files:
  - "stripe-js-elements-object-2026-12-29.md"
  - "stripe-js-elements-object-2026-11-07.md"
tags: [stripe, stripe-js, elements, payment-element, express-checkout, payment-intents, setup-intents]
---

## December 29, 2026 · The Elements object

Browser code calls `stripe.elements(options)` to create and manage a group of Stripe Elements. Starting in Stripe.js `dahlia`, check the `elements.update()` result or `update-end` event for `error` before relying on changed options, since a failed update leaves Elements mounted and may have applied some changes.

- With an Intent, the Payment and Contact Details Elements require its `clientSecret`. Without an Intent, the Payment and Express Checkout Elements require `mode` and `currency`. Supply `amount` in payment or subscription mode and omit it in setup mode. Use up to eight digits in the smallest currency unit, with a minimum of 0.50 USD or equivalent. Subscription mode also accepts zero for coupons or free trials. Await `elements.submit()` before further operations to validate fields and collect required wallet data before confirmation.
- Updating `customerSessionClientSecret` through `elements.update()` clears the previous session's saved methods from the Payment Element and rerenders it with those associated with the new secret. `onBehalfOf` cannot be updated with Card Element. For Express Checkout with Amazon Pay or Klarna, use `stripe.createConfirmationToken()` instead of `stripe.createPaymentMethod()`.

On November 7, 2026, the Dahlia promise was described as resolving after application to all rendered Elements, and the event callback was `handler()` (lines 638–639, 1071–1078). On December 29, 2026, the reference documents a result object, `handler(event)` and possible partial changes on failure (lines 636–639, 1051–1061). Both captures require deferred `amount` for payment and subscription. December explicitly excludes setup (both line 150), narrows the update guidance for `captureMethod` to PaymentIntent (both line 676) and corrects the receiver for updating `customerSessionClientSecret` from `element.update()` to `elements.update()` (November line 1032, December line 1012).

Evidence — [[raw/stripe-js-elements-object-2026-12-29|The Elements object, December 29]] · December 29, 2026, lines 11–35, 65–70, 120–170, 630–639, 673–680, 1009–1012, 1047–1061 and 1069–1075.

Related — [[stripe]] · [[stripe-elements]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This November 7, 2026 chapter covers the [[stripe|Stripe]] browser `Elements` group created by `stripe.elements(options)`. The group creates and manages individual [[stripe-elements|Elements]] for ordinary web integrations. The [[source-stripe-js#Ordinary Elements|Stripe.js browser reference]] locates individual Elements and their instance methods, and the [[source-stripe-js-custom-checkout|Checkout Sessions browser SDK]] has its own entry points and actions.

## Create an Elements instance

- **With an Intent.** The Payment Element and Contact Details Element use the PaymentIntent or SetupIntent client secret. For SetupIntents using automatic payment methods, `currency` limits the Payment Element to Dashboard-enabled methods supporting that currency. The relevant CustomerSession client secret is a separate option for the Payment and Address Elements. Locale affects Stripe-rendered text and leaves wallet sheets and postal validation under their own rules. Address synchronization needs both address modes in the same group. See raw lines 11–64.
- **Without an Intent.** Deferred Payment and Express Checkout need `mode` and `currency`, and `amount` in payment or subscription mode. Subscription mode permits zero for coupons or trials. Positive amounts remain subject to the documented currency minimum. Match relevant future-use, capture and business-of-record options to the eventual Intent. The deferred factory lists `onBehalfOf` for Card Elements. See raw lines 120–178.

## Payment method configuration boundaries

- Ordinary Express Checkout uses [[source-stripe-js-confirmation-tokens-create-confirmation-token|createConfirmationToken]] for Amazon Pay or Klarna when the flow would otherwise call `createPaymentMethod`. In that PaymentMethod creation context the archive also limits card installments. Separately, the general deferred card installment flag, outside Dashboard-managed payment methods, requires `mode: 'payment'` and an explicit `allowedPaymentMethodTypes` list. Missing either returns an error. `paymentMethodCreation: 'manual'` is incompatible, and showing the plan selector depends on country and issuer support. See raw lines 65–70, 261–271, 574–579 and 783–793.
- Dashboard-registered custom methods use either `options` or its `payment` alias. The Intent-backed creation reference deprecates `externalPaymentMethodTypes` in favor of custom methods. The deferred and group-update allowed and excluded lists are separate controls. Brand and funding exclusions are client-side validation and cannot exclude all supported brands or types. See raw lines 71–112, 580–624 and 1033–1059.
- Ordinary Payment Element configuration has separate scope for the [[source-stripe-js-elements-object-create-payment-element|individual Element factory]]. Per-method group options, including reuse overrides, PayPal capture and Financial Connections permissions, are listed in raw lines 175–551 and 685–1019.

## Update Elements options

`elements.update(options)` changes options on the existing group. Starting in Dahlia, the returned promise resolves after the update has been applied to all rendered Elements. The `update-end` event also signals completion. The group option set does not allow updating `onBehalfOf` when used with Card Element. The archive places `customerSessionClientSecret` under `elements.update` but uses singular `element.update()` in the prose about clearing the previous session's saved methods and rerendering. The singular receiver is preserved as archive wording. See raw lines 632–680, 1025–1032 and 1067–1084, and the [[source-stripe-js#November 2026 Elements group update|dated group update section]].

## Fetch server updates and submit

- `elements.fetchUpdates` reads changes from the associated PaymentIntent or SetupIntent on an existing group and reflects them in the Payment Element. See raw lines 1086–1098.
- `elements.submit` validates form fields and collects required wallet data when creating Elements without an Intent. Await its promise before further operations. See raw lines 1100–1112.

## Related raw API references

- [[raw/stripe-js-elements-object-create-2026-11-07|Intent-backed creation reference]]
- [[raw/stripe-js-elements-object-create-without-intent-2026-11-07|Deferred creation reference]]
- [[raw/stripe-js-element-events-on-update-end-2026-11-07|Update-end event]]
- [[raw/stripe-js-elements-object-fetch-updates-2026-11-07|elements.fetchUpdates]]
- [[raw/stripe-js-elements-submit-2026-11-07|elements.submit]]

## Raw Sources

- [[raw/stripe-js-elements-object-2026-12-29|December 29, 2026 · The Elements object]]

- [[raw/stripe-js-elements-object-2026-11-07|Stripe.js Elements object (2026-11-07)]]

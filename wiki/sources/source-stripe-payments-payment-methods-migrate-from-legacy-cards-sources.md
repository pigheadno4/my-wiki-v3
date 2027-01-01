---
title: "Stripe — Migrate card payments from the legacy Cards or Sources APIs"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-methods/migrate-from-legacy-cards-sources"
raw_files:
  - "stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-12-29.md"
  - "stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-11-07.md"
tags: [stripe, payment-methods]
---

## December 29, 2026 · Migrate a card payments integration from the legacy Cards or Sources APIs

Replace direct `Charge` creation with `PaymentIntents`, manage cards with `PaymentMethods` and use `SetupIntents` to save cards without charging them. The December 29, 2026 guide described conversion of saved Cards and Sources as a private preview, separate from stopping new legacy creation.

- For an unmigrated Card or Source, pass its ID in the undocumented `PaymentIntent` `source` parameter and include the associated `customer` if attached. Neither Intent accepts legacy IDs in `payment_method`. Saving a new card requires a Customer and confirmation of a `SetupIntent` or a `PaymentIntent` with `setup_future_usage`. Detachment permanently prevents payment and reattachment (L54, L86–118, L242–255, L296, L350–357).
- For external authentication, supply `return_url` at confirmation or exclude redirect methods with `automatic_payment_methods.allow_redirects=never`. Without direct cardholder interaction, listen for `payment_intent.requires_action` or disable dynamic methods with `allowed_payment_method_types` before using `error_on_requires_action=true`. `SetupIntents` require handling `requires_action` even if canceled (L66–68, L193–205, L305).

> [!warning] Contradiction
> The November wiki chapter reported a default-source fallback in the PaymentIntent Create API reference. The December migration guide still directs integrations to pass `source` explicitly even for the Customer’s default (L118). The two guide captures alone do not establish the reference’s current fallback conditions.

November 7, 2026 said creating a `PaymentIntent` also created a `Charge` and advised server-only integrations to request an authentication error (L145–162). December 29, 2026 places Charge creation at confirmation and processing, adds webhook handling and the dynamic-method restriction, and distinguishes manual authorization from capture in its event map (L191–211, L222–236). Both retain explicit legacy source selection and private-preview conversion (November L92, L476–478, December L118, L429–431).

Evidence — [[raw/stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-12-29|Migrate a card payments integration from the legacy Cards or Sources APIs, December 29]] · L35–54 migration sequence, L56–160 new and legacy payments, L162–236 capture and events, L238–357 saving and detachment, L359–423 billing defaults and Connect cloning, L425–466 blocking, conversion and parameter maps

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described Stripe’s planned end of support for creating Cards or Sources, including through the Tokens API, and using them for payments. It covered moving from Charges to PaymentIntents, managing cards with PaymentMethods and saving cards without a payment through SetupIntents. Checkout Sessions could be a simpler alternative depending on the integration. Migration of existing Cards was still in private preview.

## Key takeaways and detail locators

- The guide advised switching payments first. For an unmigrated Card or Source, it used the undocumented PaymentIntent `source` parameter and required the `customer` ID if the instrument was attached. It said Card and Source IDs could no longer go in `payment_method` on either kind of Intent. For a SetupIntent using an unmigrated instrument that was not the Customer’s default source, it directed integrations to create a PaymentMethod from the corresponding Token. (L43–49, L58–64, L79, L329)

> [!warning] Contradiction
> The migration guide required explicit `source` selection even for the Customer’s default source (L92), conflicting with the fallback described in the PaymentIntent Create API reference. Its general Customer attachment requirement (L48) also needs qualification. The guide described automatic attachment on confirmation (L174) and showed a one-off payment without a Customer (L206–230). An already attached PaymentMethod required its Customer’s ID.

- For new cards, Stripe recommended dynamic payment methods or an explicit list of allowed types. To save a card during payment, the guide specified a Customer and `setup_future_usage` of `on_session` for reuse only with the customer present or `off_session` for reuse with or without them. Confirmation attached the PaymentMethod. A SetupIntent could validate or save a card without charging it. Neither Intent could use a PaymentMethod belonging to another Customer. (L172–204, L250–257, L294–329)
- Stripe discouraged handling raw card data and said doing so required PCI compliance. It recommended tokens or processes such as Elements. The guide identified `payment_method_data.card` as undocumented on both Intent types and placed cardholder information in `payment_method_data.billing_details`. Passing raw data to a PaymentIntent could not create a reusable legacy Card or Source. (L94–100, L204, L278–280, L331–345)
- In the legacy payment examples, `confirm=true` attempted immediate confirmation and required a `return_url`. Deferred capture used `capture_method=manual` and a later PaymentIntent capture request. For 3D Secure, server-only integrations without cardholder interaction could set `error_on_requires_action=true` on PaymentIntents. SetupIntents lacked that option and required handling `requires_action` even if the integration canceled the Intent. (L77, L118–147, L348–350)
- For a saved card, the guide required both IDs even when the PaymentMethod was the Customer’s invoice default. It recommended Intent-based attachment. A POST to the PaymentMethod detach endpoint permanently prevented further payments or reattachment to any Customer. The Customer’s `sources` omitted PaymentMethods. The card list used the `type=card` query filter on `GET /v1/customers/{id}/payment_methods`. (L352–400, L529–531)
- For mixed billing records, the guide gave first priority to the Invoice’s explicit `payment_method`, followed by Invoice defaults, Subscription defaults and Customer defaults, in that order. At each level the attached default PaymentMethod took precedence over `default_source`. The Customer field was `invoice_settings.default_payment_method`. (L404–414, L526–528)
- For Connect direct charges, the platform called the Payment Methods API with its platform key, the connected account ID in `Stripe-Account`, and the platform Customer and PaymentMethod IDs in the request body. Only the PaymentMethod was cloned. The copy had a new ID and changes did not synchronize. Reuse required a separate Customer on the connected account and attachment through a PaymentIntent or SetupIntent. (L454–470)
- The guide advised blocking new Card or Source creation in the Dashboard and monitoring errors. Enforcement could be disabled temporarily to fix remaining creation paths. Separately, the existing-Card migration tool was in private preview and was not generally available. Integrations could still stop creating legacy instruments and Charge-only payments. (L50–52, L472–478)
- After object migration, the guide directed integrations to find corresponding PaymentMethods through `metadata.migrated_to`, replace legacy property and default references, and stop setting `default_source` on new Customers, Subscriptions and Invoices. The parameter tables mapped creation, updates, payment, listing and retrieval. (L480–531)

## Related

- [[stripe]]
- [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-12-29|December 29, 2026 · Migrate a card payments integration from the legacy Cards or Sources APIs]]

- [[raw/stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-11-07|payments/payment-methods/migrate-from-legacy-cards-sources · 2026-11-07]]

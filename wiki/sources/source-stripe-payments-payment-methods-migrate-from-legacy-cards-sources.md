---
title: "Stripe — Migrate card payments from the legacy Cards or Sources APIs"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-methods/migrate-from-legacy-cards-sources"
raw_files:
  - "stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-11-07.md"
tags: [stripe, payment-methods]
---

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

- [[raw/stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-11-07|payments/payment-methods/migrate-from-legacy-cards-sources · 2026-11-07]]

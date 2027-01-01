---
title: "Stripe — Set up a restaurant for French meal vouchers with the Payment Locations API"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/set-up-restaurant-api"
raw_files:
  - "stripe-payments-meal-vouchers-fr-meal-vouchers-set-up-restaurant-api-2026-11-07.md"
tags: [stripe, fr-meal-vouchers]
---

## Overview

The November 7, 2026 private preview guide covers API onboarding for French restaurants accepting Bimpli, Pluxee and Up Déjeuner vouchers. Each branch needs its own Payment Location and an active `fr_meal_vouchers_conecs_payments` capability before it can accept vouchers.

## Key takeaways and detail locators

- Obtain a CNTR license and contract with each issuer you intend to support. Access is by waitlist. The guide requires `2026-05-27.preview` or later and describes private preview SDK support, private parameters and custom requests for SDKs without native support. (L11–27, L37–49)
- Create a `PaymentLocation` for each branch using its 14-digit SIRET and a postal code matching the CNTR registration. The country cannot change after creation. Save the returned `loc_` ID for onboarding and PaymentIntents. (L51–98)
- Request `fr_meal_vouchers_conecs_payments` with `location` and `requested=true` for each location. No account-level voucher onboarding is required. The guide estimates 1–2 business days for Conecs processing while the capability is `pending` with `pending.onboarding`. (L100–128)
- Poll the capability or listen for `payment_location_capability.updated` to track status and requirements. `payment_location.updated` reports issuer-list changes independently. Issuers can appear before activation, so wait for capability status `active` before accepting vouchers. (L131–172, L198)
- For Stripe validation or Conecs errors, inspect `requirements.currently_due` and `requirements.errors`. Supply a missing `business_registration.siret` or correct a mismatched `address.postal_code` on the existing location. A nonexistent or unapproved SIRET can also leave the capability `pending` with `requirements.fields_needed`. Correct a wrong SIRET on the location. If the SIRET is correct and CNTR registration is outstanding, Stripe resumes onboarding automatically after Conecs processes registration. (L202–283)
- After onboarding, Stripe blocks changes that trigger review, including SIRET or address changes, by default. Passing `onboarding_data_update_acknowledged=true` permits the change and returns the capability to `pending`. Voucher acceptance pauses until reactivation. (L285–310)
- When a connected account is the merchant of record, use its `Stripe-Account` header both to create the location and to request the capability. (L312–340)

> [!warning] Contradiction
> The setup guide includes destination charges with `on_behalf_of` as a merchant-of-record example (L314). The French meal vouchers concept records that the Connect payment guide excludes destination charges. The onboarding example does not establish support for processing voucher destination charges.

- Only in the sandbox does Stripe simulate Conecs without a network call and activate immediately when all required fields are valid. The API fixture pairs `42424242842427` with `75009` for activation. Another valid postal code with that SIRET simulates a mismatch. Any other valid SIRET with a valid postal code simulates a nonexistent or unapproved SIRET. Both errors leave the capability `pending` with `requirements.fields_needed`. (L342–354)

## Related

- [[stripe]]
- [[stripe-fr-meal-vouchers]]

## Raw Sources

- [[raw/stripe-payments-meal-vouchers-fr-meal-vouchers-set-up-restaurant-api-2026-11-07|payments/meal-vouchers/fr-meal-vouchers/set-up-restaurant-api · 2026-11-07]]

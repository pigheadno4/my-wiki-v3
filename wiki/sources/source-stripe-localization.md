---
title: "Stripe — Localization"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/localization"
raw_files:
  - "stripe-localization-2026-11-07.md"
tags: [stripe, elements]
---

## Overview

The November 7, 2026 guide explains self-localization for supported Stripe APIs. Stripe supplies translatable fields in XLIFF 2.0, integrators download and translate them, and their applications serve translations according to user location. The guide identifies bank account onboarding labels as a supported use case and explains how translation file versions affect the return of newly added API fields.

## Key takeaways and detail locators

- **Localization** — Stripe supplies translatable fields for an API group. Integrators download the content and translate it into their target languages. Their applications serve the translations according to user location.
- **Localizable API format** — Integrators can use `localization_key` to look up a translation in their own localization back end. The `content` field holds the corresponding translated copy.
- **Supported APIs** — `PayoutMethodsBankAccountSpec` supports localizing form labels when onboarding users’ bank accounts. The linked API reference specifies `2025-04-30.preview`.
- **Download the XLIFF file** — The guide links the money management translation file `stripe_api_localizations-money_movement.xlf`. Each XLIFF 2.0 field includes a stable unit ID, English text and a contextual description for translators.
- **Download the XLIFF file** — Stripe recommends translating every field for every country the business serves or plans to serve. If Stripe requires users to complete fields that the business has left untranslated, users can see a mix of their preferred language and Stripe’s default US English.
- **Changes to Localizable APIs** — When Stripe adds fields to a localized API in a minor release, integrators must resubmit the translation file version they currently support for that API. Stripe withholds the new fields from API responses until the integrator provides an updated translation file version.

> [!warning] Example identifier mismatch
> The account number example under **Localizable API format** uses `payout_methods.bank_account.account_number`, while **Download the XLIFF file** shows `payout.methods_bank.account_account.number` as the XLIFF unit ID. The guide does not explain how these identifiers map to each other.

## Related

- [[stripe]]
- [[stripe-elements]]

## Raw Sources

- [[raw/stripe-localization-2026-11-07|localization · 2026-11-07]]

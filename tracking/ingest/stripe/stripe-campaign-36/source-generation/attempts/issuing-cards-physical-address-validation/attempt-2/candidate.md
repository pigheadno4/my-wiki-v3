---
title: "Stripe Issuing physical card shipping address validation"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/physical/address-validation"
raw_files:
  - "stripe-issuing-cards-physical-address-validation-2026-11-07.md"
tags: [stripe, issuing, physical-cards, shipping]
---

## Overview

[[stripe|Stripe]] Issuing normalizes and validates shipping addresses for physical Cards using third-party address data. Normalization can correct and standardize an address. Validation follows normalization and reports `likely_deliverable` for a partial or full database match, `likely_undeliverable` when there is no match or partial match, or `indeterminate` when Stripe cannot determine deliverability. After a successful applicable Create or shipment Update, `shipping.address_validation` includes `normalized_address` when normalization is enabled (raw lines 9–17 and 45–128). See [[stripe-issuing#Physical cards and personalization|physical Cards]].

## Shipping address validation modes

You can optionally set `shipping[address_validation][mode]` when creating a physical Card or updating its shipment. If omitted, this guide says the API defaults to `validation_and_normalization` (raw lines 132–145).

- **`validation_and_normalization`** is the mode Stripe recommends. It normalizes before checking deliverability and returns an API error for `likely_undeliverable`. Fulfillment uses the validated, normalized address (raw lines 136–169).
- **`normalization_only`** uses the normalized address for fulfillment without blocking on a likely-undeliverable result. The sample returns that result alongside the normalized address (raw lines 174–218).
- **`disabled`** uses the submitted address as-is and returns neither a normalized address nor a validation result. Stripe recommends it only for an otherwise verified or known-correct address (raw lines 227–263).

The [[source-stripe-api-issuing-cards-create#September 2024 Acacia Issuing shipping validation|Acacia default change]] is separate from this dated guide. The shipping lifecycle status is distinct from address validation. See [[source-stripe-api-issuing-cards-update#Field locators|Card Update fields]] for the API operation.

## Correction and testing

The examples illustrate retry after collecting a corrected address, letting the cardholder choose a suggested or original address, confirmation of a known-correct address before using `disabled`, and asynchronous normalization-only creation followed by an optional correction and validating Update. These are optional integration designs. Classifying an address does not establish that a card was delivered (raw lines 270–348).

In a sandbox, use `address_valid` or `address_invalid` for shipping `line1` with legitimate city, state and postal code values (raw lines 351–373).

## Raw Sources

- [[raw/stripe-issuing-cards-physical-address-validation-2026-11-07|November 7, 2026 capture]]

---
title: "Stripe — Authenticate without cardholder present (3RI)"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/3d-secure/standalone-3d-secure/3ri"
raw_files:
  - "stripe-payments-3d-secure-standalone-3d-secure-3ri-2026-11-07.md"
tags: [stripe, 3d-secure]
---

## Overview

The November 7, 2026 standalone 3D Secure guide describes how 3DS Requestor Initiated (3RI) authentication references a previous authentication to obtain new cryptograms for subsequent authorizations without the cardholder present. The combined amount of all 3RI requests cannot exceed the initial authentication amount.

## Key takeaways and detail locators

- **Creating a 3RI authentication** (Authenticate without cardholder present (3RI), L11–27 and L36). Set `channel[type]` to `three_r_i`, specify the reason in `channel[three_r_i][type]` and supply the prior authentication token in `channel[three_r_i][previous_authentication]`. Set `submit=always` for immediate submission. Stripe infers an omitted `payment_method` from the previous authentication.
- **Authentication reasons** (Authenticate without cardholder present (3RI), L29–34). Use `other_payment` for multiple authorizations linked to one initial authentication, `recurring` for recurring payments, `delayed_shipment` to extend the initial authentication’s expiration for delayed shipments, or `split_shipment` for multiple authorizations covering split shipments.
- **Recurring payments** (Recurring payments, L40). When `channel[three_r_i][type]` is `recurring`, set `future_usage[type]` to `recurring` or `installment` and include the matching `future_usage[recurring]` or `future_usage[installment]` object with its required parameters.
- **Sandbox flow** (Testing, L44–51). Create and submit a cardholder-present authentication with the Visa test token `pm_card_debit_threeDSecureStandalone3RI`. Complete the challenge to reach `success` and obtain the previous authentication token. In this test, the 3RI request referencing that token completes without a challenge. The guide reports `success` with `outcome: authenticated`, `trans_status: "Y"`, `eci: "05"` and a cryptogram for a subsequent authorization.

## Related

- [[stripe]]
- [[stripe-3d-secure]]

## Raw Sources

- [[raw/stripe-payments-3d-secure-standalone-3d-secure-3ri-2026-11-07|payments/3d-secure/standalone-3d-secure/3ri · 2026-11-07]]

---
title: "Braintree GraphQL PayPal recurring payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/recurring-payments"
raw_files:
  - "braintree/graphql/integration_guides/paypal/recurring-payments-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

The December 26, 2026 Braintree GraphQL guide describes automatic scheduled PayPal charges against a previously vaulted payment method. The merchant server initiates `createPayPalBillingAgreement` with HTTPS return and cancellation URLs on approved hosts. The optional `recurringBillingPlan` defines billing cycles, frequency and pricing (lines 86–133). The client redirects the payer to PayPal for authorization. Lines 218–224 describe the return and server-side callback, with merged words in both instructions.

**Warning** — Lines 227–358 attribute optional amounts to `PayPalRecurringBillingPlanInput`, but the final example mixes GraphQL and JSON, calls `createPayPalOneTimePayment` with `requestBillingAgreement` set to `false`, and places `amountBreakDown` outside `recurringBillingPlan`. The capture establishes neither an SDK version nor current merchant eligibility.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/recurring-payments-2026-12-26|December 26, 2026 website snapshot]]

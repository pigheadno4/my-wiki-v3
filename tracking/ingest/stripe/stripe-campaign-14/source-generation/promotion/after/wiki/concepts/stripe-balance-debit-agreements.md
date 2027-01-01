---
title: "Stripe Balance Debit Agreements"
type: concept
category: technology
tags: [stripe, stripe-balance, debit-agreements, payment-methods]
---

## Overview

A Stripe Balance Debit Agreement represents permission for one Stripe account to debit funds from another Stripe account's balance.

## Creating and using an agreement

The agreement token can be passed in `payment_method_options` through the SetupIntent or PaymentIntent API to create a Stripe Balance payment method and mandate.

## Status and revocation

An active agreement can create payment methods. Pending means awaiting activation. Expired means single-use consumption, and revoked means the granting account revoked the agreement.

Revoking a Stripe Balance Debit Agreement prevents further use of the agreement to create payment methods. The November Revoke reference leaves effects on existing methods and mandates unspecified.

## Related routes

- [[source-stripe-balance-pay]] — Separate Pay with Stripe Balance payment product guide.

- [[source-stripe-api-balance]] — Current-account Balance API read.

- [[source-stripe-api-mandates-object]] — Generic Mandate object fields and separate authorization scope.

## Sources

- [[source-stripe-api-stripe-balance-debit-agreements]] — November 2026 API family, agreement definition and Intent token handoff.
- [[source-stripe-api-stripe-balance-debit-agreements-create]] — November 2026 Create API, grantee profile and mandate-options handoff.
- [[source-stripe-api-stripe-balance-debit-agreements-object]] — November 2026 agreement attributes and status meanings.
- [[source-stripe-api-stripe-balance-debit-agreements-revoke]] — November 2026 Revoke API and future payment-method creation boundary.

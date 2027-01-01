---
title: "Stripe Payment Records"
type: concept
category: technology
tags: [stripe, stripe-payment-records]
---

## Overview

Stripe’s Payment Records API maintains a unified history of on-Stripe and off-Stripe payments, grouping each payment’s processing attempts and outcomes in a `PaymentRecord`. See [[source-stripe-payment-records#December 29, 2026 · The Payment Records API|The Payment Records API]].

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-payment-record-failure-details#December 29, 2026 · Adds failure details to payment records and payment attempt records|Adds failure details to payment records and payment attempt records]] — Stripe `2026-12-16.preview` release note on diagnosing payment failures by attempt and reading failure details for the latest attempt on `PaymentRecord`.

- [[source-stripe-payment-records#December 29, 2026 · Report a refund|Report a refund]] — Stripe Payment Records REST API · Report a refund for the latest payment attempt, with the `2026-12-16.endive` example.

- [[source-stripe-payment-records#December 29, 2026 · The Payment Records API|The Payment Records API]] — Stripe Payment Records guide for reporting off-Stripe payments, retrieving attempts and inspecting preview-only event entries.

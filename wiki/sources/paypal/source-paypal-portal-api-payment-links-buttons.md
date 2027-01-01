---
title: "PayPal developer portal · Use API to create payment links"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/payment-links-buttons"
raw_files:
  - "paypal-new/api/payment-links-buttons-2026-12-26.md"
  - "paypal-new/api/payment-links-buttons-2026-07-15.md"
tags: [paypal, payment-links]
---

## Overview

Merchants can create and manage reusable links to PayPal-hosted checkout through the v1 REST API. It supports payment links only and returns no button code. The guide describes availability wherever PayPal operates and requires a PayPal Business account, app credentials with Payment Links & Buttons enabled, and an OAuth 2.0 access token for each call (lines 18–28).

`POST /v1/checkout/payment-resources` returns `201 Created`. Share the `href` whose `rel` is `payment_link` in `links[]` (lines 74–80, 119–123). Merchants can list or retrieve resources. PUT replaces the complete configuration and DELETE permanently removes the resource. This December API guide gives `204 No Content` without a body for both operations (lines 169–173, 612–659). The December [[source-paypal-portal-payment-links-buttons-use-cases|API use cases]] also describe a possible JSON confirmation body for PUT but agree on a bodyless `204` for DELETE (lines 823–827 and 900–902). The two PUT descriptions conflict.

The list and detail examples pair sandbox requests with production response URLs (lines 446–494, 560–605).

## Changes since July 15, 2026

July’s endpoint table reported `200 OK` for PUT, while its update example described `204 No Content` with a possible confirmation body (July lines 165, 611–655). Within this API guide, December consistently documents `204 No Content` without a body (December lines 172, 642) and adds discounts and handling fees to the create request and response examples (July lines 196–203, 296–303 and December lines 205–222, 317–334).

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/api/payment-links-buttons-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/payment-links-buttons-2026-07-15|July 15, 2026 comparison snapshot]]

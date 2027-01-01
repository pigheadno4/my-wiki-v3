---
title: "Stripe — Introduction to server-side SDKs"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sdks/server-side"
raw_files:
  - "stripe-sdks-server-side-2026-11-07.md"
tags: [stripe, sdks]
---

## Overview

The November 7, 2026 guide covered Stripe-maintained server SDKs for Ruby, PHP, Java, Python, Node.js, .NET and Go. It explained how to make REST API requests, handle responses and exceptions, and identify the SDK releases that introduced the StripeClient pattern.

## Key takeaways and detail locators

- The Ruby setup example initialized `Stripe::StripeClient` with a secret key placeholder and warned against putting any keys in code. The Customer examples illustrated create, update, delete, retrieve, list and search operations using curl (L11–109).
- The Update description said to retrieve a customer, although its curl example supplied an email value. The separate Retrieve example supplied only the customer ID and authentication (L51–59, L70–77).
- Some properties could be cleared on update using empty strings in dynamically typed languages or specific constants in strongly typed languages. The Ruby example cleared the customer’s name and **all metadata**. Individual metadata keys could also be cleared (L111–126).
- The guide described create, retrieve and update responses as the object itself, and list and search responses as a `List` with a `data` array. It illustrated response expansion, request ID lookup and options for API versions, connected accounts and idempotency keys (L128–243).
- Server SDKs mapped API errors to exceptions. The Ruby PaymentIntent example handled `Stripe::CardError`, `Stripe::InvalidRequestError` and the broader `Stripe::StripeError` separately (L245–269).
- Undocumented parameters and fields, or preview features used without a preview SDK, could be absent from SDK definitions. Java examples used `putExtraParam` to send an illustrative Customer parameter and `getRawJsonObject()` to read the corresponding field. The guide associated public previews with `beta` or `b` SDK suffixes and private previews with `alpha` or `a` (L271–310, L345–347).
- `StripeClient` supported independently configured clients and easier mocking. It also removed the preliminary retrieval that some languages previously required for updates or deletions. Node.js had always followed this pattern through its `Stripe` class (L326–334).
- The guide dated the introduction of `StripeClient` to PHP 7.33.0, Python 8.0.0, Java 23.0.0, Ruby 13.0.0, .NET 46.0.0 and Go 82.1.0. The repository and migration guide tables provided language-specific links (L312–324, L336–343).

## Related

- [[stripe]]
- [[stripe-sdks]]

## Raw Sources

- [[raw/stripe-sdks-server-side-2026-11-07|sdks/server-side · 2026-11-07]]

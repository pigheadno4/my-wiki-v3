---
title: "Stripe — ES Module Stripe.js SDK installation and initialization"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sdks/stripejs-esmodule"
raw_files:
  - "stripe-sdks-stripejs-esmodule-2026-11-07.md"
tags: [stripe, sdks]
---

## Overview

The November 7, 2026 guide described two ways to load and initialize Stripe.js in a web application. The client-side ES module wrapped the global `Stripe` function and supported Elements payment forms that securely collected customers’ card details without the application handling the sensitive data.

## Key takeaways and detail locators

- The guide instructed developers to enable their intended payment methods in Dashboard settings before setup (L13–15).
- The manual example placed an asynchronous script pointing to `https://js.stripe.com/endive/stripe.js` in the HTML `<head>` and called the global `Stripe` function with a publishable key. The guide described the key as allowing Stripe to tokenize customer information and collect sensitive payment details (L17–36).
- The npm example used `npm install @stripe/stripe-js`, imported `loadStripe`, and awaited `loadStripe` with a publishable key. Its `Promise` resolved with a newly created Stripe object after Stripe.js loaded. The example specified no npm package version or failure handling (L38–56).

## Related

- [[stripe]]
- [[stripe-sdks]]

## Raw Sources

- [[raw/stripe-sdks-stripejs-esmodule-2026-11-07|sdks/stripejs-esmodule · 2026-11-07]]

---
title: "PayPal developer portal · Submit the card form with your own button"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/standard/customize/card-form-submit-button"
raw_files:
  - "paypal-new/platforms/checkout/standard/customize/card-form-submit-button-2026-12-26.md"
tags: [paypal, platforms]
---

## Overview

The December 26, 2026 guide shows how to let payers submit credit or debit card details with your checkout page’s own button. This customization is available globally for existing PayPal Checkout integrations using JavaScript SDK v5. It excludes Advanced Credit and Debit Card Payments (lines 18–42).

Set `expandCardForm` and `hideSubmitButtonForCardForm` to `true` to expand the form on render and hide PayPal’s **Pay** button. Save the object returned by `paypal.Buttons()` before rendering and call its `submitCardForm()` method when the payer selects your button (lines 46–69).

The promise resolves without a value. After field validation, `onApprove` signals card payment approval and `onError` handles errors that prevent completion. In sandbox testing, verify both approval and capture by your server (lines 101–118).

## Integration detail

If a required field is empty or invalid, the form highlights it for the payer to correct and submit again. The callbacks run only after field validation passes (line 108).

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/standard/customize/card-form-submit-button-2026-12-26|December 26, 2026 website snapshot]]

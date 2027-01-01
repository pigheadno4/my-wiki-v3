---
title: "Stripe — Terminal embedded printing on the Verifone V660p"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/print-content"
raw_files:
  - "stripe-terminal-features-print-content-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 guide limited embedded printing to the Verifone V660p’s black-and-white thermal printer. It covered generating custom receipts, tickets and other documents as images, submitting them through the server-driven API or four Terminal SDKs, and handling print results.

## Key takeaways and detail locators

- The integration generated the image and converted it to the representation required by its platform. Stripe recommended black-and-white images at most 384 pixels wide, with character strokes and lines at least 2 pixels thick (L9–21).
- The party submitting content was legally responsible for it and had to ensure receipts complied with applicable law. Stripe prohibited receipts that infringed third-party rights, violated applicable law or contained objectionable, offensive, deceptive, inaccurate or harmful material (L23).
- The server-driven example sent `type=image` and a PNG or JPEG file of at most 100 KB as `multipart/form-data` to `https://files.stripe.com/v1/terminal/readers/tmr_FDOt2wlRZEdpd7/print_content` (L27–40).

> [!warning] Contradiction
> The November 7 Print Content API reference also specified `files.stripe.com` and multipart upload, but its Request example used `api.stripe.com`, `-d` and `--data-urlencode`. The integration guide used `files.stripe.com` and `-F` (L31–40). The API Response example showed `simulated_wisepos_e`, while the guide restricted physical printing to the V660p and showed `verifone_v660p` with `livemode` false (L9, L159–167). Neither example establishes live request behavior or physical WisePOS E printing support.

- A successfully sent server command returned an updated Reader with the example action still `in_progress`. Validation errors such as oversized or unsupported files returned HTTP 400 immediately. An unsupported reader returned `printer_not_supported` immediately, creating no action and triggering no failure webhook (L141–187, L298).
- Completion was reported to the backend through `terminal.reader.action_succeeded` or `terminal.reader.action_failed`, with the updated Reader in `data.object`. Success cleared both failure fields. Failure supplied a reason code and message. The table covered busy, jammed, out-of-paper, open-cover, absent, unavailable, low-battery and general printer failures (L190–199, L241, L283–296).
- Android wrapped a `Bitmap` in `PrintContent` and reported `onSuccess` or `onFailure` with a `TerminalException`. iOS built print content from a `UIImage` and passed `nil` or an `NSError` to the completion block. See the Android error list and Objective-C/Swift equivalents (L42–88, L300–332).
- JavaScript accepted an `HTMLCanvasElement`. React Native accepted a base64 image string or `data:` URI. Both promises resolved to an empty object on success or an object containing `error` on failure. JavaScript listed error codes at L338–346. React Native returned a `StripeError` and changed its low-battery code from `PRINTER_LOW_BATTERY` to `READER_BATTERY_LOW` in `0.0.1-beta.34` and later (L90–135, L334–354).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-features-print-content-2026-11-07|terminal/features/print-content · 2026-11-07]]

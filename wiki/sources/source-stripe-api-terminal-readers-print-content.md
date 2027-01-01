---
title: "November 2026 Print Content on a Terminal Reader API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/print_content"
raw_files:
  - "stripe-api-terminal-readers-print-content-2026-11-07.md"
tags: [stripe, stripe-terminal, readers, printing, api]
---

## Image printing

The November 7, 2026 [[stripe|Stripe]] reference describes printing an image on a Reader’s embedded printer. The required inputs are the Reader ID, `type=image`, and a PNG or JPEG file of at most 100 kB. The documentation calls for RFC 2388 `multipart/form-data` and recommends black-and-white images (raw lines 5–11 and 57–69).

> [!warning] Contradiction
> The prose names `files.stripe.com` and requires multipart encoding. The `2026-10-28.endive` curl example instead targets `api.stripe.com/v1/terminal/readers/{id}/print_content` and uses `-d` and `--data-urlencode`. The capture leaves the host and encoding mismatch unresolved (raw lines 5–21 and 62–63).

- [[raw/stripe-changelog-dahlia-2026-05-27-terminal-reader-print-action-2026-11-07]] — 2026-05-27.dahlia reference. Dated Terminal Reader print content action reference.

## Returned Reader

The reference returns an updated Reader. The non-live simulated WisePOS E response shows `action.type=print_content`, `action.status=in_progress`, and PNG metadata. The example gives no completed print result or supported physical model list (raw lines 23–55 and 71–73).

## Related Pages

- [[stripe-terminal#In-Person Fundamentals]] — Terminal Reader capabilities.
- [[source-stripe-api-terminal-readers-object]] — Reader action and network status fields.
- [Server-driven printing guide](https://docs.stripe.com/terminal/features/print-content.md?terminal-sdk-platform=server-driven) — linked integration guidance.

## Raw Sources

- [[raw/stripe-api-terminal-readers-print-content-2026-11-07|Print Content on a Terminal Reader API, captured 2026-11-07]]

---
title: "Adyen Management API: replace a merchant terminal-theme asset"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace/2026-11-07.md"
tags: [adyen, management-api, terminal-themes, terminal-assets, point-of-sale]
---

## Overview

The 2026-12-27 Management API v3 TEST reference describes POST /merchants/{merchantId}/terminalThemes/{id}/assets/replace. It replaces an image or video in a theme owned by the specified merchant account. The API credential needs Management API - Terminal themes read and write. If the theme lacks the requested type/model pair, replacement fails. Use /merchants/{merchantId}/terminalThemes/{id}/assets to add it (lines 5–9, 25–32).

## Key takeaways

Both path identifiers and both query parameters are required. Only logo permits and requires model All. Other types require one Android model. The idleScreen and shopperEngagementScreen types are supported only for SFO1 or M450 (2026-12-27, lines 36–47).

Upload a single multipart/form-data file part named file. A missing or generic Content-Type yields 422. SVG requires logo/All. MP4, QuickTime, JPEG/JPG and PNG exclude All. GIF excludes SFO1 and M450. The maximum is 100 MB for SFO1 and M450 and 10 MB otherwise (lines 10–23, 50–53).

The 200 body requires model, type and a tokenized CDN URL valid for 24 hours. It does not confirm application on a terminal. The reference flags rate limiting and lists 400, 401, 403, 404, 422, 429 and 500 errors (lines 7, 55–93).

> [!warning] Contradiction
> Conflict identified by the wiki when comparing the documented video rules. The 2026-11-07 reference restricted MP4 and QuickTime to SFO1 or M450 (line 15). The 2026-12-27 reference allows both for every model value except All (line 15). The November 7 wiki accurately described the earlier video restriction, which no longer describes the December reference. On both dates, idleScreen and shopperEngagementScreen are supported only for SFO1 or M450. The maximum remains 100 MB for those two models and 10 MB for all others (2026-11-07 and 2026-12-27, lines 22–23, 46–47, 53). The November 7 wiki overstated the local evidence by presenting live rate limiting as independently established. Both references flag rate limiting and point to live guidance, list only the TEST v3 server and give no numeric quota (2026-11-07 and 2026-12-27, lines 7, 31–32, 88–89, 190–201). Apart from the fetch date at line 2 and the video rule at line 15, the text is unchanged, including the file description and response examples (both dates, lines 53, 95–213). Neither capture establishes whether or when runtime video support changed.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07-captured Management API `latest` reference describes replacing an existing image or video asset in a terminal theme owned by the merchant account in the path. The listed server is TEST `/v3`; the endpoint is rate limited in Live. [[adyen]] [[adyen-terminal-management]]

### Key takeaways · 2026-11-07

- Required path parameters are merchant-account `merchantId` and terminal-theme `id`. Required query parameters `type` and `model` select the existing asset. Replacement works only when the theme already has that exact type/model combination; otherwise the request fails and the separate asset-add endpoint is needed. This POST is replacement, not theme creation or application to devices.
- The credential needs `Management API - Terminal themes read and write`. Upload one required multipart/form-data `file` part with a supported, specific Content-Type. Generic or missing Content-Type, including `application/octet-stream`, is rejected with `422`. Supported media types depend on type/model: SVG is only for `logo`/`All`; MP4 or QuickTime only for SFO1/M450; JPEG/JPG or PNG for models other than `All`; GIF excludes SFO1/M450. The model limit is 100 MB for SFO1/M450 and 10 MB for all other models.
- The query table restricts `logo` to `All`, `idleScreen` and `shopperEngagementScreen` to SFO1/M450, and other screen types to a single Android terminal model. Read the raw table for the full type list. No default model/type or idempotency rule is stated.
- `200` returns required `type`, `model`, and `url`; the URL is a CDN link containing a token and is valid for 24 hours. This readback establishes the replacement response, not on-device theme application, current account eligibility, or payment processing. The reference lists `400`, `401`, `403`, `404`, `422`, `429`, and `500` errors; examples illustrate missing theme/asset, unauthorized logo change, file-size validation, and rate limit, without guaranteeing those are the only causes.

### Detail locators · 2026-11-07

- Purpose, existing type/model requirement, supported Content-Types, model-size limits, role and TEST server: [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace/2026-11-07#L5|raw lines 5–32]].
- Required path/query/file fields, `200` body, and error codes: [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace/2026-11-07#L34|raw lines 34–93]].
- Success and error examples: [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace/2026-11-07#L95|raw lines 95–213]].

### Related · 2026-11-07

- [[adyen-terminal-management]] — terminal administration and application boundary.
- [[adyen]] — provider index.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/replace/2026-11-07|Captured Management API merchant terminal-theme asset replacement reference]]

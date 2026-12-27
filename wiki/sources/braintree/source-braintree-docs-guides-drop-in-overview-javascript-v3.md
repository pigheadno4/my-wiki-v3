---
title: "Braintree Drop-in overview (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/drop-in/overview/javascript/v3"
raw_files:
  - "braintree/docs/guides/drop-in/overview/javascript/v3-2026-12-26.md"
tags: [braintree, web-drop-in, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide describes a ready-made checkout UI requiring client authorization, a container and a button. When the user completes the UI successfully, client code obtains a payment method nonce for server use (lines 30 and 48).

Drop-in SDK deprecation began October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when SDK assistance ends and processing may be suspended at any time. Braintree directs merchants to migrate to the Braintree JavaScript SDK (lines 18–22).

Braintree advises merchants operating in Finland to display non-credit methods first and credit methods last (line 28). Drop-in typically qualifies merchants for SAQ A (line 54).

> [!warning] Contradiction in Drop-in lifecycle dates
> The December 26 website uses October 1, 2026 for deprecation and October 1, 2027 for unsupported status. The [[source-github-braintree-web-drop-in|Web Drop-in README]] at 5e6de78 uses September 1 in both years. The two schedules disagree. Neither date by itself confirms that processing stopped.

## Related

- Company [[braintree]]
- Topic [[braintree-web-drop-in]]

## Raw Sources

- [[raw/braintree/docs/guides/drop-in/overview/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]

---
title: "Stripe — The Stripebot web crawler"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripebot-crawler"
raw_files:
  - "stripe-stripebot-crawler-2026-11-07.md"
tags: [stripe, stripebot]
---

## Overview

The November 7, 2026 guide described how Stripe used Stripebot to collect data from users’ websites for service delivery and financial regulatory compliance. It explained how site administrators could verify crawler requests and control access to pages.

## Key takeaways and detail locators

- The guide listed Stripebot’s `user-agent` format and described a two-stage DNS check. A reverse lookup of the logged IP address had to return a hostname within `crawl.stripe.com`. That result alone suggested Stripebot. A forward lookup of the hostname returning the original logged IP address indicated a match. The addresses shown were examples (L15–39).
- Stripe described Stripebot as mostly following RFC 9309. It recognized `User-Agent`, `Allow` and `Disallow` directives case-insensitively in `robots.txt` (L43–47).
- Stripebot followed only the first `Stripebot` rule group. If none existed, it followed only the first `*` group. The guide illustrated path permissions with an example allowing `/stripe-stuff` and blocking `/private` (L49–57).
- Caching could delay recognition of changes. If `robots.txt` existed but reading it returned an error, Stripebot might use a cached copy if one was available (L59–61).

## Related

- [[stripe]]
- [[stripe-stripebot]]

## Raw Sources

- [[raw/stripe-stripebot-crawler-2026-11-07|stripebot-crawler · 2026-11-07]]

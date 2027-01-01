---
title: "Stripe domains and network address lists"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/ips"
raw_files:
  - "stripe-ips-2026-11-07.md"
tags: [stripe, api, terminal, webhooks, networking]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] network reference says integrations must reach the listed fully qualified domain names and may need to allowlist them. In that capture Stripe describes giving seven days' notice of IP changes through its API announcement mailing list (raw lines 9–19). The listed values are dated network reference data.

## API and webhook network boundaries

Use `api.stripe.com` by DNS name for API requests. The capture describes IPv4-only support specifically on that hostname. Stripe describes checking the API destination against its published address list as optional. The API list is separate from the shared destination set for Files, Armada and Gator. Stripe directs webhook receivers to verify incoming notifications originate from a listed webhook source IP. Checking webhook origin is a separate operation from verifying event signatures. See [[source-stripe-api-authentication#Summary|API authentication]] and [[stripe-webhook-endpoints#Overview|Stripe webhook endpoints]] (raw lines 11–15 and 88–324).

## Terminal networks and exact lists

Stripe says Terminal deployments must allowlist both the additional Terminal names and the standard Stripe domains. Its reference separates service names, NTP hosts and a partially qualified wildcard reader name. See [[source-stripe-terminal-network-requirements#Smart reader network requirements|Terminal reader networking and diagnostics]] for the reader-specific route (raw lines 17–86).

- Standard names and additional Terminal names, including NTP and the wildcard, are at raw lines 17–84.
- The API address list and the Files/Armada/Gator list are at raw lines 88–300. Webhook source addresses are at raw lines 304–324.
- Links to separate TXT and JSON downloads for the three IP sets are at raw lines 326–335.

## Raw Sources

- [[raw/stripe-ips-2026-11-07|November 7, 2026 capture]]

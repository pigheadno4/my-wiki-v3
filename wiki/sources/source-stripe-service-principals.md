---
title: "Stripe — Service principals"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/service-principals"
raw_files:
  - "stripe-service-principals-2026-11-07.md"
tags: [stripe, service-principals]
---

## Overview

The November 7, 2026 guide described service principals as durable non-human identities for applications, services and AI agents accessing Stripe. The private preview was limited to selected users and supported only Workload Identity Federation for authentication.

## Key takeaways and detail locators

- A service principal’s identity persisted separately from its authentication method. This allowed activity monitoring across credential changes and supported controls such as access policies and two-party approval rules (lines 9–15).
- The registration example submitted an email address to request private preview access. It did not establish approval (lines 17–31).
- In the Dashboard, users followed **Organization > Developers > API authentication > Service principals**, named the principal, selected or added a workload identity provider, supplied a subject matching the workload and assigned permissions as they would for an API key. The guide linked to separate federation setup instructions for provider-specific subject formats (lines 37–45).
- After creation, Stripe generated an OAuth client ID. The guide directed users to copy that ID so their workload could request short-lived access tokens for the service principal when calling the Stripe API (lines 35 and 47–49).

## Related

- [[stripe]]
- [[stripe-service-principals]]

## Raw Sources

- [[raw/stripe-service-principals-2026-11-07|service-principals · 2026-11-07]]

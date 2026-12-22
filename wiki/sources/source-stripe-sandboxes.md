---
title: "Stripe — Sandboxes"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes"
raw_files:
  - "stripe-sandboxes-2026-11-07.md"
tags: [stripe, sandboxes]
---

## Overview

The November 7, 2026 guide described isolated environments for testing Stripe functionality without affecting a live integration or moving real money. It covered sandbox selection, team access, Dashboard management and testing limitations.

## Key takeaways and detail locators

- The guide recommended general sandboxes for new integrations and separate sandboxes for local development and CI. It recommended the test mode sandbox for existing integrations that depended on it or when a required feature lacked general sandbox support. (L11)
- Sandbox payments were not processed by card networks or payment providers. Teams could simulate external events with test helpers, build a test balance and use test cards. Separate sandboxes isolated data and actions from one another. (L9, L21–22, L32)
- External users could be invited to all sandboxes or a specific sandbox without receiving access to live mode data. Testing was available through the Dashboard or Stripe CLI. (L23–24)
- The Dashboard account picker provided access to **Sandboxes**. Permissions determined whether users could view, create, delete or open sandboxes. Managing user access and API keys for a particular sandbox required opening it first. (L28)
- The capture described anonymous sandbox provisioning for coding agents with working API keys and no account registration. It displayed `stripe sandbox create --help` but did not demonstrate that the command created a sandbox. (L13)
- The guide excluded IC+ pricing tests and connections between a Connect platform’s sandbox and connected account sandboxes. (L36–37)

## Related

- [[stripe]]
- [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-sandboxes-2026-11-07|sandboxes · 2026-11-07]]

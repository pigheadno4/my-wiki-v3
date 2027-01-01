---
title: "Stripe — Sandboxes"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes"
raw_files:
  - "stripe-sandboxes-2026-12-29.md"
  - "stripe-sandboxes-2026-11-07.md"
tags: [stripe, sandboxes]
---

## December 29, 2026 · Sandboxes

Stripe sandboxes let teams test integrations without affecting live functionality or moving real money. The December guide describes CLI creation, listing and deletion of sandboxes under an existing live account.

- Use general sandboxes for new integrations and separate local development from CI. Use the test mode sandbox for existing dependencies or required features that lack general sandbox support. (L11)
- Dashboard management depends on permissions. Open a sandbox before managing its users or API keys. Sandboxes exclude IC+ pricing tests and connections between a Connect platform’s sandbox and connected account sandboxes. (L28, L40–41)

The November 7, 2026 guide gave coding agents an npm installation command and described CLI testing (L13, L24). The December 29, 2026 guide directs agents to use their operating system’s installation script and open a new terminal, and adds CLI sandbox management under an existing live account (L13, L30–32). Both captures show `stripe sandbox create --help` for anonymous provisioning without registration, without demonstrating that the command creates a sandbox (L13 in both).

Evidence — [[raw/stripe-sandboxes-2026-12-29|Sandboxes, December 29]] · L11–13 for environment selection and coding agents, L21–24 for testing and team access, L26–32 for Dashboard and CLI management, L38–41 for limitations.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-sandboxes-2026-12-29|December 29, 2026 · Sandboxes]]

- [[raw/stripe-sandboxes-2026-11-07|sandboxes · 2026-11-07]]

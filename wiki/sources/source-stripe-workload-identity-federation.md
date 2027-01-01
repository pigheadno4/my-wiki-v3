---
title: "Stripe — Workload Identity Federation"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workload-identity-federation"
raw_files:
  - "stripe-workload-identity-federation-2026-11-07.md"
tags: [stripe, workload-identity-federation]
---

## Overview

The November 7, 2026 guide described Workload Identity Federation (WIF) as a private preview available to a limited number of users. It explained how a service could authenticate to the Stripe API through a trusted cloud identity without storing a long-lived API key. Users could request preview access by email (L7–L17).

## Key takeaways and detail locators

- Setup required a cloud identity for the workload, a Stripe service principal that trusted that identity, and initialization of the Stripe SDK with the service principal’s client ID (L58).
- The SDK requested a signed identity token from the cloud provider and sent it to Stripe with the client ID. Stripe checked that the issuer and subject matched a service principal in the organization (L40–L41).
- Stripe issued a one-hour access token scoped to the service principal. The SDK cached it for API requests and automatically repeated the exchange before expiration (L42–L43).
- Only trusted workloads could receive tokens, but requests could originate anywhere. Exposure from a leaked access token lasted only for its remaining lifetime. Stripe API keys had no default expiration and could be used until rotated or expired (L29–L36).
- The guide linked to setup instructions for Google Cloud service accounts with the Stripe Ruby SDK and AWS IAM roles with the Stripe Node.js SDK. It described both guides as covering the provider’s console, CLI and Terraform (L62–L66).

## Related

- [[stripe]]
- [[stripe-workload-identity-federation]]

## Raw Sources

- [[raw/stripe-workload-identity-federation-2026-11-07|workload-identity-federation · 2026-11-07]]

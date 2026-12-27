---
title: "Stripe — Install the Terraform provider"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terraform/install"
raw_files:
  - "stripe-terraform-install-2026-11-07.md"
tags: [stripe, terraform]
---

## Overview

The November 7, 2026 guide covered local setup of the Stripe Terraform provider, declarative resource management, separate sandbox and live workspaces, and ways to reduce API rate limiting (L5–L13, L126–L172).

## Key takeaways and detail locators

- The sample `main.tf` specified `stripe/stripe` version `0.1.3`. The provider read `STRIPE_API_KEY` from the environment. The guide discouraged setting the key explicitly in the configuration for production (L15–L31, L67–L71).
- The example defined a product, a monthly recurring price and a webhook endpoint. It used `terraform plan` to preview changes, `terraform apply` to apply them and `terraform output` to retrieve the configured price ID (L33–L65, L73–L79).
- The quick reference listed product catalog and core resources, plus a data source for looking up existing billing meters. The advanced usage-based billing resources required Billing v2 private preview access (L81–L124).
- Terraform maintained separate state files for the sandbox and live workspaces. The operator selected the workspace and set the corresponding API key before planning and applying changes (L126–L158).
- The guide reported limits of up to 100 reads per second in live mode and 25 in sandbox mode, with separate limits for individual endpoints. Terraform’s default parallel execution could trigger rate limiting. For large deployments, the guide recommended 2–5 concurrent operations and illustrated `-parallelism=2` for both plan and apply (L161–L172).

## Related

- [[stripe]]
- [[stripe-terraform]]

## Raw Sources

- [[raw/stripe-terraform-install-2026-11-07|terraform/install · 2026-11-07]]

## Related raw API references

- [[raw/stripe-terraform-2026-11-07|terraform · 2026-11-07]] — Stripe Terraform provider overview, local development setup and available resources

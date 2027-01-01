---
title: "Stripe — Install the Terraform provider"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terraform/install"
raw_files:
  - "stripe-terraform-install-2026-12-29.md"
  - "stripe-terraform-install-2026-11-07.md"
tags: [stripe, terraform]
---

## December 29, 2026 · Install the Stripe Terraform provider

Configure the Stripe Terraform provider locally to manage Stripe resources declaratively. The December 29, 2026 example uses `stripe/stripe` version `0.4.0`, sets `STRIPE_API_KEY` and runs `terraform init` before planning and applying changes.

- Advanced usage-based billing resources require Billing v2 private preview access and provider version `0.2.3` or earlier. Stripe recommends pinning `0.2.3` in `required_providers` because versions `0.3.0` and later exclude these resources (L107–L120).
- Select the sandbox or live workspace and set its corresponding API key. Each workspace has separate state. For large deployments, Stripe recommends 2–5 concurrent operations. The guide gives limits of up to 100 reads per second in live mode and 25 in sandbox mode, with separate endpoint limits (L122–L155, L157–L168).

The November 7, 2026 sample used `0.1.3` and went directly to `terraform plan` after setting the key. The December 29, 2026 sample uses `0.4.0` and explicitly adds `terraform init` (November L21–L22, L67–L79, December L21–L22, L67–L80). December adds `stripe_promotion_code` to the catalog and specifies the provider version cutoff for Billing v2 private preview resources. It drops the billing meter lookup data source from the quick reference while retaining the billing meter resource (November L85–L124, December L86–L122). Workspace and rate-limit guidance remains unchanged (November L126–L172, December L122–L168).

Evidence — [[raw/stripe-terraform-install-2026-12-29|Install the Stripe Terraform provider, December 29]] · Sample Workflow L11–L80, Supported resources L82–L120, Manage multiple environments with workspaces L122–L155, Handle rate limits L157–L168.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-terraform-install-2026-12-29|December 29, 2026 · Install the Stripe Terraform provider]]

- [[raw/stripe-terraform-install-2026-11-07|terraform/install · 2026-11-07]]

## Related raw API references

- [[raw/stripe-terraform-2026-11-07|terraform · 2026-11-07]] — Stripe Terraform provider overview, local development setup and available resources

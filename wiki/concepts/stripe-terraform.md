---
title: "Stripe Terraform provider"
type: concept
category: technology
tags: [stripe, terraform, infrastructure-as-code]
---

## Overview

The Stripe Terraform provider lets a team describe Stripe resources in configuration files. The guides below cover installation, configuration and the resources the provider supports.

## Sources

- [[source-stripe-terraform-install]] — Local installation and configuration guide for the Stripe Terraform provider, covering resource declarations, workspace switching and API rate limits.
- [[source-stripe-terraform-resources]] — Terraform provider resource catalogue with HCL examples, conditional fields, resource dependencies and separate webhook and v2 event destination configurations.

> [!warning] Contradiction
> The catalogue calls the coupon deadline `redeem_by` in the coupon table and `redeems_by` in the promotion code expiry rule (L78, L297). See [[source-stripe-terraform-resources]].

## Related

- [[stripe-api-keys]]
- [[stripe-cli]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-terraform-install#December 29, 2026 · Install the Stripe Terraform provider|Install the Stripe Terraform provider]] — Stripe Terraform installation guide covering local setup with `0.4.0`, the Billing v2 private preview version cutoff, workspaces and rate limits.

---
title: "Stripe — Workload Identity Federation with AWS"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workload-identity-federation/aws"
raw_files:
  - "stripe-workload-identity-federation-aws-2026-11-07.md"
tags: [stripe, workload-identity-federation]
---

## Overview

The November 7, 2026 guide documented a private preview for authenticating AWS workloads to the Stripe API without a long-lived Stripe API key. It required a Stripe organization with preview access and supported only the Node.js SDK for AWS (L5–L17, L301–L308).

## Key takeaways and detail locators

- Setup required AWS permissions to create IAM roles and change IAM account settings. After enabling outbound identity federation for the AWS account, the administrator attached a policy to the workload’s IAM role allowing `sts:GetWebIdentityToken` with the audience restricted to `https://access.stripe.com/wif`. For ECS, the guide specified the task role, not the task execution role (L11–L17, L23–L38, L47–L67).
- For a new role, the guide specified trust in the AWS service running the workload. Local testing used trust in principals from the same AWS account. The Terraform example left `allow_local_testing` false in production (L80–L101, L160–L170, L270–L281).
- **Account-wide teardown risk.** The example required Terraform 1.5 or later and AWS provider 6.36 or later. If the configuration enabled outbound federation, `terraform destroy` would disable it for the entire AWS account. For existing federation, the guide instructed users to set `manage_outbound_federation` to `false` so Terraform would only read the issuer URL (L130–L145).
- In the Stripe organization’s Dashboard, the administrator selected or added an identity provider using the AWS account’s token issuer URL, registered the IAM role ARN as the subject, and assigned API permissions to the service principal. One principal could have multiple workload subjects (L285–L299).
- The Node.js example used private-preview builds of both `stripe` and `@stripe/workload-identity`. The SDK handled short-lived token creation and exchange. `Stripe.forWorkloadIdentity` took the service principal’s client ID and `awsWorkloadIdentity()`, with `stripeContext` identifying the Stripe account in the organization on whose behalf the request ran (L301–L330).
- The local AWS CLI identity check confirmed that the caller had assumed the role. To test Stripe authentication separately, the guide ran a script with `AWS_PROFILE=stripe-caller` and the actual client and account IDs. The script attempted to create a Stripe customer and printed the new customer’s ID on success (L341–L377, L387–L419).

## Related

- [[stripe]]
- [[stripe-workload-identity-federation]]

## Raw Sources

- [[raw/stripe-workload-identity-federation-aws-2026-11-07|workload-identity-federation/aws · 2026-11-07]]

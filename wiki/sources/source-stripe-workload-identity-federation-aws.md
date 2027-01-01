---
title: "Stripe — Workload Identity Federation with AWS"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/workload-identity-federation/aws"
raw_files:
  - "stripe-workload-identity-federation-aws-2026-12-29.md"
  - "stripe-workload-identity-federation-aws-2026-11-07.md"
tags: [stripe, workload-identity-federation]
---

## December 29, 2026 · Workload Identity Federation with AWS

The December 29, 2026 guide lists Node.js and Ruby for private-preview authentication to Stripe from AWS without a long-lived API key. The installation, authentication and local testing examples cover Node.js only.

- Use a Stripe organization with preview access and AWS permissions to create IAM roles and change account settings. Enable outbound federation, grant the workload role `sts:GetWebIdentityToken` for `https://access.stripe.com/wif`, and register the AWS issuer URL and role ARN with a Stripe service principal. Assign API permissions and use its client ID with the target Stripe account context.
- The Terraform example requires Terraform 1.5 or later and AWS provider 6.36 or later. If the configuration enables federation, `terraform destroy` disables it account-wide. Set `manage_outbound_federation` to `false` for existing federation and leave `allow_local_testing` false in production.

On November 7, 2026, the AWS private preview listed only Node.js (L303–L318). On December 29, 2026, it listed Node.js and Ruby and identified `stripeContext` as the Node.js account context parameter (L303–L320). Both captures require private-preview builds of the main SDK and federation dependency and show the same Node.js installation and local test (November 7 L305–L309, L379–L419 and December 29 L305–L311, L383–L425).

Evidence — [[raw/stripe-workload-identity-federation-aws-2026-12-29|Workload Identity Federation with AWS, December 29]] · L13–L17, L23–L67, L130–L145, L270–L299, L301–L343, L345–L425

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-workload-identity-federation-aws-2026-12-29|December 29, 2026 · Workload Identity Federation with AWS]]

- [[raw/stripe-workload-identity-federation-aws-2026-11-07|workload-identity-federation/aws · 2026-11-07]]

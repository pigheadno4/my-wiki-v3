---
title: "Stripe — Workload Identity Federation with Google Cloud"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workload-identity-federation/google-cloud"
raw_files:
  - "stripe-workload-identity-federation-google-cloud-2026-11-07.md"
tags: [stripe, workload-identity-federation]
---

## Overview

The November 7, 2026 guide described how Google Cloud workloads could authenticate to the Stripe API without a long-lived API key. The private preview required a Stripe Organization with preview access and supported only the Ruby SDK. The guide covered production workloads and local testing through Cloud Shell. (L5–L17, L207–L215, L247–L270)

## Key takeaways and detail locators

- Setup required a Google Cloud project with permission to create service accounts. The service account itself needed no Google Cloud roles to call Stripe. The guide offered console, CLI and Terraform setup. Terraform required version 1.5 or later and Application Default Credentials outside Cloud Shell. Signing in to the gcloud CLI alone did not establish those credentials. (L13–L31, L48–L60, L76–L98, L122–L126, L157–L161)
- For production, the guide described attaching the service account through a Cloud Run revision or editing a stopped Compute Engine instance. GKE required Workload Identity, a Kubernetes service account annotated with the Google service account email, and the `roles/iam.workloadIdentityUser` grant on the Google service account. Local testing skipped workload attachment. (L178–L189)
- In the Stripe Organization Dashboard, the administrator configured a service principal with issuer `https://accounts.google.com` and the Google service account’s numeric unique ID as the subject. A principal could represent multiple workloads through multiple subjects. The administrator assigned template or custom API permissions and copied the principal’s client ID for token exchange. (L191–L205)
- The production Ruby example used `stripe` version `20.1.0.pre.alpha.4` and `stripe-workload-identity` version `0.1.0.pre.alpha.2`. `GcpWorkloadIdentity` obtained the workload’s identity token automatically, and the SDK handled short-lived access token creation and exchange. The client ID identified the service principal, while `stripe_context` identified the organization’s Stripe account that the request acted on. (L207–L235, L268)
- Optional Cloud Shell testing required enabling the IAM Service Account Credentials API and granting the tester’s Google account both Service Account OpenID Connect Identity Token Creator and Service Account Token Creator on the service account. The guide excluded these impersonation grants from production and instructed Terraform users to leave `tester_email` unset there. Role changes could take one or two minutes. (L33–L46, L63–L74, L129–L139, L170–L174)
- Cloud Shell ran as the tester’s Google account. The production identity provider would therefore obtain a token whose subject Stripe would reject. The local example used `ImpersonatedGcpIdentity` and gcloud to obtain a service account token for audience `https://access.stripe.com/wif`. The token check showed the service account email and numeric subject. The guide advised retrying after a minute if permissions had not taken effect. (L247–L270, L290–L305)
- The local script installed only the `stripe` preview gem at `20.1.0.pre.alpha.4`. It stopped if either the principal client ID or Stripe account ID was empty or still contained the example suffix. The example called the customer creation API and printed the new customer’s ID. (L272–L288, L307–L336)

## Related

- [[stripe]]
- [[stripe-workload-identity-federation]]

## Raw Sources

- [[raw/stripe-workload-identity-federation-google-cloud-2026-11-07|workload-identity-federation/google-cloud · 2026-11-07]]

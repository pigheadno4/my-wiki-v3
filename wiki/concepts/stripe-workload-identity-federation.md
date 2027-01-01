---
title: "Stripe Workload Identity Federation"
type: concept
category: technology
tags: [stripe, authentication, cloud, federation]
---

## Overview

Workload Identity Federation lets a workload authenticate to Stripe without storing a long-lived Stripe API key. Select the setup guide for the cloud provider that supplies the workload identity.

## Sources

- [[source-stripe-workload-identity-federation]] — Private-preview guide to cloud identity trust, Stripe access token issuance and automatic SDK refresh.
- [[source-stripe-workload-identity-federation-aws]] — AWS private-preview setup guide covering IAM role trust, Stripe service principals, Node.js authentication and local testing.
- [[source-stripe-workload-identity-federation-google-cloud]] — Google Cloud private-preview setup guide covering service account trust, production Ruby authentication and Cloud Shell impersonation.

## Related

- [[stripe-api-keys]]
- [[stripe-security]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-workload-identity-federation-aws#December 29, 2026 · Workload Identity Federation with AWS|Workload Identity Federation with AWS]] — AWS Workload Identity Federation private-preview guide covering IAM role setup, Stripe service principals, Node.js and Ruby support, and Node.js testing.

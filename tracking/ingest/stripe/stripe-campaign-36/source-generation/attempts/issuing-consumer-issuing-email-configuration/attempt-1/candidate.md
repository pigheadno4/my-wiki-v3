---
title: "Stripe Issuing — Consumer Credit Issuing email configuration"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing/email-configuration"
raw_files:
  - "stripe-issuing-consumer-issuing-email-configuration-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, email, dns]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes sender roles, branding, and custom-domain setup when Stripe emails consumers on a Consumer Credit Issuing platform’s behalf. See [[stripe-issuing#Overview]] for other Issuing program references (raw lines 5–22).

## Sender and reply roles

| Documented sender | Reply-to and configuration | Use |
| --- | --- | --- |
| `card-issuing-notices@{{YOUR_DOMAIN}}` | No-reply in this guide. The sender local part is fixed and the domain can be customized. | Regulated notices such as adverse action, payment confirmations, scheduled payments, and dispute updates. |
| `support@cardsupport.{{YOUR_DOMAIN}}` | Configurable sender and matching reply-to. | Outbound support, including dispute evidence, documentation requests, complaints, and phone-case follow-up. |
| `identity-verification@cardsupport.{{YOUR_DOMAIN}}` | Configurable sender and matching reply-to. | Additional verification for an applicant or cardholder. |
| `security@{{YOUR_DOMAIN}}` | Configurable sender with no-reply. | Support-case multi-factor authentication. |

The Dashboard offers email previews and platform branding with logo, icon, and theme colors (raw lines 13–22). The separate [[source-stripe-issuing-consumer-compliance#Notices, launch review, and records|consumer compliance guide]] says its notice feature uses the platform’s support email as reply-to and also describes the fixed `card-issuing-notices` local part. Its notice passage and this guide’s No-reply entry leave the applicable configuration boundaries unresolved (email configuration raw line 15 and consumer compliance raw lines 153–169).

## Separate domain setup paths

- Regulated notices use the [[source-stripe-get-started-account-email-domain#November 2026 Stripe customer email domain setup|generic Stripe sending-domain setup]] for `card-issuing-notices@{{YOUR_DOMAIN}}` (raw lines 24–28).
- Support and identity verification use a separate Amazon SES send-and-receive setup for `cardsupport.{{YOUR_DOMAIN}}`. Stripe supplies the DKIM keys for that subdomain. The dated guide points its MX to `inbound-smtp.us-west-2.amazonaws.com` to route replies to Stripe (raw lines 30–42).
- The guide lists the security sender and its no-reply role in the table. Its DNS instructions address the regulated notices and the two SES email addresses (raw lines 13–18, 24–42).

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-email-configuration-2026-11-07|November 7, 2026 capture]]

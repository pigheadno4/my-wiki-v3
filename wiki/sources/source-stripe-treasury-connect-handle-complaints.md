---
title: "Stripe — Handling complaints for Treasury for platforms and Issuing"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/handle-complaints"
raw_files:
  - "stripe-treasury-connect-handle-complaints-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide covered complaint identification, escalation, resolution and monthly reporting for Treasury for platforms and Issuing. It made platforms responsible for resolving complaints and described Stripe’s role in reviewing executive complaints. It specified no product version. (L5–L17, L131–L137)

## Key takeaways and detail locators

- The guide defined a complaint as any expression of dissatisfaction with a relevant product, service, policy or employee, excluding expressions by the platform’s own employees. Platforms had to provide accessible submission instructions near support contact information or somewhere equally obvious and address complaints received through any channel. (L9–L11, L28–L30)
- Stripe advised considering wording and tone when distinguishing complaints from requests for assistance, and forwarding uncertain inquiries to Stripe. The trigger list was nonexhaustive. Marked terms or synonyms could indicate allegations of unfair or deceptive acts and practices (UDAP) or discrimination. (L26, L63–L69, L71–L129)
- Classification guidance placed product, service, privacy and security complaints in the operational category. Executive complaints included litigation threats, regulatory complaints and allegations of UDAP, discrimination, consumer harm or legal concerns. (L15, L32–L61)
- Stripe expected operational complaints to be acknowledged within 5 business days and resolved within 15 business days of submission. The table listed the same intervals for executive complaints. Platforms had to retain complaint and resolution records under applicable law, including correspondence and resolution documentation, and give Stripe reasonable access to pending and resolved complaints upon request. (L13, L19–L24)
- When a platform or its representative became aware of an executive complaint, the guide directed the platform to notify Stripe promptly. The platform was to suspend further customer interaction upon receipt until Stripe reviewed the complaint, then work with Stripe on resolution. (L15)

> [!warning] Contradiction
> The prose directed platforms to notify Stripe within 1 business day of executive complaint submission, while the table allowed 1–2 business days. The table also said monthly reports were due by the 10th, while the tracking instructions required completion before the 10th calendar day of the following month. (L15, L19–L22, L133)

- Platforms had to report an aggregated list of connected-account complaints monthly using the unique secure form supplied after onboarding. Months without complaints still required the **No complaints attestation** in that form. (L17, L133–L137)
- Tracker fields were required unless otherwise noted. The guide required `date_resolved`, `redress_reqd` and `description_of_corrective_action` only after resolution. It required `reason_exceeded_15_days` only after resolution took more than 15 business days. `internal_links` was optional. `user_correspondence_links` was required when applicable unless there was no source of user correspondence. The full field definitions appear at L141–L164.

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-handle-complaints-2026-11-07|treasury/connect/handle-complaints · 2026-11-07]]

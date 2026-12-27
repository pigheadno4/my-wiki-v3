---
title: "Stripe — Handling complaints for Treasury for platforms (legacy v1) and Issuing"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/handling-complaints"
raw_files:
  - "stripe-treasury-connect-legacy-v1-handling-complaints-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how platforms offering Treasury for platforms through the legacy v1 integration or Stripe Issuing were responsible for identifying, resolving, recording and reporting complaints. Stripe warned against building new Treasury v1 integrations because v1 lacked many features introduced in v2 (L7–L21).

## Key takeaways and detail locators

- The guide defined complaints as expressions of dissatisfaction with a related product, service, policy or employee, excluding expressions by the platform’s own employees. Platforms had to provide accessible submission instructions near support contact information or somewhere equally obvious and address complaints received through any channel (L13–L15, L32–L34).
- Dissatisfaction distinguished complaints from ordinary requests for information or assistance. Wording and tone both mattered. The trigger-word list was nonexhaustive, and Stripe advised forwarding uncertain cases to it for classification (L30, L67–L73, L115–L133).
- Operational complaints covered product or service issues and privacy or security concerns. Executive complaints included legal or regulatory matters, litigation threats and allegations of unfair or deceptive acts and practices (UDAP), discrimination or consumer harm (L19, L36–L65).
- Stripe expected platforms to acknowledge operational complaints within 5 business days and resolve them within 15 business days from submission. The table listed the same acknowledgement and resolution periods for executive complaints. On receiving an executive complaint, platforms were to stop further customer interaction until Stripe reviewed it. Stripe would work with the platform on resolution (L17–L19, L23–L26).

> [!warning] Contradiction
> For executive complaints, the prose instructed the platform to notify Stripe within 1 business day of submission when the platform or its representative became aware of the complaint. The table allowed 1–2 business days (L19, L23–L25). For both complaint types, the table said monthly reports were due by the 10th, while the tracking instructions required completion before the tenth calendar day of the following month (L23–L26, L137).

- Platforms had to retain complaint and resolution records in accordance with applicable law and give Stripe reasonable access to pending and resolved complaints on request. Stripe asked platforms to retain email exchanges and documentation produced during resolution (L17, L28).
- Platforms had to report an aggregated list of connected-account complaints monthly using the unique secure form supplied after onboarding. Months without complaints still required the form’s **No complaints attestation** (L21, L137–L141).
- Reporting fields were required unless marked otherwise. The guide specified **Issuing** for card-related complaints and required classification of possible UDAP or discrimination allegations using language and sentiment (L145–L162).
- `date_resolved`, `redress_reqd` and `description_of_corrective_action` were required only after resolution. `reason_exceeded_15_days` was required only after resolution when it took more than 15 business days. `internal_links` was optional. `user_correspondence_links` was required when applicable unless no source of customer correspondence existed (L163–L168).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-handling-complaints-2026-11-07|treasury/connect/legacy/v1/handling-complaints · 2026-11-07]]

---
title: "Stripe — Treasury for platforms requirements for legacy v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/requirements"
raw_files:
  - "stripe-treasury-connect-legacy-v1-requirements-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide documented additional compliance and eligibility requirements for legacy Treasury for platforms v1, covering US platforms and connected accounts with B2B use cases. Stripe warned against building new v1 integrations because v1 lacked many features introduced in v2 (L9–L13, L26–L37).

## Key takeaways and detail locators

- Both the platform and its connected accounts had to meet requirements beyond those for Stripe Payments. Consumer financial accounts and consumer use cases were excluded (L13, L35–L37).
- A US business had to operate physically from a US address and have at least one account representative living at a US address. Neither address could be a PO box, highway contract box or private mailbox. Owners and authorized persons could reside in over 150 countries, with some countries of residence potentially requiring more detailed review before onboarding (L28–L33, L45–L47).
- Financial Accounts could neither send funds to nor receive funds from sources outside the US. Stripe also prohibited dealings directly or indirectly linked to jurisdictions it deemed high risk (L33, L49).
- Eligible connected accounts, including qualifying Custom accounts, could not use a Stripe-hosted dashboard. The platform had to collect requirements, bear loss liability, maintain a minimum API version, communicate terms updates, handle information requests, provide support and vet accounts for fraud (L39–L43).
- Platforms had to prevent, monitor and remediate fraud and unauthorized activity. Required measures included understanding customers’ businesses, preventing unauthorized account access, educating and alerting connected accounts, and analyzing the causes of incidents (L15–L22).
- The business lists were illustrative and could vary by financial services provider. Prohibited categories were ineligible, while restricted categories required enhanced review. Some cases required explicit Stripe approval. Illegal products or services were always ineligible (L53–L61, L63–L81, L83–L113).

> [!warning] Contradiction
> The guide listed money services and currency exchange as both prohibited and restricted (L73, L92). It also included multi-level marketing in both lists (L79, L105). It gave no precedence rule or assurance of approval (L53–L61, L85).

- Connected accounts also could not use a registered agent’s address or one supplied by a registered agent. Business address changes could take up to 24 business hours to appear on incoming and outgoing wires (L115–L124).
- Stripe screened applications for politically exposed persons (PEPs), including foreign senior political figures. The prohibition applied to businesses owned by PEPs (L126–L128).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-requirements-2026-11-07|treasury/connect/legacy/v1/requirements · 2026-11-07]]

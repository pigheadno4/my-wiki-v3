---
title: "Stripe — Manage external recipients using v2 APIs with legacy Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/manage-external-recipients"
raw_files:
  - "stripe-treasury-connect-legacy-v1-using-v2-with-v1-manage-external-recipients-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how an existing Treasury for platforms v1 integration could use v2 APIs to verify external recipients, check payout capabilities and manage recipient-owned payout methods for Outbound Payments v2. Stripe warned against building new v1 integrations (L9–L13, L96–L98, L224–L269).

## Key takeaways and detail locators

- Each recipient needed an `Account` with the `recipient` configuration and at least one payout method containing their payment credentials. The business was responsible for recipient interactions and verification data collection. Stripe advised regularly reviewing onboarding requirements as regulations changed (L13–L20).
- Accounts v2 creation required the recipient’s country, entity type, email, display name and intended payout capabilities. The requested methods determined additional information requirements. Multiple methods could be enabled, subject to recipient-country availability (L24–L33, L49–L59).
- Cross-border payouts for US senders were in private preview, with access requests by email. Paper checks required the recipient’s address and separate access through a Stripe representative (L33–L39, L55–L59).
- The request examples used `Stripe-Version: 2026-10-28.preview`. The account creation example supplied `requirements`, `configuration.recipient` and `identity` in the JSON body’s `include` array. Omitted include-dependent fields appeared as null regardless of their actual values (L61–L94).
- Inspect `requirements.entries` for entries whose `impact.restricts_capabilities` identified required information. Retrieve the account and confirm that each intended method’s capability was `active` before using it. The retrieval example selected `configuration.recipient` through the `include[0]` query parameter (L96–L98, L158–L175, L224–L234).
- The USBankAccount v2 guide example covered ACH and wire payouts and noted additional fees. Wire payouts required `fedwire_routing_number` (L236–L254).
- Both US bank account creation and payout method listing required `Stripe-Context` in the form `Connected account ID/Recipient ID`. The listing returned recipient-owned `PayoutMethod` objects whose IDs could be used with Outbound Payments v2 (L242–L269).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-manage-external-recipients-2026-11-07|treasury/connect/legacy/v1/using-v2-with-v1/manage-external-recipients · 2026-11-07]]

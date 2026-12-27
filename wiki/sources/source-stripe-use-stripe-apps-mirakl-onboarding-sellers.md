---
title: "Stripe — Onboard sellers for Mirakl marketplaces"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/mirakl/onboarding-sellers"
raw_files:
  - "stripe-use-stripe-apps-mirakl-onboarding-sellers-2026-11-07.md"
tags: [stripe, mirakl]
---

## Overview

The November 7, 2026 guide described how Mirakl marketplace operators could onboard sellers using Stripe Express or Custom connected accounts with the `transfers` capability. Standard accounts were unsupported. The guide also covered account updates, verification and seller communications about payouts. (L7–L11, L38–L60)

## Key takeaways and detail locators

- Creating a shop started onboarding. For email invitations, the workflow began when the seller submitted the initial Mirakl form. The onboarding job fetched new shops and the plugin added a link under **My Account** in each seller’s Mirakl back office. Sellers completed KYC/KYB on Stripe and returned to `REDIRECT_ONBOARDING`. Stripe then performed verification and could request more information. (L13–L23)
- Operators using their own onboarding flow could map the Stripe account to the Mirakl shop. The connector example used `POST /api/mappings` with the operator password generated during configuration in the `X-AUTH-TOKEN` header and `miraklShopId` and `stripeUserId` in the JSON body. (L25–L36)
- Sellers could follow the **My Account** link to update their information on Stripe. The guide described a fresh Express Dashboard login link in the shop custom field and an updated KYC status in Mirakl. Both updates also occurred when the plugin updated an account during initiation or Stripe updated it. Operators could receive an **Account updated** notification. Stripe then verified the information and could request more. (L40–L49)
- Operators were to tell sellers where to find the link and that completing Stripe onboarding was necessary to receive payouts. For additional information requests, Stripe emailed Express sellers directly. Operators had to inform Custom sellers themselves. No emails were sent in test environments. (L56–L60)

## Related

- [[stripe]]
- [[stripe-mirakl]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-mirakl-onboarding-sellers-2026-11-07|use-stripe-apps/mirakl/onboarding-sellers · 2026-11-07]]

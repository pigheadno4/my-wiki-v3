---
title: "Stripe — Treasury for platforms legacy v1 connected account supportability"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/supportability"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-supportability-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how Stripe reviewed connected accounts for the legacy v1 Treasury for platforms capability, how platforms could interpret API and Dashboard statuses, and when they could appeal a business classification. Stripe warned against building new v1 integrations because v1 lacked many features introduced in v2 (L11–L17, L30–L34, L42–L46).

## Key takeaways and detail locators

- Connected accounts had to meet Treasury requirements and operate a supportable business. When a platform requested `treasury`, Stripe evaluated the account’s URL and product descriptions against Fifth Third Bank’s policy standards. Most reviews finished immediately, but insufficient information could leave a review inconclusive. Stripe recommended collecting valid URLs and detailed, multi-sentence product descriptions during onboarding (L13–L17).
- Outstanding requirements appeared in `requirements.currently_due`. The guide illustrated how to retrieve the connected account’s `treasury` capability. In the Dashboard, platforms could filter connected accounts by Treasury capability status and check **Actions required** under Activity. Any outstanding Treasury requirements made the capability appear **Inactive** in Settings, so that label alone did not establish rejection (L21–L28, L38–L40).
- With no outstanding requirements and a favorable review, `capabilities.treasury` became `active` and the account could access Treasury features. Settings showed **Active** with no Treasury actions required (L32, L44).
- With no outstanding Treasury requirements but a review still underway, `capabilities.treasury` was `pending` and `business_profile.mcc` appeared in the capability’s `requirements.pending_verification`. The account lacked access pending a favorable decision. The Dashboard showed a banner and a pending status. The platform could only monitor the outcome (L33, L45).
- If Stripe found the business unsupportable, `capabilities.treasury` became `inactive`, `requirements.disabled_reason` was `rejected.unsupported_business`, and `business_profile.mcc` appeared in `requirements.currently_due`. The account could not access Treasury features (L34).
- For a prohibited or restricted business classification, the Dashboard’s **Actions required** task identified the classification and offered an appeal. The platform could provide additional business details or confirm that the account no longer offered any listed products or services. If Stripe upheld the classification, Settings showed `inactive` and a tooltip explained the rejection (L46).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-supportability-2026-11-07|treasury/connect/legacy/v1/account-management/supportability · 2026-11-07]]

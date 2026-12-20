---
title: "November 2026 Connect additional verification"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/additional-verifications"
raw_files:
  - "stripe-connect-additional-verifications-2026-11-07.md"
tags: [stripe, connect, identity, verification, onboarding]
---

## November 2026 Connect additional verification

The November 7, 2026 Connect guide describes supplemental identity checks for connected accounts. Platforms can collect additional information through Connect Onboarding or embed Stripe Identity in custom onboarding. The guide describes requesting a government-issued identity document, matching photo ID to selfies, accessing captured images or extracted data, and receiving status updates and error messages (raw lines 7–17).

Platforms can restrict payouts or payments based on verification status or volume thresholds. The guide uses checks before a first payout or before payment acceptance as examples. Automated checks are probabilistic and valid users can fail, so Stripe calls for a manual review path for rejected users (lines 15–25).

### Access and separate workflows

Access to supplemental verification was invite-only in this capture. Linked W-8 and W-9 collection during US Connect onboarding was separately private preview. The guide also links international tax reporting. It supplies no access outcome, threshold values, request fields or error enums for supplemental verification (lines 27–37).

- [[source-stripe-connect-tax-id-additional-verification#November 2026 Connect Tax ID Additional Verification]] — US private-preview name and TIN evidence and four enforcement modes.

- [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview]] — Non-US Platform Tax Reporting scope, availability and supported workflow.

- [[source-stripe-connect-platform-tax-reporting-collection#November 2026 non-US platform tax data collection]] — Non-US platform tax data collection, validation and verification in private preview.

## Related Pages

- [[stripe]], [[stripe-index#Additional Stripe documentation]], and [[stripe-accounts-v2#Accounts and configurations]] — provider and adjacent Connect routes.
- [[source-stripe-acceptable-verification-documents#Document and submission requirements]] — separate document acceptance and submission guide.
- [[source-stripe-api-identity-verification-sessions-create#Check configuration and user association]] — separate VerificationSession reference.

- [[source-stripe-connect-identify-forms-missing-information#November 2026 Connect tax forms missing information]] — Dated Connect 1099 missing tax information and correction routes.

## Raw Sources

- [[raw/stripe-connect-additional-verifications-2026-11-07|Connect additional verifications, 2026-11-07]]

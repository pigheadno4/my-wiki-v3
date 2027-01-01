---
title: "November 2026 Stripe Identity insights"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/insights"
raw_files:
  - "stripe-identity-insights-2026-11-07.md"
tags: [stripe, identity, verification, review]
---

## November 2026 Stripe Identity insights

The November 7, 2026 guide describes Insights as model-generated signals for manual review and customer support. A submitted VerificationSession can show the signals generated for it in a Dashboard panel (raw lines 5–9 and 46–48).

- A `Level` insight expresses risk as low, elevated or high. A `Label` indicates presence or absence, and some labels are neutral. The guide defines a blocking high-risk outcome as “unverified” and separately marks some binary labels as blocking in the tables. It leaves binary evaluation and combined verdict logic open (raw lines 11–17 and 23–44).
- In the document table, authenticity, fraud, physical-document detection and risky network behavior are blocking. Activity on the Stripe network, barcode or machine-readable-zone signals and image blurriness are marked nonblocking (raw lines 19–31).
- In the selfie table, face-to-document match and liveness are blocking. A duplicate selfie alone is nonblocking. A duplicate selfie with mismatched document data blocks only when the account has synthetic identity protection enabled (raw lines 33–44).

The guide describes Dashboard signals and uses “unverified” as decision wording. For API status enums and output fields, see the separate Session and Report references. The capture supplies no numerical cutoff or Insights API schema (raw lines 11–48).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-reports-object#Report type and check results|VerificationReport check results]]
- [[source-stripe-api-identity-verification-sessions-object#Status and results|VerificationSession status and results]]
- [Document verification checks](https://docs.stripe.com/identity/verification-checks.md?type=document), [selfie verification checks](https://docs.stripe.com/identity/verification-checks.md?type=selfie) and [synthetic identity protection](https://docs.stripe.com/identity/review-tools.md#biometric-duplicates)

## Raw Sources

- [[raw/stripe-identity-insights-2026-11-07|November 2026 Stripe Identity Insights guide]]

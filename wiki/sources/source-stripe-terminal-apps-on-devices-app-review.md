---
title: "Stripe Terminal: Apps on Devices — Prepare for App Review"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/terminal/features/apps-on-devices/app-review"
original_format: webpage
raw_files:
  - "stripe-terminal-features-apps-on-devices-app-review-2026-12-29.md"
  - "stripe-terminal-features-apps-on-devices-app-review-2026-11-07.md"
  - "stripe-terminal-apps-on-devices-app-review-2025.md"
tags: [stripe, stripe-terminal, apps-on-devices, app-review, p2pe, verifone]
---

## December 29, 2026 · Prepare for app review

Build and test your Stripe Terminal app on a DevKit and confirm it accepts sandbox payments before submitting it for review. Stripe requires review before deployment for apps from users of its P2PE solution and all apps intended for Verifone devices.

- Automated approval applies to apps used on Stripe readers without P2PE, apps intended exclusively for DevKit development and testing, or re-uploads of APKs Stripe previously reviewed and approved. All deployed apps must follow the review guidelines.
- Collect sensitive card and PIN information through the reader. Omit manual entry of PINs, authentication values and payment information. Provide self-contained review instructions with login information if applicable and a fixed authentication code valid indefinitely if applicable. Reviewer credentials must prevent sensitive access and side effects. Allowlist `65.87.144.8/32–65.87.144.11/32` for the app.

On November 7, 2026, Stripe already directed developers to test on a DevKit and accept sandbox payments, and described the Terminal SDK payment prompt (lines 37–49). On December 29, 2026, it added an upfront DevKit checklist and explicitly placed the SDK prompt after reader discovery and connection (lines 17–20, 42–54). Review eligibility and timing remained unchanged (November lines 9–15, 19–25, December lines 9–15, 24–30).

Evidence — [[raw/stripe-terminal-features-apps-on-devices-app-review-2026-12-29|Prepare for app review, December 29]] · Lines 9–20, 24–30, 40–54 and 62–81 cover approval paths, preparation, review timing, payment collection and reviewer access.

Related — [[stripe]] · [[stripe-terminal-apps-on-devices]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's app review process for [[stripe-terminal-apps-on-devices|Apps on Devices]] varies by use case. Before deployment, Stripe requires manual review for apps from users of its Point-to-Point Encryption (P2PE) solution and all apps intended for Verifone devices. The May 1 and November 7, 2026 captures describe the same review paths and timing. November adds an app allowlist instruction.

## Automated Approval

The guide lists three qualifying cases.

- The app runs on Stripe readers without P2PE. You can limit compatible device types to Stripe readers such as the S700/S710.
- The app is intended only for development and testing on a DevKit. You can limit compatible device types to DevKit readers such as the S700/S710 DevKit.
- You re-upload an APK that Stripe previously reviewed and approved.

The November guide routes the compatible-device setting to [Dashboard upload](https://docs.stripe.com/terminal/features/apps-on-devices/submit.md?dashboard-or-api=dashboard#upload-your-app).

## Manual Review Process

The developer supplies instructions with the submission. Stripe then reviews the submitted device asset version without requiring further developer action during review. Stripe installs the app on a Terminal smart reader and follows those instructions, focusing on the payment collection UI. Stripe approves the app for deployment and notifies the developer if the reviewer finds no issues.

Stripe typically reviews apps within two working days from submission. Most submissions receive a review within five working days. Exceptional cases can take longer, and incomplete information can delay a review or cause a submission to fail. These estimates create no obligation for Stripe or its affiliates.

Stripe can reject the app if reviewers cannot follow the instructions, features might put payment information at risk, or technical defects prevent a full review.

## App Review Guidelines

These guidelines apply to all apps deployed on Stripe Terminal devices regardless of review path.

- Stripe encourages platforms to build a multi-tenant app with per-business configuration to avoid individual app submissions.
- Use the Terminal reader running the app to collect sensitive card and PIN information. The app must omit UI for manual entry of PINs, authentication values, or payment information.
- During development and testing, accept sandbox payments on a DevKit so Stripe can review with a physical Terminal test card. If live payments are necessary, accept a minimal charge such as 1 USD or its equivalent in another currency.
- Use the DevKit before review to fix defects that prevent installation, crash the app before payment UI interaction, or prevent reader discovery or connection.
- Provide self-contained instructions with login information if applicable, a fixed authentication code valid indefinitely if applicable, the route to the payment UI, and a full test walkthrough. Reviewer credentials must prevent access to sensitive information and functionality with side effects, such as placing a real food order.
- The November 7, 2026 guide instructs developers to allowlist `65.87.144.8/32–65.87.144.11/32` for the app.

## Related Sources

- [[source-stripe-terminal-apps-on-devices-build]] — DevKit development and testing
- [[source-stripe-terminal-apps-on-devices-submit]] — upload, submission, and review status
- [[source-stripe-terminal-apps-on-devices-deploy-dashboard]] — Dashboard deployment and progressive rollout after approval
- [[source-stripe-terminal-apps-on-devices-deploy-api]] — API deployment after approval

## Raw Sources

- [[raw/stripe-terminal-features-apps-on-devices-app-review-2026-12-29|December 29, 2026 · Prepare for app review]]

- [[raw/stripe-terminal-features-apps-on-devices-app-review-2026-11-07]] — full guide captured November 7, 2026
- [[stripe-terminal-apps-on-devices-app-review-2025]] — full guide captured May 1, 2026

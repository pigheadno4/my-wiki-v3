---
title: "Stripe Terminal: Apps on Devices — Submit Your App"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/apps-on-devices/submit"
raw_files:
  - "stripe-terminal-features-apps-on-devices-submit-2026-12-29.md"
  - "stripe-terminal-features-apps-on-devices-submit-2026-11-07.md"
  - "stripe-terminal-apps-on-devices-submit-2025.md"
tags: [stripe, stripe-terminal, apps-on-devices, app-review, dashboard, webhooks]
---

## December 29, 2026 · Submit your app

Before uploading or submitting an Android app, enable Stripe Terminal Apps on Devices for your account if needed. Verify that the app meets the review guidelines and that the APK is a release build within the applicable size limit.

- Once you finalize the app, you must submit it to Stripe. In the Dashboard, open **Terminal → Software → Create app**, enter the app and package names, select compatible devices and upload the APK. Add reviewer instructions if the app requires review, enter one or more notification email addresses and select **Submit for review**.
- Monitor review results by email, on the Dashboard app details page or through your webhook endpoint. `terminal.device_asset_version.app_review_approved` permits deployment. `terminal.device_asset_version.app_review_rejected` requires you to fix the problem and resubmit. The Dashboard Events page lists webhook events.
- Deployment is a separate step. The December guide links to Dashboard deployment.

November 7, 2026 began with submission after finalizing the app and advised following review guidelines if review was required (lines 9–11). December 29, 2026 adds account enablement before upload or submission and explicit checks for guideline compliance, a release build rather than a debug build, and APK size (lines 9–18). The Dashboard steps, conditional reviewer instructions and review outcomes remain the same (November 7, lines 13–38, December 29, lines 20–40). The next-step link changed from API deployment to Dashboard deployment (November 7, line 42, December 29, line 44). The edit establishes neither a new enforcement date nor removal of API deployment.

Evidence — [[raw/stripe-terminal-features-apps-on-devices-submit-2026-12-29|Submit your app, December 29]] · December 29, 2026, line 9 and Before you begin, lines 11–18. Upload your app, lines 20–30. Monitor the status, lines 32–40. Next steps, lines 42–44.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The 2026-05-01 and 2026-11-07 [[stripe]] Terminal captures describe submitting a finalized Apps on Devices APK through the Stripe Dashboard and monitoring its review status.

## Upload Flow (Dashboard)

In **Terminal → Software**, select **Create app**, enter the app name and package name, and open the APK upload window.

1. Choose compatible device types.
2. Upload the APK file.
3. Add instructions for the Stripe reviewer if the app requires review. See [[source-stripe-terminal-apps-on-devices-app-review]] for review eligibility and guidelines.
4. Enter one or more notification email addresses.
5. Select **Submit for review**.

## Monitor Status

| Channel | What it provides |
| --- | --- |
| Email | Stripe sends the review result to the addresses entered at submission. |
| Dashboard | The app details page shows review status. The Events page lists webhook events. |
| Webhook | Stripe sends the review outcome to the configured webhook endpoint. |

- `terminal.device_asset_version.app_review_approved` means Stripe has approved the app for deployment.
- `terminal.device_asset_version.app_review_rejected` means the developer must fix the issue and resubmit the app for review.

## Next Steps

After approval, deployment is a separate step. See [[source-stripe-terminal-apps-on-devices-deploy-dashboard]] for the Dashboard path. The November submission capture links to the [API deployment guide](https://docs.stripe.com/terminal/features/apps-on-devices/deploy-with-api.md). The separate November API guide describes access as private preview. See [[source-stripe-terminal-apps-on-devices-deploy-api]].

## Related

- [[stripe-terminal-apps-on-devices]] — app lifecycle and device deployment routes

## Raw Sources

- [[raw/stripe-terminal-features-apps-on-devices-submit-2026-12-29|December 29, 2026 · Submit your app]]

- [[raw/stripe-terminal-features-apps-on-devices-submit-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-terminal-apps-on-devices-submit-2025|Stripe Terminal app submission guide captured 2026-05-01]]

## Related raw API references

- [[raw/stripe-terminal-features-apps-on-devices-submit-2026-11-07|Stripe Terminal app submission guide captured 2026-11-07, including corrected deployment navigation]]

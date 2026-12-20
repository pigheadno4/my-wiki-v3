---
title: "November 2026 Connect Express Dashboard Login Links"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/integrate-express-dashboard"
raw_files:
  - "stripe-connect-integrate-express-dashboard-2026-11-07.md"
tags: [stripe, connect, express-dashboard]
---

## November 2026 Connect Express Dashboard Login Links

The [[stripe|Stripe]] walkthrough uses the v1 Login Link API to send an Express connected account holder from the platform to the account-specific Express Dashboard login page.

### Create and redirect

When the account holder intends to open the Dashboard, the platform calls `POST /v1/accounts/{connected_account_id}/login_links` with its secret key on the server and redirects to the returned `url`. The example response shows `object=login_link`, a creation timestamp and a sample URL. Redirect from within the platform only. Stripe instructs platforms to keep these links out of external channels, including email and text.

A Login Link opens the Express Dashboard login page. It is separate from the hosted onboarding or account-update Account Link. Stripe sends a separate authentication code to the account email or by SMS to the account phone number, and the account holder enters that code on the Express Dashboard login page.

### Recover access to the phone number

If the holder cannot access the existing phone number, they select **I no longer have access to this phone number**, enter the verification code received at the account email and update the phone number. Stripe then redirects them to the login page and sends an SMS authentication code to the new number. The walkthrough gives no Login Link lifetime, failure schema or Accounts v2 endpoint contract. The response and recovery steps are documentation and example evidence.

## Related Pages

- [[source-stripe-connect-express-dashboard#Related Pages]]
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]]
- [[source-stripe-api-account-links-create#Related raw API references]]
- [[source-stripe-connect-hosted-onboarding#Secure redirects and status]]

## Raw Sources

- [[raw/stripe-connect-integrate-express-dashboard-2026-11-07|Integrate the Express Dashboard in your platform]]

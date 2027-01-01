---
title: "Stripe Account Setup"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/set-up"
raw_files:
  - "stripe-get-started-account-set-up-2026-12-29.md"
  - "stripe-get-started-account-set-up-2026-11-07.md"
tags: [stripe, dashboard, account, security]
---

## December 29, 2026 · Set up your account

You can test Stripe services in a sandbox after creating an account. To use a service in live mode, verify your business and complete that service’s activation requirements.

- If you only build and test Stripe Apps without accepting payments, you can skip payment processing setup. Business verification still requires business information. Marketplace publication requires account activation with a verified email address and business details, plus compliance with Marketplace requirements and restrictions.
- You can complete business verification in the Dashboard or submit verification information through the optional Stripe CLI tools plugin. Its account and person operations require `--live` and credentials stored by `stripe login`. Sandbox and test credentials are unsupported. Have any AI agent draft commands with placeholders, then enter personal information and run the commands yourself.

On 2026-11-07, the guide directed readers to the Dashboard and described customer-facing business details without a payment acceptance condition (lines 11–15, 23–32). On 2026-12-29, it distinguishes Apps-only testing from Marketplace publication, clarifies verification for nonpayment accounts, qualifies customer-facing disclosure by payment acceptance and documents optional live-mode CLI verification (lines 15–19, 27–38, 40–57). Both captures require business verification and service-specific activation for live use and a new account to change the primary country after live service activation (November lines 15–19, December lines 19–23).

Evidence — [[raw/stripe-get-started-account-set-up-2026-12-29|Set up your account, December 29]] · Lines 11–23 and 27–38 cover setup, Stripe Apps and public information. Lines 40–57 cover CLI verification and personal information.

Related — [[stripe]] · [[stripe-account-setup]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 setting up a Stripe account

Create an account, complete the account safety and security checklist, and verify your business in the Dashboard. Stripe asks for details about the business, its product and your relationship to the business for its KYC obligations. It can request more information or verification as you use more services.

A new account can test services in a sandbox. Live use requires business verification and completion of the specific service’s activation requirements. After a Stripe service is activated on a live account, the guide says the business origin country cannot change. Create a new account to use a different supported primary country.

- [[raw/stripe-get-started-use-cases-startup-2026-11-07]] — Dated startup setup and Payment Links walkthrough.

### Public business information

During verification, provide the business name and website, support email, phone, address and website, and a recognizable statement descriptor. Customers can see these details on card statements or Stripe receipts. Update them in public Account settings.

### Secure or close the account

Stripe recommends storing secret keys in a vault, using restricted keys where possible, using unique passwords and scoped team invitations, updating systems and browsers, and avoiding unexpected email login links. It supports passkeys, security keys, authenticator apps and SMS for 2FA, with passkeys or security keys preferred and SMS as a last resort.

The guide says an account can be closed at any time. Stripe recommends leaving it dormant if you might need financial data or need to resolve a dispute. The detailed closure procedure is separate.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-checklist#November 2026 Stripe account checklist]]
- [[source-stripe-get-started-account-multiple-accounts#November 2026 managing multiple Stripe accounts]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-branding#November 2026 Stripe account branding]]

## Raw Sources

- [[raw/stripe-get-started-account-set-up-2026-12-29|December 29, 2026 · Set up your account]]

- [[raw/stripe-get-started-account-set-up-2026-11-07|November 2026 capture]]

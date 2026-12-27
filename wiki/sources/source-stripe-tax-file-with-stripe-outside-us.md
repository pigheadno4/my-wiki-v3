---
title: "Stripe — Automated tax filing outside the US"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/file-with-stripe-outside-us"
raw_files:
  - "stripe-tax-file-with-stripe-outside-us-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described automated quarterly filing for eligible Canadian simplified GST/HST registrations and EU Non-Union OSS registrations through Ireland. Merchants needed Tax Complete and Stripe’s approval, remained responsible for reviewing returns and paying tax authorities, and retained their statutory obligations.

## Key takeaways and detail locators

- **Enrollment.** Merchants had to set up Stripe Tax, add their registrations, subscribe to Tax Complete and provide business and filing information through Dashboard Tax locations. Stripe had to accept the application and confirm the first supported reporting period. Neither scheme covered periods before registration took effect. The guide directed merchants to Stripe for availability and pricing. (L20–44, L70, L100, L129–131)
- **Canadian coverage.** The simplified regime generally applied to qualifying non-residents who did not carry on business in Canada or hold normal GST/HST registration. Eligible supplies could include specified cross-border digital products and services and certain platform-based short-term accommodation. Stripe covered only supply types confirmed during application. Exclusions included normal GST/HST, separately administered provincial sales taxes, physical goods, other supplies requiring normal treatment and input tax credits. The guide instructed simplified registrants to omit GST/HST on services sold to business customers providing a GST/HST registration number and add that ID to the Customer record. (L62–72)
- **Canadian filing currency.** CAD was standard. Eligible non-residents needed CRA approval for the relevant reporting periods to file and pay in USD or EUR. Required filing information included the simplified business number, CRA effective date, four-digit NETFILE access code and filing currency. (L28–32)
- **Irish Non-Union OSS coverage.** Businesses without an establishment or fixed establishment in the EU had to report all qualifying services supplied to non-taxable persons across EU member states through the scheme once registered. The OSS ID was distinct from a general Irish VAT number. The service excluded taxable-person B2B services, physical goods, Union OSS, IOSS, local VAT returns, activities outside the scheme and input VAT deductions or refunds through OSS. (L34–38, L91–100)
- **Irish filing currency.** Returns used EUR. Other currencies required the European Central Bank rate for the quarter’s last day or the next published rate if none was published that day. (L102)
- **Review and payment.** Merchants had to download each quarter’s filing information through the secure email link, check completeness and accuracy, and send corrections by Stripe’s earlier review deadline. After submission, Stripe sent instructions and a return reference for the merchant to pay the authority directly. Stripe did not automatically debit the merchant’s bank account or Stripe balance. Merchants remained liable for accuracy, completeness, tax, interest and legally assessed penalties. (L48–58, L83, L113, L121–127)
- **Deadlines.** Both returns and payments were due on the last day of the month after each calendar quarter. The CRA generally treated receipt on the next business day as timely when the due date fell on a weekend or CRA-recognized public holiday. (L74–85, L104–113)
- **Corrections after filing.** The guide directed merchants to contact Stripe promptly. Canadian returns required an adjustment rather than a replacement, with Stripe advising whether the merchant had to submit it directly. OSS corrections generally went into a later return within three years of the original deadline. Stripe could confirm whether it could include the correction. After that window or in some deregistration cases, the merchant might need to contact the member state of consumption directly. (L115, L119–125)
- **Record retention.** Canadian supporting records had to be kept for six years after the relevant year ended, longer if required by the CRA or while an objection or appeal remained unresolved. OSS records had to support verification, remain electronically available to the relevant authority and be kept for 10 years from December 31 of the transaction year. (L87, L117)
- **Private preview.** The guide placed other countries and registrations in private preview and offered an email waitlist for global filing and registrations. A request did not establish access. (L16–18, L133–145)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-file-with-stripe-outside-us-2026-11-07|tax/file-with-stripe-outside-us · 2026-11-07]]

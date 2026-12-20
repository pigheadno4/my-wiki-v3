---
title: "November 2026 Connect tax form delivery"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/deliver-tax-forms"
raw_files:
  - "stripe-connect-deliver-tax-forms-2026-11-07.md"
tags: [stripe, connect, tax-reporting, 1099, delivery, preview]
---

## November 2026 Connect tax form delivery

The November 7, 2026 [[stripe|Stripe]] guide distinguishes filing a 1099 from furnishing the payee's Copy B with the TIN redacted to its last four digits. It describes postal delivery unless the payee consents to electronic-only delivery, with electronic plus postal delivery as an option without paperless consent. The guide describes delivery on the first filing with a revenue authority, including the earlier of IRS and state filings (raw lines 9–27).

### Stripe-built e-delivery

Full Dashboard delivery requires non-tax Dashboard access. Express delivery covers accounts with non-tax Express access and accounts whose onboarding and management the platform owns. For the second path the guide describes Express as a fallback when embedded components are not configured for tax reporting. Embedded delivery supports accounts that already interact with embedded components or are fully managed and onboarded by the platform. The guide lists multi-user accounts, vendors without a Stripe account and multiple accounts with the same email on the platform as exclusions from Stripe-built e-delivery. Stripe-built online viewing and download require e-delivery consent. Later consent after paper forms were sent applies to future years (raw lines 29–42 and 62–83).

Only a Tax Analyst or Administrator can edit **Optimize for e-delivery**. Embedded delivery requires the Documents component. Stripe recommends Account management for collecting consent and editing information. Configure both Site links for delivery email routing. Consent displays only when the connected account has an email. The example labeled as checking an email sends an `email` field in the request and should not be treated as a read-only lookup (raw lines 44–85).

- [[raw/stripe-connect-platform-embedded-taxes-walkthrough-2026-11-07]] — Stripe-built embedded 1099 e-delivery walkthrough and date-scoped interface capture.

- [[raw/stripe-connect-supported-embedded-components-documents-2026-11-07]] — Embedded Documents 1099 display and consent navigation capture.

- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect 1099 tax form settings]] — US Connect 1099 settings, calculation method, consent and delivery.

- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect tax reporting tests]] — Connect tax reporting test scope and workflow limitations.

### Platform-built delivery with the preview API

The capture labels the Tax Forms API private preview. This workflow puts e-delivery consent, user access and identity changes on the platform. An Accounts v1 update records grant or revocation; the grant example sets `settings[tax_forms][consented_to_paperless_delivery]=true`. In the 1099-K example, an all-account postal setting can still require mailing. The guide's List request uses `2026-10-28.preview` with `retrieve_tax_forms_beta=v1`, and its Files PDF request uses `2022-11-15` with that beta token. Separately, the guide requires a webhook endpoint configured with the Tax Forms API beta header to receive `tax.form.updated`. Its fictitious notification flow sends email after determining IRS acceptance. Jurisdiction acceptance and form finalization are distinct, and no webhook payload or delivery result is shown (raw lines 87–138).

- [[source-stripe-connect-platform-tax-reporting-delivery#November 2026 non-US Connect platform tax report delivery]] — Non-US Connect tax report delivery, manual transmission and scoped download support.

### Postal delivery

For the dated 2027 postal workflow, Stripe gives a January 22, 2027 filing cutoff for a postmark by February 1, 2027 and requires a valid US return address. A deliverable PO box can be supplied on the tax form via editor or CSV. The guide distinguishes that from the connected account's address. CSV postal overrides also affect state mailing (raw lines 140–148).

## Related Pages

- [[stripe-tax-reporting-forms#Related routes]] and [[stripe-tax-reporting-forms#List, retrieve, and PDF]] — Forms and retrieval routes.
- [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing]] — Form state and jurisdictional filing result.
- [[source-stripe-api-tax-reporting-forms-list]] and [[source-stripe-api-tax-reporting-forms-pdf#Download]] — Separate operation-specific header and wire references.

## Raw Sources

- [[raw/stripe-connect-deliver-tax-forms-2026-11-07|Connect delivery of 1099 tax forms, captured 2026-11-07]]

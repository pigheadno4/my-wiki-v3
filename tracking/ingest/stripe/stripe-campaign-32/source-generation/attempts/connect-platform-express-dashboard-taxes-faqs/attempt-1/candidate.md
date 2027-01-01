---
title: "November 2026 Express Dashboard tax form e-delivery"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/express-dashboard-taxes"
raw_files:
  - "stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md"
  - "stripe-connect-express-dashboard-taxes-2026-11-07.md"
tags: [stripe, connect, tax-reporting]
---

## November 2026 Express Dashboard tax form e-delivery

This [[stripe|Stripe]] Connect guide documents three interfaces for U.S. 1099 delivery and the November 2026 pre-filing outreach cycle. It covers delivery and troubleshooting for platform-issued forms.

### Interface and consent

- Existing Express Dashboard users can manage tax information, forms and delivery preferences. Some accounts whose platform otherwise manages the full experience can claim Express access when they receive an invitation. Stripe says it does not invite accounts to Express if the platform set up embedded components or did not enable delivery through a Stripe-built interface.
- Embedded delivery requires platform opt-in to delivery through a Stripe-built interface, configured embedded components and component links. For existing full Stripe Dashboard users, the guide dates access to consent for platform-issued forms and view them to the 2025 tax season.
- With Stripe-built e-delivery and advance collection enabled, Stripe says outreach begins the week of November 3, 2026 and waits seven days after the platform enables advance collection. The guide says accounts below the 2026 invitation thresholds of $2,000 for NEC/MISC or $20,000 and 200 transactions for K do not receive an invitation. The `Sent` status records attempted outreach. `Queued` and `Not eligible` show that Stripe has sent no invitation.
- When the platform enables e-delivery alone, filing initiates postal delivery for accounts without consent. Consent given after filing applies to the following tax year. Stripe cannot deliver electronically without an account email and attempts paper delivery when the platform opted into it and the form has a valid address. The optional request for a paper copy is specific to Express Dashboard and paper-enabled platforms.

### Contact details and corrections

- Stripe uses the primary user's email for existing Express accounts. For accounts newly claimed through eligible outreach, Stripe uses the email the user claimed with, or the account email before claim. The guide lists account updates, a dedicated Dashboard CSV upload and a Payee Details edit as year-over-year contact update routes. Keep these separate from the 1099 product's `email_address` CSV field, which the guide says cannot update the account email and does not carry over.
- Changes to name, SSN or EIN, and address can reach unfiled platform forms unless the form information was overridden. The guide allows up to 24 hours for synchronization and states a February 12 stop date for the tax year. After filing, the platform can choose to correct or leave the form as filed. Stripe limits corrections to IRS-accepted forms and gives 48–72 hours after the correction filing for potential payee notification. Updated sensitive PII such as SSN or EIN is withheld from the platform API.

### Verify the right artifact

- A consented payee downloading a form enters the last four digits of the TIN as they appear on that particular form, including for prior years. The guide separately describes IRS TIN verification when a qualifying capability is applied and its threshold is met. A mismatch, failure to re-accept required terms or failure to supply requested identity proof can restrict payouts in the documented circumstances.
- Express account claiming has its own identity questions and possible manual review or lockout after repeated failures. The platform can check claim status and reset claim attempts in the 1099 Dashboard. If the details on file differ from what the connected account owner expects, a platform user with the correct role can update the connected account directly. The 1099 Dashboard cannot make that account-data update. The source reports the documented workflow only.

#### November 2026 Express Dashboard tax support FAQs

The November 7, 2026 FAQ helps platforms support Express pre-filing confirmation and 1099 e-delivery. When the platform opts into Express e-delivery and advance collection, use the **Stripe merchant ID** filter in the **1099** tab for platform support lookup of the form and its pre-filing status. **Queued** awaits outreach, **Sent** records a send, **Not eligible** can reflect missing email, the threshold or account configuration, and **Not Sent** means an eligible account missed the invite cutoff. **Sent** does not confirm receipt. Check spam and use self-serve resend with the matching account email. If needed, check eligibility, correct the connected account email and choose **Request pre-filing confirmation**. The email edit updates the connected account for later seasons. See [pre-filing status and support steps](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L17-L63) and [[#Interface and consent|delivery setup and consent]].

For a failed claim, confirm the actual owner and verify the saved name, date of birth and ID number. **Not claimed, no attempts left** calls for a platform reset. **Not claimed** with access still unavailable calls for verifying current details and sending a fresh invite. **Claimed** records access. For a business-versus-personal tax identity change, an authorized role updates the connected account’s business type and entity data and checks the 1099 afterward. Tax Analysts cannot edit connected account information. Lost-phone recovery requires access to the email on the connected account. See [claim, identity and phone support](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L65-L111).

Optional Post Delivery must be configured before filing for the documented Express postal toggle. It changes preferences and provides no one-off mailing. Split or standalone forms are ineligible for e-delivery. For multiple accounts on the same platform sharing an email, pre-filing sends at most five emails, while e-delivery sends one per account. Rejected or deleted accounts cannot log in; disconnected accounts are ineligible for pre-filing confirmation and e-delivery. Missing email or below-threshold accounts are excluded from outreach. See [paper preferences](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L113-L126) and [delivery edge cases](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L283-L291).

The payee-facing template separates pre-filing outreach from the notification that a form is available. Its generic January 31 and USD 600 wording sits alongside separate February 1, 2027 and USD 2,000 passages. Preserve these as sample text for distinct questions. For the formal guide’s 2026 form-specific invitation thresholds and consent scope, see [[#Interface and consent|Interface and consent]], and for form-specific filing see [[stripe-tax-reporting-forms#Related routes|tax reporting routes]]. Editing a filed form in Express shares details with the platform. The platform must file a correction for a changed form to appear, and the FAQ allows up to 72 hours after correction filing for the notice. See [[#Contact details and corrections|Contact details and corrections]], [template dates and thresholds](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L132-L202) and [correction notice](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L232-L236). The capture contains no observed outreach, claim, delivery or filing result.

## Related Pages

- [[stripe-tax-reporting-forms#Related routes]]
- [[source-stripe-connect-deliver-tax-forms#November 2026 Connect tax form delivery]]
- [[source-stripe-connect-express-dashboard#Related Pages]]

## Raw Sources

- [[raw/stripe-connect-express-dashboard-taxes-2026-11-07|Deliver tax forms with an interface built by Stripe]]
- [[raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07|Platform Express Dashboard tax support FAQs (2026-11-07)]]

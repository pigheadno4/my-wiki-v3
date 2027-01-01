---
title: "November 2026 Express Dashboard tax form e-delivery"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/express-dashboard-taxes"
raw_files:
  - "stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-12-29.md"
  - "stripe-connect-platform-express-dashboard-taxes-faqs-2026-12-29.md"
  - "stripe-connect-express-dashboard-taxes-2026-12-29.md"
  - "stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md"
  - "stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-11-07.md"
  - "stripe-connect-express-dashboard-taxes-2026-11-07.md"
tags: [stripe, connect, tax-reporting]
---

## December 29, 2026 · Express Dashboard 1099 walkthrough for platforms

Platform support teams can distinguish the optional pre-filing confirmation email from the form-ready email after filing. The December 29, 2026 walkthrough illustrates Express 1099 delivery for connected accounts without Connect embedded components and directs platforms using embedded components on their own site or app to a separate walkthrough.

- Enabling e-delivery for tax year 2026 gives connected accounts without embedded components access to Express Tax Forms. Platforms can separately enable pre-filing confirmation. If enabled, Stripe emails eligible connected accounts starting the week of November 3, 2026. To prevent accounts that do not normally use Express from accessing it or to avoid Stripe email outreach, select postal delivery and disable electronic delivery (lines 21–31).
- **Confirm information** opens account creation, login or the next step according to existing access and sign-in status. After phone verification, only users who just claimed access and have yet to onboard to Express face the additional identity check. Repeated mismatches prompt them to check their details with the platform (lines 40–63).
- Users can temporarily skip tax confirmation. With 1099 capabilities applied, an updated name and TIN combination that fails IRS matching can block the account. Stripe asks verified users who change their name or TIN to re-sign its terms. If Stripe cannot complete KYC using the information provided, payouts are blocked until users return to Express and correct their information (lines 65–75).
- After confirmation, Stripe requests paperless consent. Consenting users can request an additional paper copy if the platform enabled optional postal delivery. Without consent, users cannot download the form or clear the Dashboard prompt. Stripe directs platforms to enable paper delivery for those recipients (lines 77–85, 102).
- The walkthrough illustrates a separate form-ready email after the platform files. Download requires consent and platform availability. Stripe prompts most owners to enter the last four digits of the TIN on that form. Personal identity updates, including changes to name, address, business type or TIN, block downloads for 24 hours (lines 87–100).

On November 7, 2026, the introduction described managing connected accounts’ 1099 forms and both email sections used the same heading (lines 5–9, 25–30, 79–82). On December 29, 2026, Stripe addresses platform support teams directly, distinguishes confirmation before filing from form retrieval afterward, routes embedded experiences to their own walkthrough and directs individual payees to Express help or their platform (lines 5–17, 33–38, 87–90). Both captures retain the 2026 non-embedded e-delivery scope, optional pre-filing outreach, limited additional identity check, consent requirement and 24-hour download restriction after personal identity updates (November lines 13–15, 48–52, 84–94, December lines 21–23, 56–60, 92–102). The revision clarifies navigation and sequencing without establishing a new delivery default or rollout.

Evidence — [[raw/stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-12-29|Express Dashboard 1099 walkthrough for platforms, December 29]] · December 29, 2026 lines 5–17, 19–38, 40–63, 65–85 and 87–102.

## December 29, 2026 · Express 1099 troubleshooting and FAQ templates for platforms

Connected accounts that agreed to paperless delivery can request a mailed 1099 through Stripe Express only if the platform enabled Optional Postal Delivery before filing. Stripe’s December 29, 2026 guide also gives platforms troubleshooting steps and sample help-center answers that distinguish federal thresholds by form type.

- After pre-filing setup, the account holder can edit the most recent 1099 in Express Tax Forms and switch on postal delivery. This changes delivery preferences and provides no one-off mailing. The sample answer about automatic mailing without paperless consent describes a separate situation (lines 122–131, 245–249).
- With Express e-delivery and advance collection enabled, platforms can filter the 1099 tab by Stripe merchant ID. Sent records a send without confirming receipt. Ask the payee to check spam and try self-service resend with the matching account email before checking eligibility, correcting the connected account email and requesting another invitation. Missing email or earnings below the applicable threshold exclude accounts from outreach (lines 26–72, 304).
- For failed verification, confirm the owner is entering the details and check the saved name, date of birth and ID number. Reset exhausted claim attempts. If attempts remain and access still fails, verify current details and send a fresh invitation. Lost-phone recovery requires access to the account email (lines 74–96, 113–120).
- Only authorized Dashboard roles can change the connected account’s business type and entity details. Tax Analysts cannot edit the account. Check the form’s name and TIN afterward. Edits to a filed form are shared with the platform. A corrected form follows platform filing, with up to 72 hours for notification (lines 98–111, 280–284).
- Split and standalone forms cannot be delivered electronically. Disconnected accounts are excluded from pre-filing confirmation and e-delivery. Rejected or deleted accounts cannot log in. Accounts sharing an email on one platform receive at most five pre-filing emails and one e-delivery email per account (lines 296–304).

On November 7, 2026, the mailed-copy note said paperless delivery required the platform to enable Optional Post Delivery before filing. On December 29, 2026, the note explicitly attaches that prerequisite to the connected account’s postal-copy request and calls the setting Optional Postal Delivery. Both versions describe a preference change without one-off mailing (November lines 113–122, December lines 122–131). The November Express invitation sample used $600 in US calendar-year earnings and its form-receipt sample used a general $2,000 threshold. December ties the invitation example to needing a US 1099 and gives separate federal thresholds for receipt of NEC/MISC and K forms, retaining the possible lower state threshold (November lines 136–138, 178–182, December lines 151–159). December groups the existing lost-phone login steps into one answer and retains the account-email requirement (November lines 104–111, 157–159, 246–252, December lines 113–120, 198–204). These edits clarify support wording without establishing a service rollout or a change in delivery defaults.

Evidence — [[raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-12-29|Express 1099 troubleshooting and FAQ templates for platforms, December 29]] · December 29, 2026 lines 9–20, 26–72, 74–131, 137–173, 198–221, 245–253, 280–304.

## December 29, 2026 · Deliver tax forms with an interface built by Stripe

Connect platforms can enable Stripe to deliver US 1099 forms through Express Dashboard, configured embedded components or the Stripe Dashboard for accounts with existing access. The December guide expands the documented roles for helping with TIN download problems and drops the Express-only qualification for optional paper requests.

- Embedded delivery requires Stripe-built delivery, configured components and component links. Stripe skips Express invitations when the platform sets up embedded components or leaves Stripe-built delivery disabled. Accounts that fail to meet the 2026 invitation threshold of $2,000 for NEC/MISC or $20,000 and 200 transactions for K receive no invitation.
- Without an account email, Stripe cannot deliver electronically and attempts paper delivery only if the platform opted in and the form has a valid address. For Express Dashboard e-delivery, Stripe can resend invitations only to the address on file. The platform handles email updates before claim, and Stripe can assist afterward. A direct 1099 CSV import using `email_address` cannot update the account email or carry the change into later years.

On November 7, 2026, only Tax Analysts were listed for access to form information during TIN download troubleshooting. On December 29, 2026, Stripe also lists Administrators and Super Administrators (November line 119, December line 117). Both captures require platform-enabled paper delivery and owner selection for a requested mailing to the address on file. December removes November’s Express-only sentence without identifying another supported interface (November line 146, December line 144). December replaces inline invitation troubleshooting with a FAQ link (November lines 160–171, December line 158).

Evidence — [[raw/stripe-connect-express-dashboard-taxes-2026-12-29|Deliver tax forms with an interface built by Stripe, December 29]] · December 29, 2026 lines 13–31, 37–59, 77–87, 113–124, 142–158 and 162–168.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Express Dashboard tax form e-delivery

This [[stripe|Stripe]] Connect guide documents three interfaces for U.S. 1099 delivery and the November 2026 pre-filing outreach cycle. It covers delivery and troubleshooting for platform-issued forms.

### Interface and consent

- Existing Express Dashboard users can manage tax information, forms and delivery preferences. Some accounts whose platform otherwise manages the full experience can claim Express access when they receive an invitation. Stripe says it does not invite accounts to Express if the platform set up embedded components or did not enable delivery through a Stripe-built interface.
- Embedded delivery requires platform opt-in to delivery through a Stripe-built interface, configured embedded components and component links. For existing full Stripe Dashboard users, the guide dates access to consent for platform-issued forms and view them to the 2025 tax season.
- With Stripe-built e-delivery and advance collection enabled, Stripe says outreach begins the week of November 3, 2026 and waits seven days after the platform enables advance collection. The guide says accounts below the 2026 invitation thresholds of $2,000 for NEC/MISC or $20,000 and 200 transactions for K do not receive an invitation. The `Sent` status records attempted outreach. `Queued` and `Not eligible` show that Stripe has sent no invitation.
- When the platform enables e-delivery alone, filing initiates postal delivery for accounts without consent. Consent given after filing applies to the following tax year. Stripe cannot deliver electronically without an account email and attempts paper delivery when the platform opted into it and the form has a valid address. The optional request for a paper copy is specific to Express Dashboard and paper-enabled platforms.

- [[raw/stripe-connect-platform-embedded-taxes-walkthrough-2026-11-07]] — Stripe-built embedded 1099 e-delivery walkthrough and date-scoped interface capture.

- [[raw/stripe-connect-platform-express-dashboard-taxes-communication-2026-11-07]] — Draft Express 1099 opt-in communications, with formal late-consent timing covered separately.

- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax support FAQs]] — Express Dashboard support on consent, form availability, tax details and platform contact.

- [[raw/stripe-connect-platform-express-dashboard-taxes-implementation-2026-11-07]] — Implementation checklist for Express Dashboard 1099 e-delivery and advance outreach.

- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect 1099 tax form settings]] — Related 1099 settings guide gives separately scoped wording for optional paper-copy requests. Automatic postal fallback has its own conditions.

### Contact details and corrections

- Stripe uses the primary user's email for existing Express accounts. For accounts newly claimed through eligible outreach, Stripe uses the email the user claimed with, or the account email before claim. The guide lists account updates, a dedicated Dashboard CSV upload and a Payee Details edit as year-over-year contact update routes. Keep these separate from the 1099 product's `email_address` CSV field, which the guide says cannot update the account email and does not carry over.
- Changes to name, SSN or EIN, and address can reach unfiled platform forms unless the form information was overridden. The guide allows up to 24 hours for synchronization and states a February 12 stop date for the tax year. After filing, the platform can choose to correct or leave the form as filed. Stripe limits corrections to IRS-accepted forms and gives 48–72 hours after the correction filing for potential payee notification. Updated sensitive PII such as SSN or EIN is withheld from the platform API.

- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax support FAQs]] — Express Dashboard support on consent, form availability, tax details and platform contact.

### Verify the right artifact

- A consented payee downloading a form enters the last four digits of the TIN as they appear on that particular form, including for prior years. The guide separately describes IRS TIN verification when a qualifying capability is applied and its threshold is met. A mismatch, failure to re-accept required terms or failure to supply requested identity proof can restrict payouts in the documented circumstances.
- Express account claiming has its own identity questions and possible manual review or lockout after repeated failures. The platform can check claim status and reset claim attempts in the 1099 Dashboard. If the details on file differ from what the connected account owner expects, a platform user with the correct role can update the connected account directly. The 1099 Dashboard cannot make that account-data update. The source reports the documented workflow only.

- [[raw/stripe-connect-platform-embedded-taxes-walkthrough-2026-11-07]] — Stripe-built embedded 1099 e-delivery walkthrough and date-scoped interface capture.

#### November 2026 Express Dashboard tax support FAQs

The November 7, 2026 FAQ helps platforms support Express pre-filing confirmation and 1099 e-delivery. When the platform opts into Express e-delivery and advance collection, use the **Stripe merchant ID** filter in the **1099** tab for platform support lookup of the form and its pre-filing status. **Queued** awaits outreach, **Sent** records a send, **Not eligible** can reflect missing email, the threshold or account configuration, and **Not Sent** means an eligible account missed the invite cutoff. **Sent** does not confirm receipt. Check spam and use self-serve resend with the matching account email. If needed, check eligibility, correct the connected account email and choose **Request pre-filing confirmation**. The email edit updates the connected account for later seasons. See [pre-filing status and support steps](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L17-L63) and [[#Interface and consent|delivery setup and consent]].

For a failed claim, confirm the actual owner and verify the saved name, date of birth and ID number. **Not claimed, no attempts left** calls for a platform reset. **Not claimed** with access still unavailable calls for verifying current details and sending a fresh invite. **Claimed** records access. For a business-versus-personal tax identity change, an authorized role updates the connected account’s business type and entity data and checks the 1099 afterward. Tax Analysts cannot edit connected account information. Lost-phone recovery requires access to the email on the connected account. See [claim, identity and phone support](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L65-L111).

Optional Post Delivery must be configured before filing for the documented Express postal toggle. It changes preferences and provides no one-off mailing. Split or standalone forms are ineligible for e-delivery. For multiple accounts on the same platform sharing an email, pre-filing sends at most five emails, while e-delivery sends one per account. Rejected or deleted accounts cannot log in; disconnected accounts are ineligible for pre-filing confirmation and e-delivery. Missing email or below-threshold accounts are excluded from outreach. See [paper preferences](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L113-L126) and [delivery edge cases](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L283-L291).

The payee-facing template separates pre-filing outreach from the notification that a form is available. Its generic January 31 and USD 600 wording sits alongside separate February 1, 2027 and USD 2,000 passages. Preserve these as sample text for distinct questions. For the formal guide’s 2026 form-specific invitation thresholds and consent scope, see [[#Interface and consent|Interface and consent]], and for form-specific filing see [[stripe-tax-reporting-forms#Related routes|tax reporting routes]]. Editing a filed form in Express shares details with the platform. The platform must file a correction for a changed form to appear, and the FAQ allows up to 72 hours after correction filing for the notice. See [[#Contact details and corrections|Contact details and corrections]], [template dates and thresholds](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L132-L202) and [correction notice](../../raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07.md#L232-L236). The capture contains no observed outreach, claim, delivery or filing result.

#### November 2026 Express Dashboard tax form walkthrough

The November 7, 2026 walkthrough illustrates Express 1099 e-delivery for tax year 2026 for connected accounts without Connect embedded components. Platform e-delivery gives them access to the Express Tax Forms page. If the platform also enables pre-filing confirmation, eligible accounts can receive the illustrated invite starting the week of November 3. Its **Confirm information** link prompts a new user to claim access, an existing signed-out user to log in, or an existing signed-in user to continue. Phone verification uses the number on the account. The additional identity challenge applies to newly claimed users who have yet to onboard to Stripe Express. Repeated mismatches route the user to the platform to check details. See [outreach and account-claim examples](../../raw/stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-11-07.md#L9-L55).

Users can temporarily skip tax confirmation. A name/TIN mismatch after an update can block the account when a 1099 capability is applied. A verified user who changes their name or TIN is asked to sign Stripe terms again. Incomplete KYC blocks payouts until the user corrects the information. After confirmation, Stripe prompts for paperless consent, with an additional paper copy available when the platform enables optional postal delivery. See [confirmation and delivery preferences](../../raw/stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-11-07.md#L57-L77).

The walkthrough illustrates a separate form-ready email after filing. A consented user can download the form once the platform makes it available. Most owners must enter the last four TIN digits shown on that form. Changing personal identity information, including name, address, business type or TIN, blocks downloading for 24 hours. The download block is separate from the form-data synchronization interval in [[#Contact details and corrections|Contact details and corrections]]. Without consent the walkthrough excludes download and directs platforms to enable paper delivery. See [filing notice and download](../../raw/stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-11-07.md#L79-L94). The examples show no observed account claim, email delivery or download.

## Related Pages

- [[stripe-tax-reporting-forms#Related routes]]
- [[source-stripe-connect-deliver-tax-forms#November 2026 Connect tax form delivery]]
- [[source-stripe-connect-express-dashboard#Related Pages]]

- [[raw/stripe-connect-platform-express-dashboard-taxes-2026-11-07]] — Express Dashboard 1099 e-delivery entry and dated workflow links.

## Raw Sources

- [[raw/stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-12-29|December 29, 2026 · Express Dashboard 1099 walkthrough for platforms]]

- [[raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-12-29|December 29, 2026 · Express 1099 troubleshooting and FAQ templates for platforms]]

- [[raw/stripe-connect-express-dashboard-taxes-2026-12-29|December 29, 2026 · Deliver tax forms with an interface built by Stripe]]

- [[raw/stripe-connect-express-dashboard-taxes-2026-11-07|Deliver tax forms with an interface built by Stripe]]
- [[raw/stripe-connect-platform-express-dashboard-taxes-faqs-2026-11-07|Platform Express Dashboard tax support FAQs (2026-11-07)]]
- [[raw/stripe-connect-platform-express-dashboard-taxes-walkthrough-2026-11-07|Express Dashboard 1099 tax form walkthrough (2026-11-07)]]

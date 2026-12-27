---
title: "Stripe — Use Stripe to register for tax outside the United States"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/use-stripe-to-register/outside-united-states"
raw_files:
  - "stripe-tax-use-stripe-to-register-outside-united-states-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how eligible Tax Complete subscribers could ask Stripe to apply for EU Non-Union OSS VAT registration through Ireland or Canadian simplified GST/HST registration through the Canada Revenue Agency (CRA). It distinguished registration with an authority from adding an existing registration to the Dashboard and explained when earlier sales could leave the business with tax liabilities.

## Key takeaways and detail locators

- **Application process.** Under Tax → Locations → Collect and file, applicants selected any EU member country or Canada, chose **Register for me** and answered eligibility questions. **I’ve already registered** only added an existing registration for tax calculation. The guide required a business email and recommended a regularly monitored address that would remain in use through staffing changes. An “issue” status indicated that a Stripe tax expert had emailed a request for information (L40–54, L161–175, L225–235, L241–245).
- **EU eligibility.** Non-Union OSS covered services sold to individual EU consumers by businesses headquartered outside the EU with no EU fixed establishment. A separate subsidiary or local VAT registration alone did not establish one. Physical goods and B2B sales fell outside the scheme. Mixed sellers could still qualify for eligible services. The guide discussed reverse charge, Union OSS, low-value imports and domestic registrations separately (L18–38, L76–94).
- **EU submission and effective date.** A Stripe tax expert reviewed the application and submitted it to Irish Revenue within 30 days, subject to extensions for additional information. Ireland served as the Member State of identification. VAT IDs were usually issued within two weeks of submission. Stripe’s service covered prospective registration from the first day of the next calendar quarter after submission to Irish Revenue, including for businesses with existing EU sales (L58–68, L108–116).
- **EU first sales.** The guide described a VAT registration and collection obligation from the first eligible digital goods or services sale by a non-EU business to an EU customer. Stripe did not support a first-sale effective date. For that option, the guide directed businesses to Taxually or the chosen Member State’s authority, which had to receive the application stating the first-sale date by the 10th of the following month. Earlier uncovered sales could require direct registration and returns in each affected Member State. The guide also discussed voluntary disclosure (L62–64, L74, L100–106, L112–120).
- **Canadian eligibility.** Stripe supported only simplified GST/HST for qualifying non-residents selling digital products or services to Canadian customers without a Canadian physical presence or carrying on business there. Applicants could neither hold nor require normal GST/HST registration. The guide distinguished goods located in Canada from goods mailed or couriered directly from abroad. It directed businesses to Taxually for normal registration and separate provincial registrations in British Columbia, Manitoba, Quebec and Saskatchewan. Provincial obligations could arise independently of federal ones (L124–159, L193–199).
- **Canadian threshold.** The guide used taxable Canadian customer sales exceeding or reasonably expected to exceed 30,000 CAD in any 12-month period. Exempt supplies, sales to businesses providing their GST/HST registration number and sales through marketplaces already collecting GST/HST did not count. The CRA required application by the first day registration was required (L143–157, L189–191, L203–205).

> [!warning] Contradiction
> For applicants below the Canadian threshold, L207 said to enter the expected crossing date, while L205 and L211 identified the day the expectation became reasonable as the registration trigger and L211 said to enter that day. These dates can differ. The CRA determined the effective date on approval (L203–211).

- **Approval and calculation.** Stripe described submitting Canadian applications to the CRA within 30 days, subject to extensions for additional information. On approval, the CRA notified the business of its number and effective date. Stripe automatically added the registration with the confirmed date. In both regions, configured Stripe Tax calculation followed the collection start date. For Canada, it covered only transactions processed after Dashboard addition (L70, L179–185, L203–207, L215).
- **Canadian earlier sales and corrections.** The guide said not to charge GST/HST before the effective date. Businesses already over the threshold generally owed tax from the crossing date, even before receiving a number and even if they had not collected it. Late returns attracted penalties and interest. Tax collected prematurely could not be kept. The guide described refunding or crediting it within two years with a credit note, or remitting it to the CRA, depending on the circumstances (L211–221).
- **Application changes and representation.** Applicants could edit or cancel incomplete applications in the Dashboard. After submission, they could request changes or cancellation through support. Stripe could apply for simplified GST/HST without power of attorney but was not the business’s authorized CRA representative. The guide directed account-specific questions to the CRA and described separate representative authorization (L237–239, L251–255).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-use-stripe-to-register-outside-united-states-2026-11-07|tax/use-stripe-to-register/outside-united-states · 2026-11-07]]

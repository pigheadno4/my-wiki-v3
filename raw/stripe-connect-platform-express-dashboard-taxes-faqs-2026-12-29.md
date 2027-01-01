<!-- Source URL: https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Express 1099 troubleshooting and FAQ templates for platforms

Troubleshoot Stripe Express 1099 issues for your connected accounts and adapt sample answers for your help center.

> #### Find your own 1099
> 
> If your platform told you to use Stripe Express, see [how to find or download your 1099 in Stripe Express](https://support.stripe.com/express/questions/where-is-my-1099-tax-form). If you’re not sure where to find your form, contact your platform.

Familiarize yourself with the connected account experience in Stripe Express by reviewing [our product walkthrough](https://docs.stripe.com/connect/platform-express-dashboard-taxes-walkthrough.md).

We know that supporting your connected accounts during tax season can be tricky. We’ve created this guide to address the top reasons platforms contact Stripe support for help with connected accounts. We’ve assembled a set of questions and responses based on the questions connected accounts most frequently ask platforms during 1099 tax season. You can use these questions and responses as part of your own tax support strategy.

Choose where to start:

- [Troubleshoot 1099 issues for your connected accounts](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md#troubleshoot-1099-issues) for the problems platforms most often contact Stripe support about.
- [Adapt FAQs for your help center](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md#faq-templates) for sample answers to the questions connected accounts ask platforms.

## Troubleshoot 1099 issues for your connected accounts 

The following sections represent the questions platforms often contact Stripe support about during 1099 tax season, along with our recommendations for how you can proactively support your connected accounts.

### Check pre-filing email status 

If your platform opts for e-delivery through Stripe Express and enables the collection of tax information in advance using 1099 tax form settings, Stripe sends emails to the connected accounts on behalf of platforms. We do this to confirm their tax information and provide e-delivery consent through Stripe Express. To check whether we sent a pre-filing confirmation email to your connected account:

1. Head to the [1099 tab](https://dashboard.stripe.com/connect/taxes/forms) of the Tax Forms dashboard.
2. Use the filter **Stripe merchant ID** to locate the connected account’s 1099 tax form.
3. Check the Pre-filing confirmation email status and share with the payee.
![Tax form with pre-filing confirmation status](https://b.stripecdn.com/docs-statics-srv/assets/tax-forms-pre-filing-confirmation-status.15e4a385e3360ece2cd743f4285e93b3.png)

The Pre-filing confirmation property has the following statuses:

- **Queued**: This connected account is in the queue and we’ll send their pre-filing confirmation email soon.
- **Sent**: We sent this connected account their pre-filing confirmation email.
- **Not eligible**: This connected account isn’t eligible for inclusion in pre-filing confirmation. Possible reasons for ineligibility include:
  - The account is missing an email address.
  - The account is under the 1099 reporting threshold
  - The account’s configuration excludes it from eligibility. See [Edge Cases](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md#edge-cases-for-pre-filing-confirmation-and-edelivery-via-stripe-express) for more information.
- **Not Sent**: This connected account is eligible but wasn’t sent an invite prior to the cutoff date for pre-filing confirmation. See the [Tax season 2026 checklist](https://docs.stripe.com/connect/get-started-tax-reporting.md#tax-season-checklist) for more details.

### Missing pre-filing email

To assist a connected account with getting their pre-filing confirmation email: Before taking any steps in the [1099 tab](https://dashboard.stripe.com/connect/taxes/forms) of the Tax Forms dashboard, advise your connected account to:

1. Check their inbox and spam folders for email with this subject line, **Get your [Platform\_Name] 2026 tax forms faster by enabling e-delivery**.
2. Use the [self-serve tool](https://support.stripe.com/express/how-do-i-get-a-new-invite-link) to resend an invite email to themselves.

> The email address must match the one associated with their Stripe account.

If those options don’t work, head to the [1099 tab](https://dashboard.stripe.com/connect/taxes/forms) of the Tax Forms dashboard to troubleshoot:

**Check if the payee is 1099 eligible**:

1. Use the filters in the [1099 tab](https://dashboard.stripe.com/connect/taxes/forms) of the Tax Forms dashboard to locate the connected account’s 1099 tax form.
2. Review the Pre-filing confirmation status in the Tax Form details. If the status is **Not eligible** use the information in the tooltip to understand why.

**Check if the payee has the correct email address or is missing an email address**:

- Select the Edit option next to the email address field and add the correct email address. This updates the email address associated with the connected account itself, to avoid issues in future tax seasons.
- Learn more about other ways to [update emails for your accounts](https://docs.stripe.com/connect/express-dashboard-taxes.md).
![Account email address](https://b.stripecdn.com/docs-statics-srv/assets/tax-forms-account-email.d60fd2c08eb5fedad766f98b0e5b9502.png)
![Edit account email address modal](https://b.stripecdn.com/docs-statics-srv/assets/tax-forms-edit-account-email-modal.834f62cb61d6a4f2574e40b0e4146347.png)

### Send a pre-filing email invite

Go to the overflow menu (⋯) and select the option to **Request pre-filing confirmation** to send an invite email to the payee’s email address.
![Request pre-filing confirmation link](https://b.stripecdn.com/docs-statics-srv/assets/tax-forms-request-pre-filing-confirmation-link-2.26ced496f37559a3de51b65ae1913216.png)
![Request pre-filing confirmation modal](https://b.stripecdn.com/docs-statics-srv/assets/tax-forms-request-pre-filing-confirmation-modal.04e45b1768e12dbd2a3db1bdd09bc85c.png)

### Can’t access Stripe Express

If a connected account owner fails to verify their identity, we tell them to contact their platform.
![The page shown when a connected account fails to verify their identity](https://b.stripecdn.com/docs-statics-srv/assets/custom-hosted-form-failure.e25c0e547e804a1a3851be7b2155f5e1.png)

Identity verification failure

When a connected account reaches out to you for failed verification, confirm that the connected account owner is entering the information and that name, date of birth and ID number are all saved on the Stripe account. Then, reset the account claim attempts for the connected account.

To reset the account claim attempts for a connected account:

1. Head to the [1099 tab](https://dashboard.stripe.com/connect/taxes/forms) of the Tax Forms dashboard.
2. Locate the connect account’s **Account claim status**.
   - If the status is **Not claimed, no attempts left**, go to the overflow menu (⋯) and select the option to **Reset account claim attempts**.
   - If the status is **Not claimed** and the payee is still doesn’t have access, verify that you have the most up-to-date information on file for the account, and send a new pre-filing confirmation invite to the connected account.
![No account claims left tooltip](https://b.stripecdn.com/docs-statics-srv/assets/tax-forms-no-account-claims-left.528ff6502a4f88a849ecb4be24210d6b.png)
![No account claims left tooltip](https://b.stripecdn.com/docs-statics-srv/assets/tax-forms-reset-account-claim-attempts.8589aff6f49c89a30fa85545e89a31b1.png)

**Account claim status** has the following values:

- **Claimed**: the connected account has completed account claim and has access to the Stripe Express Dashboard.
- **Not claimed, no attempts left**: the connected account has exhausted their attempts to complete account claim and the platform must reset them.
- **Not claimed**: the connected account has either not attempted yet or still has account claim attempts remaining.

### Change business or personal tax details

The tax details that appear on the 1099 tax form are determined by a connected account’s [business type](https://docs.stripe.com/connect/required-verification-information-taxes.md#required-information). The IRS expects to see an SSN provided on 1099 forms for Single Person Entities (SPEs). To change the tax details that appear on the form, you can update the connected account’s business type by:

1. Collect the following details from the connected account:
   - Desired legal entity type
   - Desired legal entity name and TIN
2. Locate the connected account, go to **Business details**, and select **Edit**.
3. Select **Change business type** and choose the desired **Type of business** and **Business structure**.
4. Follow the prompts to enter the new legal entity details for the connected account’s business.
5. Return to the [1099 tab](https://dashboard.stripe.com/connect/taxes/forms) of the Tax Forms dashboard and verify that the name and TIN on the 1099 tax form match what was shared with you from the connected account.
6. If necessary, edit the 1099 tax form with the newly supplied information.

> Only certain user roles can update this information in the Dashboard, such as the Connect Onboarding Analyst or an Admin. Tax Analysts can’t edit connected account information. See the [Team roles](https://docs.stripe.com/get-started/account/teams.md) documentation for more information. You can also update this information using the Accounts API.

### Lost access to phone number

To help your connected account update their phone number:

1. Direct your connected account to the options at the bottom of the [Stripe Express login page](https://express.stripe.com/).
2. Ask the account holder to select [I no longer have access to this phone](https://support.stripe.com/express/questions/i-lost-my-phone-or-changed-my-number-how-do-i-login-to-my-account) on the Stripe Express login page and follow the prompts to update their phone number.

> The payee must have access to the email address that is listed for the connected account to complete the required verification steps.

### Request a mailed copy after agreeing to paperless delivery

After setting up their account during pre-filing confirmation, your connected account can change their delivery preferences in the Tax Forms page of Stripe Express. To request a mailed copy of their 1099, they can:

1. Navigate to the Tax Forms page of Stripe Express.
2. Select the overflow menu (⋯) next to their most recent 1099 tax form.
3. Select **Edit information**.
4. Switch the toggle for **Postal mail delivery** from **Off** to **On**.

> Connected accounts can request a postal copy only if you’ve opted in to **Optional Postal Delivery** in your [Delivery Settings](https://docs.stripe.com/connect/tax-form-settings.md#delivery-method-settings) before you file your 1099 tax forms. Selecting **Optional Postal Delivery** only allows connected accounts to change their delivery preferences. It doesn’t provide one-off postal mailings of 1099 tax forms.

### Export a transaction log

See [Export transaction logs](https://docs.stripe.com/connect/calculation-methods.md#export-transaction-logs) for instructions on exporting the logs for each 1099 form.

## Sample FAQs for your help center 

> #### Sample copy for platforms
> 
> Adapt these answers for your help center, and replace the bracketed placeholders with your own details. If you’re a connected account looking for help with your 1099, contact your platform.

We recommend creating public-facing support articles about the Stripe Express tax experience for your connected accounts. View a [great example from DoorDash](https://help.doordash.com/dashers/s/article/Common-Dasher-Tax-Questions?language=en_US).

### Basics and timing

#### What are 1099s?

1099 forms are federal income tax information forms used to report earnings and proceeds other than wages, salaries, and tips (which are reported on the federal W-2 form). The forms are filed with the US Internal Revenue Service (IRS) and, if required, state tax departments. Forms must be delivered to recipients by January 31 and can be postal mailed or sent through paperless delivery.

#### What’s Stripe Express, and how do I access it?

Stripe Express allows you to update your tax information, opt in to paperless delivery, manage tax forms, and track your earnings. If you’re working with [Platform_Name] and earned enough within the calendar year to need a US 1099 form, Stripe will send an email inviting you to create an account and log in to Stripe Express.

#### Will I receive a 1099 form?

If you’re below the federal threshold for your form type, you may not receive a 1099 form unless you meet a threshold in your state. For 1099-NEC and 1099-MISC forms, the federal threshold is $2,000 or more in earnings. For 1099-K forms, it’s more than $20,000 in sales and more than 200 transactions. If your state has a lower filing threshold, you might receive a 1099 form.

You can check your state’s requirements here: [View 1099 state requirements](https://docs.stripe.com/connect/tax-forms-state-requirements.md#check-1099-form-requirements-by-state).

#### When will I receive my 1099?

Your 1099 tax form will be sent to you by February 1, 2027 (note: paper forms delivered by postal delivery might take up to 10 additional business days).

- Starting November 3, 2026: Stripe will email you instructions on how to set up e-delivery and access a Stripe Express account. If you haven’t already, you’ll need to complete these steps to access your 1099 tax form electronically.
- Before mid January: Confirm your tax information (for example, name, address, and SSN or EIN) is correct  and opt in to paperless delivery through Stripe Express.
- By February 1, 2027:
  - Your 1099 tax form will be available to download through Stripe Express.
  - Your 1099 tax form will be mailed to you if you don’t receive an email from Stripe or don’t consent to e-delivery. Please allow up to 10 business days for postal delivery.
  - [Platform_Name] will file your 1099 tax form with the IRS and relevant state tax authorities.
- April 15, 2027: IRS deadline to file taxes. You’ll need your 1099 tax form to file your taxes.

In January, we suggest that you make sure all of your tax filing details and delivery preferences are up to date in Stripe Express. Your name, address, and Taxpayer Identification Number (Social Security Number /Employer Identification Number) are of primary importance.

#### How do I get in touch with Stripe for more help?

If you have a question that isn’t answered here, we recommend looking through the [1099 tax forms](https://support.stripe.com/express/topics/1099-tax-forms) or [Stripe Express](https://support.stripe.com/express) resource pages. If you still need help, please [contact Stripe support](https://support.stripe.com/express/contact/email).

### Emails and account access

#### How do I download the app?

If you’d like to download the Stripe Express app, you can do so here from:

- **iOS:** <https://apps.apple.com/us/app/stripe-express/id1560214813>
- **Android:** Not available

#### Do I have to download an app?

You don’t need to download an app. You can use either the web-based portal or the Stripe Express app to access your account and tax information.

#### Which email address does Stripe use to send Stripe Express invitations?

Stripe uses the email information associated with your [insert platform name] account to send you an invitation to sign up for Stripe Express.

If you’re unable to find that email, head to this [Support site page](https://support.stripe.com/express/how-do-i-get-a-new-invite-link) where you can request a new link to be sent to your email. If you still aren’t able to locate your invite email, please reach out to [Platform_Name] support for help updating your email address and getting a new invite email.

#### I no longer have access to my phone number and I’m locked out. How do I update it and log in?

If you’ve lost your phone or changed your number, you can update the number used for SMS authentication when you log in to Stripe Express.

- Go to [connect.stripe.com/express_login](https://connect.stripe.com/express_login) and enter the email address for your account
- On the next screen where a 6-digit verification code is requested, select the “[I no longer have access to this phone number](https://support.stripe.com/express/questions/i-lost-my-phone-or-changed-my-number-how-do-i-login-to-my-account)” option
- Follow the subsequent steps to authenticate your request and add a new phone number to the account.

#### I earned enough to need a 1099 form in 2026. Why haven’t I received an email from Stripe?

If you earned enough to need a 1099 form in 2026, you should have received an email from Stripe by mid-January 2027. Emails for pre-filing confirmation will be sent out starting November 3, 2026. This is separate from the email you’ll receive when your form is filed in January.

If you can’t find an email from Stripe, it’s possible that:

- The might be in your spam/junk mail folder. Please search your inbox for an email titled: “Get your [Platform_Name] 2026 tax forms faster by enabling e-delivery”.
- [Platform_Name] doesn’t have your most current email address on file. Please check any other email addresses you might have used to sign up for [Platform_Name], or reach out to [Platform_Name] to update your email and have an invite email sent to you.
- The email address associated with your [Platform_Name] account is incorrect, missing, or unable to receive mail.
- [Platform_Name] has chosen to postal deliver forms to you. If you haven’t received an email from Stripe or a 1099 in the mail, please reach out to [Platform_Name] to get a copy of your tax forms.

You may not have received an invitation for other reasons, such as:

- You earned less than the threshold for your form type.
- Your email address on file is incorrect, missing, or unable to receive email.
- Your specific account is unsupported on Stripe Express (in uncommon situations where multiple users are sharing the same account, or the same email address is being used on more than 20 accounts)

#### When answering the account claim security questions, it states that my answers are incorrect, what should I do?

Please reach out to [Platform_Name] support to confirm the information that they have on file against the information you’re providing.

#### How do I get into my account?

You can log in to your account by visiting [connect.stripe.com/express_login](https://connect.stripe.com/express_login), where you’ll be prompted for your email address and 6-digit verification code to log in. If you don’t remember the email address that you signed up with, check your inbox for past emails that we sent about confirming your tax information for paperless delivery. Otherwise, I’ll need to confirm the email address that is associated with your Stripe account. If you have historically accessed your Stripe Express account through your [insert platform portal name], you can continue to log in this way - however, you’ll now have to enter a 6-digit verification code that will be sent through SMS to the phone number associated with your account to log in. If you’ve lost or updated your phone number, you can select the “[I no longer have access to this phone number](https://support.stripe.com/express/questions/i-lost-my-phone-or-changed-my-number-how-do-i-login-to-my-account)” option to authenticate through email and change your phone number.

#### Can you resend the email?

You can use the tool on the [Stripe Express support page](https://support.stripe.com/express/how-do-i-get-a-new-invite-link) to request a new invite email. However, before doing so, it’s possible that:

- It might be in your spam or junk mail folder. Search your inbox for an email from Stripe.
- Your platform doesn’t have your most current email address on file. Please check any other email addresses you might have used with your platform, or reach out to your platform to update your email.
- The email address associated with your account is incorrect, missing, or unable to receive mail.

#### I have multiple accounts with different emails. Do I have to sign up multiple times?

If all your accounts pass the 1099 reporting thresholds and your platform is using Stripe Express for e-delivery you’ll be sent invite emails for each account and you’ll need to create an account for each one. Follow the steps in the invite emails.

### Tax information and corrections

#### How do I update my tax information?

Open the email from Stripe and click **Confirm information** to create or log in to your Stripe Express account. After you log in, you can review your tax information (for example, name, address, and SSN or EIN) and make any necessary changes through Stripe Express. Please update your information no later than mid-January 2027.

Please note: If you don’t agree to paperless delivery by mid January 2027, we’ll automatically mail your 1099 tax form to the address on file, so it’s critical that your information is current, correct, and complete.

You might find that your 1099 tax form reports your SSN and you want to use your EIN (or vice-versa). If that’s the case, you’ll want to reach out to your platform to update your legal entity information.

Please note: If you’re operating as an individual, Sole Proprietorship, or Single Member LLC, the IRS will expect to see the individual owner’s Name and  SSN (as opposed to Business Name and EIN) reported on your 1099 tax form.

#### Why is Stripe requesting personal information like my Social Security Number or EIN? Why do I need to provide it?

The IRS requires this information to be reported correctly on your 1099 tax form. The IRS requires your Taxpayer Identification Number (TIN) on your 1099 tax form. If you’re an individual, your Social Security Number (SSN) or Individual Taxpayer Identification Number (ITIN) is used as your TIN. If you’re a business, your Employer Identification Number (EIN) is used as your TIN. If you have earned enough to qualify for a 1099 tax form, the IRS requires your full details to be reported on your 1099 tax form filings. The tax authorities which receive copies of your 1099 tax form will expect to see the income on your individual or business tax return. The EIN/SSN/ITIN is crucial in connecting this information, which is why the IRS requires it.

#### Is my tax information secure?

Stripe’s security tools and best practices ensure that your sensitive information is safely stored and encrypted. [Learn more](https://stripe.com/legal/privacy-center) about the safeguards we’ve put in place to protect your information. Please make sure to keep your login credentials for Stripe Express secure.

#### My information has changed since I signed up for [Platform_Name]. How can I edit information?

Update your account information in the **Account** tab:

- Under **Stripe Express Account**, you can update the email address and phone number used to log in to Stripe Express. You can only update one contact method at a time.
- Under **Language preference**, you can choose your preferred language for Stripe Express.
- Under **Payout and Professional Details**, you can update personal and legal entity information and view your bank account or debit card information for payouts. To update your payout details, please reach out to your platform.

#### I have claimed my account and I think the information is wrong. How do I change it?

To update your personal information on your web browser, first head to the Accounts tab at the top of the page:

- Under Stripe Express Account, you can update the email address and phone number used to log in to Stripe Express. You can only update one contact method at a time.
- Under Language preference, you can choose your preferred language for the dashboard.
- Under Payout details, you’ll see the platforms tied to your account. After you select a platform, you can update your bank details associated with that platform. This is only available for some accounts using Stripe Express.
- Under Platform settings, you’ll see the platforms tied to your account. After you select a platform, you can update your Professional and Personal details associated with that platform. You can also invite people to your account and remove them. Check the [article linked here](https://support.stripe.com/express/questions/how-can-i-update-my-personal-information) to learn more.

#### How do I get a corrected 1099 tax form?

If you feel you need corrections made to a 1099 tax form that has already been ‘Filed’, use the edit option in the Tax Forms page of Stripe Express. Information you edit won’t appear in the 1099 tax form in the Stripe Express Dashboard but it’s shared with [Platform_Name]. You should reach out to [Platform_Name] after you’ve made the edits you want and they can assist you with a correction. After [Platform_Name] ‘files’ your correction, you’ll be notified through email and you’ll see a new 1099 tax form appear in the Stripe Express Dashboard.

It can take up to 72 hours after the platform files the correction for you to be notified.

### Downloads and past forms

#### How can I download my 1099 tax form?

If you create a Stripe Express account and agree to paperless delivery, Stripe will email you to let you know when your 1099 tax form is available for download through Stripe Express. If you don’t agree to paperless delivery, Stripe will mail you a paper copy of your 1099 tax form instead.

#### How do I access tax forms from previous years?

If you were eligible for a 1099 tax form in previous years and your platform used Stripe Express to deliver tax forms in those years, you can use the dropdown menu in Stripe Express to change the year and view prior years’ tax forms. If you don’t see the form there, please reach out to [Platform_Name] for assistance.

## Edge cases for pre-filing confirmation and e-delivery via Stripe Express

Connected accounts with the below setups might be blocked from pre-filing confirmation and e-delivery or might have trouble accessing their invite email:

- Standalone and Split forms: If a form has been split or is a standalone form (that is, not tied to the active user of a connected account), it’s not eligible for electronic delivery.
- Multiple accounts sharing the same email: When multiple accounts for the same platform have the same email, they receive one email per account for pre-filing confirmation, up to five emails. They receive one email per account for e-delivery.
- Rejected and deleted accounts: Accounts that you’ve rejected or deleted no longer have a Stripe relationship and are ineligible to login to Stripe Express.
- Disconnected accounts: Accounts where you have revoked access aren’t eligible for pre-filing confirmation or electronic delivery.
- Pre-filing confirmation outreach from Stripe: accounts that have missing email addresses or are below the filing threshold will be excluded from Stripe outreach.

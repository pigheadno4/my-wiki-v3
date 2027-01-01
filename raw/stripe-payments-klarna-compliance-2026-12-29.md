<!-- Source URL: https://docs.stripe.com/payments/klarna/compliance -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Comply with Klarna rules

Understand and comply with Klarna network requirements.

This guide describes the specific rules for complying with Klarna’s network requirements.

## Prohibited business categories 

In addition to the industry and business categories listed in [Prohibited and restricted business](https://stripe.com/restricted-businesses), you can’t use Klarna for the following categories:

- Charities
- Political organizations, parties, or initiatives
- Business-to-business (BTB)
- Money services: Binary options, cash disbursements, foreign currency, currency exchange, money transfer, digital and crypto currencies, crypto exchanges, tokens, and other crypto assets
- Stored value cards, vouchers and gift cards
- Bailiffs, bankruptcy and insolvency services, fines, claims management, and debt collection management agencies
- Court costs, bail and bond payments, and fines
- Gambling, betting, or lotteries (includes government-owned lotteries)
- Direct marketing (for example, inbound telemarketing)
- Fund-raising organizations (includes crowd funding platforms)

For more information about Klarna eligibility for your account, navigate to your [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods).

## Klarna branding

If you’re marketing Klarna on your website, such as promoting buy now, pay later offers, you must comply with Klarna’s [marketing compliance guides](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/global-marketing-assets/marketing-for-integrated-partners/). We recommend that you use the [Payment Method Messaging Element](https://docs.stripe.com/elements/payment-method-messaging.md) on your product and cart pages because it automatically handles Klarna brand compliance on your behalf.

If you’re in the UK, there are additional [FCA](https://www.fca.org.uk/) regulatory requirements in the UK regarding advertising Klarna’s BNPL payment methods. Failure to comply can result in criminal charges. Per these requirements, you must only advertise Klarna with messaging approved by Klarna. You can find Klarna approved messaging in Klarna’s [UK Financial Promotion Rules](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/united-kingdom/).

If you market Klarna credit products to consumers in the EU, additional disclosure requirements under the EU Consumer Credit Directive (CCD2) apply beginning November 20, 2026. You must use Klarna’s pre-approved copy and include all applicable disclosures. For approved messaging and country-specific requirements, see Klarna’s Partner Marketing Legal Guidelines for [Austria](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/austria/), [Belgium](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/belgium/), [Denmark](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/denmark/), [Finland](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/finland/), [France](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/france/), [Germany](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/germany/), [Greece](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/greece/), [Hungary](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/hungary/), [Italy](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/italy/), [Slovakia](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/slovakia/), [Sweden](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/sweden/).

## Termination rights

In addition to the termination and suspension rights included in the [Stripe Services Agreement](https://stripe.com/klarna/legal), Klarna has certain additional rights to suspend or terminate your use of Klarna, such as for breach of the prohibited business categories listed above or for high dispute rates that aren’t promptly remedied.

## Additional requirements

By accepting Klarna payments, you acknowledge that:

- Klarna decides if customers can use Klarna for purchases and has the sole right to receive payment from Klarna customers. Stripe acquires those purchases for you and settles the funds to you.
- You must provide customers with any required or requested payment instructions or documents (such as VAT). These documents must refer to Klarna as the payee and not contain any of your bank details.
- You can’t impose fees or higher prices for Klarna purchases or act unfairly towards Klarna.
- You must promptly follow Stripe’s instructions to stop an order process or shipping to help reduce the risk of fraudulent transactions.
- You can’t use any design that’s confusingly similar to Klarna’s trademarks (see [Klarna’s branding guidelines](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/global-marketing-assets/brand-guidelines/)).
- You must not permit use of Klarna for purchases by a person who might reasonably be considered to share a financial interest with you, including owners, directors, and employees of your business or any affiliated company.

## DDO requirements for Australian businesses

If you’re in Australia, Klarna provides guidance on how to comply with the [Design and Distribution Obligations (DDO)](https://docs.klarna.com/acquirer/klarna/resources/marketing-tools/partner-marketing-legal-guidelines/australia/bnpl-promotion-rules-101/) when accepting Klarna in Australia. Most Stripe users don’t need to do anything to comply. If you actively promote or recommend Klarna’s Pay in 4 product in Australia, you might be considered a “distributor” under the DDO and might have to:

- Work with Klarna as needed to comply with the DDO, including only promoting Pay in 4 consistent with Klarna’s [Target Market Determination (TMD)](https://www.klarna.com/au/legal/target-market-determinations/).
- Promptly advise Klarna of any “significant adverse dealing” such as:
  - A major complaint or large number of complaints that Pay in 4 causes a customer harm or
  - A customer under 18 makes a purchase using Pay in 4
- If requested, provide Klarna with reports about any Pay in 4 complaints you receive.
- If requested, provide Klarna with information related to any reported significant adverse dealings.

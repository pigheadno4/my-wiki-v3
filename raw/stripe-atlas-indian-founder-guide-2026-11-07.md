<!-- Source URL: https://docs.stripe.com/atlas/indian-founder-guide -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Incorporate a US company with Indian resident founders

Learn how to use Atlas to incorporate a US entity in compliance with India's ODI rules.

You can use Stripe Atlas to create a US company while complying with the Reserve Bank of India’s Overseas Direct Investment ([ODI](https://www.taxmann.com/post/blog/comprehensive-guide-to-overseas-direct-investment-odi)) regulations.

This guide only applies to:

1. **Residents of India for FEMA purposes**: [FEMA](https://www.icicibank.com/nri-banking/nriedge/nri-articles/who-qualifies-to-be-an-nri-pio-or-oci) defines a resident as someone who has lived in India for more than 182 days in the previous Indian financial year and hasn’t permanently relocated out of India in the current financial year indefinitely. If you aren’t a resident under FEMA, you don’t need to complete any additional steps to use Atlas.
2. **Indian founders seeking to raise venture capital with a US C corp**: Small business owners who don’t want to raise outside capital can incorporate a US LLC using Atlas without extra steps, provided they transfer less than 250K USD of their personal funds into it each year.

## Key takeaways for Indian founders

1. **Incorporate an Indian Limited Liability Partnership (LLP) before using Atlas**: Indian founders typically establish an Indian LLP before incorporating a US business because they’re prohibited from personally controlling a foreign entity that owns an Indian entity. You can form an Indian Private Limited Company (Pvt Ltd) for local operations in India at a later date.

2. **Use Atlas to incorporate a US C corp**: Indian founders can use Atlas to form a US C corp owned by one or more Indian LLPs. This structure is called a subsidiary C corp. Atlas doesn’t automatically execute founder stock purchases in subsidiaries, so you can comply with ODI rules by reporting your LLP’s purchase of your US C corp’s stock in advance. You don’t need advance permission to pay the Atlas service fee using a debit or credit card.

3. **Report US C corp stock purchase to an Authorized Dealer Bank**: After incorporating a US C corp with Atlas, you must obtain a unique identification number (UIN) for the US C corp and purchase stock in it using your LLP’s Authorized Dealer Bank ([AD bank](https://www.salt.pe/blog/ad-category-1-banks#what-is-an-ad-category-1-bank)). After you complete this process, you can form an Indian Pvt Ltd under the US C corp for local operations outside of Atlas.

## Incorporate a US C corp

To incorporate a US C corp for one or more Indian LLPs:

1. **Form an Indian LLP for each Indian resident founder**: LLP formation in India typically takes 2 weeks. Each LLP requires at least two partners, usually including the founder and a family member who owns a small percentage (for example, 0.1%). Indian compliance advisor [Inkle](https://www.inkle.ai/) has provided an [overview of the LLP formation process](https://cdn.prod.website-files.com/66a7642b33d7a77ffea22b67/689235cfddac0da045c9319c_Inkle%20Incorporate%20-%20Indian%20entities.pdf). You can contact Inkle ([incorporate@inkle.ai](mailto:incorporate@inkle.ai)) if you need support in forming an LLP. If you already have an LLP, you don’t need to create another one.
2. **Open a bank account for each LLP with the same AD bank**: Each LLP needs to open a bank account at the same Authorized Dealer Bank ([AD bank](https://www.salt.pe/blog/ad-category-1-banks#what-is-an-ad-category-1-bank)) to avoid delays later in the process. Let the bank know you’re interested in ODI services for a US C corp so it connects you with the right account manager.
3. **Incorporate a US C corp using Atlas**: You or one of your co-founders need to follow the steps below to complete [an Atlas application](https://dashboard.stripe.com/register/atlas). If you have co-founders, they’ll receive emails inviting them to sign your application after you submit it.
   1. On the Welcome page, click **Let’s go!**.
   2. In the **Structure** section, choose **Subsidiary**. A subsidiary formed through Atlas is still a US C corp, but allows your Indian LLP to own its shares instead of you personally.
   3. In the **Subsidiary** section, enter the name of your US C corp and the name of the Indian LLP owned by the founder filling out the Atlas application. If you have co-founders, you don’t need to enter their LLP information.
   4. In the **Description** section, briefly explain the purpose and activities of your US C corp, and share a website or social media profile associated with your startup.
   5. In the **Founders** section, enter the personal details of the team member filling out the application, and the names and email addresses of your co-founders, if applicable.
   6. In the **Ownership** section, review the instructions carefully.
   7. In the **Roles** section, assign founding team members to the board, and President and CEO roles.
   8. In the **Tax ID** section, choose the US C corp’s address and contact number, and share the US social security number (SSN) of the team member filling out the application, if they have one.
   9. In the **Summary** section, review your entries before signing the application.
   10. In the **Sign** section, click **Download documents for review** to download your draft incorporation documents. Share the documents with your AD bank account manager so they can begin the process of applying for your US C corp’s unique identification number (UIN).
   11. In the **Pay** section, pay using a personal debit or credit card.
4. **Authorize each LLP to purchase stock in the US C corp**: Fill out and sign Atlas’ [template LLP stock purchase resolution](https://qa-b.stripecdn.com/atlas/assets/Indian_Resident_Founder_Limited_Liability_Partnership_Stock_Purchase_Agreement.docx). Each LLP must purchase a quantity of stock based on their ownership percentage of the US C corp, assigned to them in the Atlas application. For example, if one of your co-founders was allocated 50% of the US C corp’s stock in your Atlas application, their LLP must purchase 5 million of the company’s 10 million shares. Each share is initially valued at 0.00001 USD, so total ownership is worth 50 USD.
5. **Sign vesting agreements with your US C corp**: Fill out and sign the [common stock purchase agreement](https://qa-b.stripecdn.com/atlas/assets/Indian_Resident_Founder_Stock_Purchase_Agreement.docx) and [board consent](https://qa-b.stripecdn.com/atlas/assets/Indian_Resident_Founder_Form_Board_Consent.docx) templates for Indian founders. You don’t need a lawyer to do so. However, we encourage you to contact a startup lawyer in India if you have any questions about the documents or if you need assistance in drafting your own common stock purchase agreement and board consent.
6. **Invoice each LLP for the value of its US C corp stock**:
   1. Set up a bank account for your US C corp. You can open an account with any bank. However, we recommend using one of our partners, Brex or Mercury, because they allow Atlas companies to bank before their EIN arrives.
   2. Send an invoice from your US C corp to each LLP for the value of each LLP’s stock as listed in its LLP stock purchase resolution from step 4. List the line item on the invoice as *Initial US C corp capitalization*. You can use [Stripe Invoicing](https://stripe.com/invoicing) before your US C corp’s EIN arrives or another invoicing tool after your EIN arrives. To apply for Stripe payments after your US C corp is incorporated, go to the **Charge your first customers** section in the Overview tab of the Atlas Dashboard, then click **Activate**.
7. **Purchase equity in your US C corp:**
   1. Contact your AD bank account manager to complete the UIN application process and initiate the purchase of stock in your US C corp. This requires submitting [Form FC](https://www.rbi.org.in/hindi1/Upload/Returns/PDFs/FORM%20FC7DF68A285653466B9DA18CEBEDCA3263.PDF) along with your bank’s version of Form A2. After the bank processes the forms, it transfers the payment for each LLP’s equity to the US C corp from the respective LLP’s account. If any of your co-founders aren’t Indian, [learn about how they can purchase equity in the US C corp](https://support.stripe.com/questions/faq-for-indian-founders-using-stripe-atlas).
   2. Consider filing a Section 83(b) election with the US IRS using [our template](https://qa-b.stripecdn.com/atlas/assets/Indian_Resident_Founder_How_to_File_83b_Election.docx). [Read our FAQ](https://support.stripe.com/questions/faq-for-indian-founders-using-stripe-atlas) to understand whether you should file an 83(b) election.
8. **Provide a share certificate to your AD bank:** Within 6 months from the date your payment was sent, each LLP must provide a share certificate from the US C Corp to its AD bank. We recommend creating share certificates using a cap table provider, such as [Carta](https://support.carta.com/kb/guide/en/how-to-draft-and-issue-share-certificates-6YAWth9hof/Steps/3759519?utm_source=chatgpt.com) or [Pulley](https://help.pulley.com/en/articles/6086077-how-do-i-issue-share-certificates?utm_source=chatgpt.com). (Atlas founders receive [20% off their first year](https://support.stripe.com/questions/stripe-atlas-perks-partners) with both platforms, and can create share certificates free using [Carta Launch](https://carta.com/equity-management/launch/) if they’ve raised under 1 million USD)

Don’t consider this guide as legal or professional advice. We recommend seeking independent legal advice and engaging with your AD Bank to understand all obligations stemming from overseas direct investment.

## Popular services for Indian founders

Atlas developed this guide in consultation with law firms, banks, and cross-border compliance advisors with expertise in ODI compliance for Indian startups.

Contact these experts if you have questions related to each company’s field of expertise. Stripe isn’t compensated by any of these companies.

- [Inkle](https://www.inkle.ai/), an Indian startup compliance advisor, shared information about corporate structuring and ODI best practices for startups. Atlas founders can contact them at [incorporate@inkle.ai](mailto:incorporate@inkle.ai) for Indian entity formation, and tax and accounting advice.
- [JSA](https://www.jsalaw.com/), a major Indian law firm with a dedicated startup practice, advised us on Indian legal matters. Contact them at [pro-team@jsalaw.com](mailto:pro-team@jsalaw.com) for Indian legal support.
- [Cooley](https://www.cooley.com/), a leading US law firm for startups, advised us on offering legal templates for Indian founders. After you incorporate your entity with Atlas, email [atlas-cooley@stripe.com](mailto:atlas-cooley@stripe.com) for an introduction to their VC practice.

## See also

[Stripe Atlas for Indian Founders FAQs](https://support.stripe.com/questions/faq-for-indian-founders-using-stripe-atlas)

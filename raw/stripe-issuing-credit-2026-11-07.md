<!-- Source URL: https://docs.stripe.com/issuing/credit -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Issuing Credit

Apply your platform Issuing account balance or platform exposure limit to cards issued to your connected accounts.

> This API is in private preview. To get access, include `Stripe-Version: <your stripe version>;issuing_credit_beta=v1;` in all API requests.

You can apply your platform’s Issuing funds towards authorizing and funding the transactions on your connected accounts if the connected account’s balance doesn’t hold sufficient funds.

This enables funding your connected accounts when needed for spend instead of requiring them to maintain their own issuing balance based on anticipated cardholder spend.

With our Credit APIs ([CreditPolicy API](https://docs.stripe.com/api/issuing/credit_policy.md) and [FundingObligation API](https://docs.stripe.com/api/issuing/funding_obligations.md)), you can allow your connected accounts to access a line of credit. Use the Credit APIs to implement the following use cases:

- Set credit limits for each connected account through a `CreditPolicy`.
- Set repayment terms for each connected account through a `CreditPolicy`.
- Track and manage each account’s credit usage through a `FundingObligation`.

Stripe isn’t offering the credit in this structure. Instead, you provide a charge card-like integration to your connected accounts by extending credit to them through your platform Issuing account balance.

## Get access to the Issuing Credit private preview 

Contact your Stripe account representative or sales to access the Credit APIs.

Use the Credit APIs to build a capital-efficient *charge card* (A type of credit card that requires payment in full at the end of every credit period rather than allowing a minimum payment with a balance carryover) integration. The following concepts and examples use Gymbox, a fictitious wellness platform that offers credit and Stripe issued cards to gyms. Learn how to:

- [Set the credit limit and funding terms for each connected account](https://docs.stripe.com/issuing/credit/connect-credit-setup.md).
- [Manage credit terms](https://docs.stripe.com/issuing/credit/manage-credit-terms.md).
- [Manage FundingObligations for each connected account](https://docs.stripe.com/issuing/credit/manage-account-obligations.md).
- [Validate the integration in sandboxes](https://docs.stripe.com/issuing/credit/test-credit.md).

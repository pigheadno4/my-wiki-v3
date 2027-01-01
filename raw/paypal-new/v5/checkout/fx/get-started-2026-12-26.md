<!-- Source URL: https://developer.paypal.com/v5/checkout/fx/get-started.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Get started with FXaaS
description: Learn key currency terms and set up your production business account for FXaaS.
---

# Get started with FXaaS (/v5/checkout/fx/get-started)



Confirm that you completed the following steps during your payment method integration. If you didn't, see [Set up your development environment](/checkout/integrate) to complete them:

1. Sign up for a developer account.

2. Create sandbox accounts.

3. Set up the sandbox environment.

4. Retrieve sandbox app credentials: To implement and test the flows in this integration section, you need the following sandbox credentials for your app:
   * **Client ID**: App identifier that helps with account authentication.
   * **Client secret**: App credential that helps with app authorization.

5. Test the flows in the sandbox: To test the flows in this integration guide, complete the following steps:

   * Run the app in your local environment and initiate payment processing acting as a buyer.
   * **For PayPal wallet:** Log into your sandbox personal account and sandbox business account (test site) and verify that the funds moved from the personal account to the business account.
   * **For other payments:** Log into your sandbox business account (test site) and verify that the funds moved to the business account in the appropriate currency.

   You need the sandbox personal and business account login credentials. To retrieve the login credentials from your developer account, see [Get sandbox account credentials](/api/rest/#link-getsandboxaccountcredentials).

6. Set up the development environment.

## Key terms [#key-terms]

As part of your business account configuration, PayPal sets default values for the following entities.

1. **Primary currency:** The key currency in which you prefer to hold the balance in your PayPal Business account. During payment processing, PayPal converts the buyer's payments into your account's primary currency and settles the money. To find and change your primary currency, see [View and modify primary currency](/v5/checkout/fx/get-started#view-and-modify-primary-currency).
2. **Holding currencies:** The currencies in which you can hold the balance in your PayPal Business account and present prices to your buyers. PayPal sets the default holding currencies based on your account's country eligibility. You can change the set of holding currencies. For more information, see [Manage holding currencies](/v5/checkout/fx/get-started#manage-holding-currencies).
3. **Presentment currencies:** The currencies in which you can present prices to your buyers but can't hold balances. PayPal sets your account's presentment currencies based on your account's currency eligibility.

### Other useful terms [#other-useful-terms]

**Quote currency | Buyer currency | Payment currency | Transaction currency:** The buyer’s local currency in which you can display a product’s price and accept payments. When requesting an exchange rate, the quote currency is the currency into which your base currency is converted. Your app can use your business account’s holding and presentment currencies as quote currency. For the possible quote currency values, see [Quote (presentment) currency codes](/v5/checkout/fx/currency-codes#quote-presentment-currency-codes).

**Base currency | Settlement currency:** The currency in which PayPal transfers and settles money into your business account. When requesting an exchange rate, the base currency is the currency that is converted into the buyer’s currency. Your app can use your business account’s holding currencies as base currency. For the possible base currency values, see [Settlement currency codes](/v5/checkout/fx/currency-codes#settlement-currency-codes).

## Set up production business account [#set-up-production-business-account]

### View and modify primary currency [#view-and-modify-primary-currency]

1. Log into your [PayPal Business account](https://www.paypal.com/business).
2. Hover over your name and select **Account Settings** from the dropdown menu.
3. Navigate to **Money, Banks, and Card**.
4. Under **Currency Management**, the currency marked as **Primary** is your primary currency. To modify your primary currency, select another currency.

### Manage holding currencies [#manage-holding-currencies]

1. Log into your [PayPal Business account](https://www.paypal.com/home).
2. Hover over your name and select **Account Settings** from the dropdown menu.
3. Navigate to **Money, Banks, and Card**.
4. Under **Currency Management**, you can add or remove the currencies in which you can hold balances in your account.

### Set payment receiving preferences [#set-payment-receiving-preferences]

For PayPal to settle payments in a currency that isn't your account's holding currency, set your payment receiving preferences. You can opt to convert any payment into your primary currency, for automatic settlement. Otherwise, the payment status remains pending until you manually approve the payment in your PayPal account.

To do this:

1. Log into your [PayPal Business account](https://www.paypal.com/home).
2. Hover over your name and from the dropdown menu, select **Account Settings** > **Payment Preferences** > **Block Payments** and unblock payments sent to you in a currency that isn't your holding currency.
3. Optionally, block or unblock the following:
   * Payments from US buyers who don't have a confirmed address.
   * Payments for duplicate invoice IDs.
   * Payments from buyers who have PayPal accounts outside the US.
4. Select **Update** to update your settings.

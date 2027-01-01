<!-- Source URL: https://docs.stripe.com/treasury/cards -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create and manage cards

Create virtual and physical cards to manage expenses and pay bills.

With Stripe Treasury, you can create prepaid debit cards in the Stripe Dashboard.

## Create a card 

You can create physical and virtual cards that draw from your *financial account* (You can use a financial account to store, transfer, convert, or spend funds) balance.

> You’re limited to 6 physical cards and 20 virtual cards per cardholder. You’re limited to 100 total cards per account. If you need more cards, contact [support](https://support.stripe.com/).

In some cases, you can earn cashback on eligible card transactions. See [Cashback on card spend](https://docs.stripe.com/treasury/cashback.md) for eligibility details and a full list of ineligible transaction categories.

1. On the [Treasury](https://dashboard.stripe.com/treasury) page or the [Cards](https://dashboard.stripe.com/cards) page, click **Create card**.
2. Select an existing cardholder or create a new cardholder.
3. Select **Virtual** or **Physical**.
   - To create a virtual card, click **Activate card** to activate the card immediately.
   - To create a physical card, enter the cardholder’s information and shipping address. See [Physical card delivery estimates](https://docs.stripe.com/treasury/cards.md#physical-card-delivery-estimates) for the applicable range. You can track progress by selecting the relevant card on the [Cards](https://dashboard.stripe.com/cards) page.
4. Confirm that the cardholder has agreed to the Terms of Service, and click **Create**.
5. Click **View card** to view your card details or add your card to a digital wallet.

### Physical card delivery estimates 

The following estimates refer to card creation through delivery and aren’t guaranteed. For [cards replaced on your behalf](https://docs.stripe.com/treasury/cards.md#ship-a-card-replaced-on-your-behalf), estimates start when you confirm your shipping address.

| Card funding type | Shipping destination | Initial delivery estimate |
| --- | --- | --- |
| Fiat balance | United States | 4–5 business days |
| Fiat balance | United Kingdom | 3–4 business days |
| Stablecoin balance | United States | 4–5 business days |
| Stablecoin balance | International | 9–10 business days |

Business-day estimates exclude weekends and applicable holidays. Additional review or fulfillment holds, customs processing, printer incidents, and carrier delays can extend delivery. After shipment, refer to the estimated arrival time from the carrier and tracking information on the card details page.

## Activate a card 

Before you can use the card you created, you must activate it.

1. On the [Cards](https://dashboard.stripe.com/cards) page, select the card you want to activate.
2. Click **Activate**.
3. Enter information about your business, and click **Continue**.

After you activate your card, it appears with an `Active` badge on the Cards page.

> For UK cardholders, tap to pay contactless transactions aren’t enabled until you’ve had a successful chip and PIN transaction.

## Freeze a card 

You can freeze your card at any time to block all authorizations.

1. On the [Cards](https://dashboard.stripe.com/cards) page, select the card you want to freeze.
2. Click **Freeze**. You’ll see a pop-up asking you to confirm.

After you freeze your card, it has a `Frozen` badge on the Cards page.

## Replace or cancel a card

If your card is lost or stolen, you can replace or cancel your card at any time. Stripe cancels all authorizations on canceled cards.

### Replace a card

1. On the [Cards](https://dashboard.stripe.com/cards) page, select the card you want to replace.
2. Click the overflow menu (⋯), and click **Replace card**.
3. Select the reason why you’re replacing the card. You can activate the card immediately for use online or in digital wallets. You can also wait to activate it until you receive the physical card.
4. If this is a physical card, enter the cardholder’s current shipping address. See [Physical card delivery estimates](https://docs.stripe.com/treasury/cards.md#physical-card-delivery-estimates) for the applicable range. You can track progress by selecting the card on the [Cards](https://dashboard.stripe.com/cards) page.

### Cancel a card

1. On the [Cards](https://dashboard.stripe.com/cards) page, select the card you want to cancel.
2. Click the overflow menu (⋯), and click **Cancel card**.
3. Select the reason why you’re canceling the card and click **Cancel card**.

After you cancel your card, it has a `Canceled` badge on the Cards page.

### Ship a card replaced on your behalf 

If you indicate with SMS that you didn’t initiate a transaction, Stripe deactivates your compromised card and cancels it after 14 days to protect your account. If the compromised card is a physical card, Stripe automatically creates a new physical card, but you must confirm your shipping address before we send it:

1. On the [Cards](https://dashboard.stripe.com/cards) page, select the replacement card Stripe automatically creates for you. If you’re unsure which card this is, reference the timeline after selecting your previous card from the Cards page.
2. Click the overflow menu (⋯), and click **Ship card**.
3. Confirm your current shipping address. See [Physical card delivery estimates](https://docs.stripe.com/treasury/cards.md#physical-card-delivery-estimates) for the applicable range. Track its progress by selecting the card on the [Cards](https://dashboard.stripe.com/cards) page.

## Add a card to your wallet 

You can add the virtual cards you create to your Apple, Google, or Samsung wallet.

1. On the [Cards](https://dashboard.stripe.com/cards) page, select the card you want to add.
2. Click the overflow menu (⋯), and click **Add to wallet**.
3. In your wallet app, click **Add payment method**.
4. Use your phone’s camera to scan your card details, or enter them manually.
5. Click **Done**.

## Manage cards 

After you activate your card, you can manage your card from the [Cards](https://dashboard.stripe.com/cards) page.

### View the PIN 

The current PIN of the card was either set by Stripe during card creation or updated by the cardholder after card activation.

1. On the [Cards](https://dashboard.stripe.com/cards) page, in the **Cards** field, select the card you want to view.
2. Click the overflow menu (⋯), and then click **View PIN**.
3. If Stripe asks you to reauthenticate, enter the verification code sent to your phone.
4. The PIN displays for 5 seconds.

### Change the PIN 

Stripe automatically sets a randomized PIN for you during card creation. You can update it at any time. Before changing your PIN, write down your current PIN. You might need it to complete the PIN update process.

To change your PIN:

1. On the [Cards](https://dashboard.stripe.com/cards) page, in the **Cards** field, select the card you want to update.
2. Click the overflow menu (⋯), and select **Set a new PIN**.
3. Enter a new 4 digit PIN, and then click **Confirm**.

Your new PIN takes effect as follows:

- For US cardholders, the PIN takes effect within 1 hour of submission.

- For UK cardholders, the PIN updates only after you use the previous PIN successfully, or you have three declined PIN attempts at the same terminal.

  You can also update your PIN by visiting an ATM. If you haven’t used contactless payments on your card, you must make a chip and PIN transaction at a terminal or ATM to activate it.

## Dispute a fraudulent or unauthorized card transaction

You can submit a dispute to Stripe for unauthorized card transactions.

1. On the [Transactions](https://dashboard.stripe.com/payments) page, select the unauthorized transaction.
2. Click **Dispute**.
3. On the dispute form, provide the required information explaining why you’re disputing the transaction and any supporting evidence.

You can check the status of your dispute in the Disputes fields on the Cards page.

The dispute process typically takes between 30 to 90 days. Stripe support might contact you if we require you to submit additional information to make a dispute. Stripe might provide you a credit before the resolution process completes in some situations.

### Investigate declined transactions

If you encounter an unexpected decline, check your card settings for the following common causes:

- **Authorization limits**: Make sure the transaction doesn’t exceed the card’s per-authorization limit (30,000 USD or 5,000 GBP) or daily limit (30,000 USD or 5,000 GBP). [Contact support](https://support.stripe.com/contact) to request adjustments to these limits.
- **Spend controls**: Check any spending limits and blocked category settings for the card.
- **Suspected fraud**: Stripe automatically declines transactions that we suspect are fraudulent. Check for an SMS message and email when the decline occurs, and respond to indicate whether the transaction is legitimate. We record the first response. If the transaction wasn’t initiated by you, Stripe deactivates the card and cancels it after 14 days to protect your account. Virtual cards are automatically replaced on your behalf. Physical cards are also automatically replaced, but you must [confirm your shipping details](https://docs.stripe.com/treasury/cards.md#ship-a-card-replaced-on-your-behalf) before Stripe sends the replacement.
- **Inactive or canceled cards**: When a cardholder deactivates or cancels a card, all subsequent purchase authorizations on the card are automatically declined.

## Limitations and fees 

### Limitations 

- **Authorization limits**: There’s a per-authorization limit of 30,000 USD or 5,000 GBP.
- **Daily spend limits**: There’s a daily spend limit of 30,000 USD or 5,000 GBP. [Contact support](https://support.stripe.com/contact) to request an increase to your per-authorization or daily spend limit.
- **ATM limits**: You can withdraw up to 1,000 USD a day from ATMs. [Contact support](https://support.stripe.com/contact) to request an increase to your ATM withdrawal limit.
- **Cash deposits**: Stripe-issued cards aren’t enrolled in any ATM cash deposit programs and can’t accept cash deposits. Cash deposit-enabled ATMs don’t trigger prompts for deposits when a Stripe-issued card is used.
- **Region availability**: ATM withdrawals aren’t supported for cards issued in the UK.

### Fees

ATM operators often assess fees for ATM withdrawals. These fees are generally:

- **ATM use surcharge**: Added to the total transaction amount.
- **Dynamic Currency Conversion (DCC)**: When the cardholder has the option between a local currency and the card’s default currency (for example, using a US issued card in the EU), ATMs generally apply a markup on conversion rates when a cardholder picks the card’s default currency. Although this isn’t an explicit fee, the conversion rates functionally behave as a tax on ATM transactions.

Neither the ATM provider nor Stripe apply any cash advance fees or annual percentage rate (APR) to an ATM withdrawal.

## Stablecoin-backed cards 

You can issue cards that draw from your [stablecoin balance](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances). Stablecoin-backed cards are in [public preview](https://docs.stripe.com/release-phases.md) in the United States. Outside the United States, availability is country-specific. Stablecoin-backed cards are in [private preview](https://docs.stripe.com/release-phases.md), and Stripe grants access by invitation.

See [Physical card delivery estimates](https://docs.stripe.com/treasury/cards.md#physical-card-delivery-estimates) for stablecoin-backed card shipping information.

Eligible stablecoin-backed cards can [earn cashback](https://docs.stripe.com/treasury/cashback.md#stablecoin-cashback).

Stablecoin-backed cards have different limits:

- **Authorization Limits**: There is a pre-authorization limit of 30,000 USD per transaction.
- **Daily Spend Limits**: There is a daily spend limit of 30,000 USD.
- **ATM Limits**: ATM withdrawals limited to 1,000 USD a day.

[Contact support](https://support.stripe.com/contact) to request an increase for these limits.

## Advanced card issuing 

If you have more complex needs for creating and managing cards through the Stripe API, consider [Issuing for your business](https://docs.stripe.com/issuing/for-your-business.md), which supports advanced uses cases such as:

- Programmatically issuing cards for employees, contractors, or AI agents
- Building authorization decisions into your application
- Automating employee or contractor purchases with card-level spending rules.
- Purchasing inventory or goods from suppliers to resell to your customers.
- Purchasing goods or services to fulfill a service for your customers.

**Features**

* [Added] Connect: Added the `ConnectNotificationBanner` embedded component, which shows the connected account's open tasks, like onboarding requirements and risk interventions, inline in your own screen.

**Fixes**

* [Fixed] Android: Connect account onboarding now lists the bank accounts linked through Financial Connections. Previously the payout step reset with "We encountered an error while loading data." after the customer linked their accounts.
* [Fixed] Android: Connect's deep-link handler now only handles `stripe-connect://` links addressed to your app's application ID, so it no longer appears in the "Open with" chooser for other apps' links. If your app registers the `stripe-connect` URL scheme itself, remove it.
<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/set-up-partner-account.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Set up a partner account for embedded integration
description: Onboard your platform, configure sandbox and live accounts, and
  provide logo assets.
---

# Set up a partner account for embedded integration (/platforms/embedded-integration/set-up-partner-account)



Configure your partner account to deliver embedded merchant onboarding experiences within your platform.

## Account types [#account-types]

Embedded integration uses accounts on the partner and the merchant side to manage merchant payment processing.

### Partner accounts [#partner-accounts]

As a partner, you create and manage the following accounts to deliver the embedded integration:

| Account                        | Purpose                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Partner API caller account     | Your main account for all API calls.                                                                                                                                                                                                                                                                                                                                                            |
| Partner org account            | The parent account for all Partner Delegated Merchant Accounts (PDMAs) you create. <br /><br /> Every PDMA created under an org account inherits that account's properties, such as billing details, fee structure, settlement type, and pricing. <br /><br /> You can create multiple org accounts to fit your partner needs, for example, to separate accounts by geography or business line. |
| Partner fee account (optional) | Used to collect platform fees. Requires a confirmed bank account.                                                                                                                                                                                                                                                                                                                               |

### Merchant accounts [#merchant-accounts]

Each merchant you onboard has the following accounts:

| Account                                   | Purpose                                                                                                                                                          |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Partner Delegated Merchant Account (PDMA) | A partner-specific PayPal business account created under an org account and managed by the partner on behalf of the merchant. Requires a confirmed bank account. |
| Merchant primary business account         | The merchant's main PayPal business account, outside of your partner ecosystem. Requires a confirmed bank account.                                               |

### Account relationships [#account-relationships]

The partner API caller account is the main account for all API calls. The following diagram shows how these accounts relate to each other:

```mermaid
flowchart TB
    subgraph EPA["Partner accounts"]
        direction TB
        APICaller["Partner API caller account"]
        OrgAccount["Partner org account"]
        FeeAccount["Partner fee account (optional)"]
        APICaller -.-> FeeAccount
        APICaller --> OrgAccount
        FeeAccount -.-> OrgAccount
        OrgAccount --> PDMA1["Merchant 1 PDMA"]
        OrgAccount --> PDMAn["Merchant N PDMA"]
    end
    Merchant1["Merchant 1<br/>primary business account"] --- PDMA1
    PDMAn --- Merchantn["Merchant N<br/>primary business account"]
```

## Set up your accounts and environment [#set-up-your-accounts-and-environment]

Follow these steps to configure your partner account for embedded merchant onboarding:

### 1. Onboard your platform [#1-onboard-your-platform]

Complete the [platform information form](/platforms/overview#tell-us-about-your-platform) to tell PayPal about your platform and business, including the services and products your platform provides. PayPal uses this information to determine the most suitable integration for you. A PayPal representative evaluates your business needs and contacts you about your approval.

> **Info:** **Note:** The PayPal Complete Payments platform is available only to approved partners. Calls to the PayPal Complete Payments platform APIs without approval return a `401 Unauthorized` HTTP status code. You can call and test the PayPal Complete Payments platform APIs with your sandbox credentials before you are approved.

### 2. Configure your sandbox and live accounts [#2-configure-your-sandbox-and-live-accounts]

Log into your sandbox API caller account to create a Platform REST app and get your API credentials. Then, set up your live account. For instructions, see [Configure your sandbox account, live account, and API credentials](/platforms/create-account/).

### 3. Provide logo assets [#3-provide-logo-assets]

Prepare your logo assets and share the logo URLs with your PayPal account manager for the embedded partner experience. When preparing your logo assets, review the following specifications:

#### Logo placement [#logo-placement]

Make sure your logo lockup works on both desktop and mobile web. The navigation drawer shows the full horizontal version, and the account switcher sheet shows the monogram version. The iconographic drawer strip shows the monogram when the navigation drawer collapses.

**Logo types**

* Horizontal logo (fits within an 800 x 160 px container)
* Square monogram (240 x 240 px)

**File format**

* Preferred: .svg format for scalability
* Alternative: Transparent .png fitting within an 800 x 160 px container

**Display specifications**

Partner logos render inside a 200 x 40 px container and scale to a maximum width of 200 px or a maximum height of 40 px. Do not stretch or distort the logo to fit the container.

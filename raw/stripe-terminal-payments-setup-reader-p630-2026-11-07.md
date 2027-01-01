<!-- Source URL: https://docs.stripe.com/terminal/payments/setup-reader/p630 -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Verifone P630 reader

Learn how to set up the Verifone P630 reader.

> #### Verifone P630 availability
> 
> Verifone P630 reader support is generally available in the US and in public preview for Austria, Belgium, Canada, Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden, and Switzerland and private preview for France, Ireland, the United Kingdom, Singapore, and Australia.
> 
> To order a Verifone P630 or join a preview, you must [contact the Sales team](https://stripe.com/contact/sales).

The P630 is an Android-based smart reader for countertop use. The Stripe Terminal SDK connects to this reader over the internet or LAN. This reader is compatible with the following integrations:

- JavaScript SDK
- iOS SDK
- Android SDK
- React Native SDK
- Server-driven

For the P630, we recommend the [server-driven integration](https://docs.stripe.com/terminal/payments/setup-integration.md?terminal-sdk-platform=server-driven), which uses the Stripe API instead of the Terminal SDK. To view the reader’s parts and features, see the [P630 product sheet](https://docs.stripe.com/terminal/readers/product-sheets.md).

## Turn the reader on and off

Connect the reader to power by connecting the provided power cable onto the back of your P630 reader. Remove the back cover to access the connection point. Connect the opposite end of the cable to the provided dongle and power adapter, and plug the power adaptor into a power outlet. The P630 requires 110-240W of power to operate properly. We recommend you use Verifone power adapters and cables for the charging and operation of the P630 and its accessories. Using alternative power adapters or cables might result in failure modes, including inadequate P630 charging, and can invalidate your product warranty.
![Verifone P630](https://b.stripecdn.com/docs-statics-srv/assets/p630-power.093f38da5fecc5c86db642b879a6c8f5.png)

Power button

## Access settings

To open the settings menu, swipe right from the left edge of the reader screen to reveal a **Settings** button. Tap the **Settings** button and enter the admin pin `07139`. From here, you can update your WiFi settings or generate a pairing code for device registration. Battery status appears at the top right of this screen. To close the settings menu, touch the back arrow in the top left corner.
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-button.6f47bb2572f4ac12b13286dde247ad88.png)

Settings button
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-admin-pin-screen.37e0ae6a621abb2c506db9ae762c8e91.png)

Admin PIN screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-menu.e03e2092089fa18470a353da3fdad707.png)

Settings menu

## Connect the reader to the internet

Because the P630 is a smart reader, its reader software communicates directly with Stripe. The P630 can connect to the internet using WiFi or Ethernet. Your point of sale application communicates with the reader through either a LAN (using a Terminal SDK) or the internet (using the [server-driven integration](https://docs.stripe.com/terminal/payments/setup-integration.md?terminal-sdk-platform=server-driven)).

When communicating with the reader through the LAN, you must connect the reader to the same local network as your point of sale application. If you’re running into issues connecting your reader to the internet, see the [P630 troubleshooting guide](https://docs.stripe.com/terminal/readers/reference/p630.md).

### WiFi

To connect to WiFi or switch networks, go to the network and WiFi settings, choose the network, and connect. Attempting to join a new network disconnects the reader from any existing wireless connection. To learn more about supported WiFi networks, see [Network requirements](https://docs.stripe.com/terminal/network-requirements.md).

### Ethernet

Ethernet connectivity requires the Orange Dongle, which provides wired 10/100 Ethernet connectivity.
![](https://b.stripecdn.com/docs-statics-srv/assets/p630-accessories.9140f0956c7d5ba0c9f2fa9d7fd0d746.png)

Orange Dongle

### Network priority

The P630 reader prioritizes connecting through WiFi if possible.

## Change the UI appearance

By default, the UI of the P630 reader uses a light theme.
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-welcome-screen.903f1751a4041eefd1840d9a5d2f110f.png)

Welcome screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-payment-screen.4dd5fc4be4c989e6af7bd1b2a635ba5d.png)

Payment screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-processing-screen.f99410ddc0d26e095ffdda92e953e7ac.png)

Processing screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-approved-screen.ae53ca99ba84aefbf2cb1aacf9ef1a2e.png)

Approved screen

You can change the appearance of the UI to use a different theme in the settings menu. Go to [settings](https://docs.stripe.com/terminal/payments/setup-reader/p630.md#settings), then select **Appearance**, and select a new theme from the dropdown.
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-menu.e03e2092089fa18470a353da3fdad707.png)

Settings menu
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-appearance-menu.b83b814d09f1344e1407174e969def1c.png)

Appearance menu
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-theme.b07df3b6d20482df8790ecb9e19e8893.png)

Theme menu

## Change the default reader language

Access your settings. Find the language settings, and select the new language. Confirm your changes. You might need to restart the device for the change to take effect.

## Custom mounting

You can mount the P630 with or without a mounting plate to a wall or flat surface. To learn more, see the [P630 product sheet](https://docs.stripe.com/terminal/readers/product-sheets.md).

## Device specifications 

The following table provides the specifications for the Verifone P630.

| Spec | Details |
| --- | --- |
| Approximate dimensions | 170mm x 80mm x 33mm / 6.69 in x 3.15 in x 1.30 in |
| Approximate weight | 305g / 10.76oz |
| Display | 3.5" IPS LCD touchscreen, 320 x 480 |
| Memory | 2GB RAM |
| Storage | 32GB |
| Processor | Quad Core Cortex A53 |
| Charging connection | Verifone Custom |
| Communication interface | WiFi, Ethernet (with dongle) |
| Operating system | Android 13 |
| Camera | Downward barcode scanner present but not supported |
| Security | End-to-end encryption, P2PE capable. [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-80103) |

## See also

- [Verifone accessories](https://docs.stripe.com/terminal/payments/verifone/accessories.md)
- [Verifone product sheets](https://docs.stripe.com/terminal/readers/product-sheets.md)

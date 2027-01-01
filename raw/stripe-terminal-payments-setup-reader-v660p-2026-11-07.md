<!-- Source URL: https://docs.stripe.com/terminal/payments/setup-reader/v660p -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Verifone V660p reader

Learn how to set up the Verifone V660p reader.

> #### Verifone V660p availability
> 
> The Verifone V660p reader is generally available in the United States, in public preview in Austria, Belgium, Canada, the Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden, and Switzerland, and in private preview in Australia, France, Ireland, Singapore, and the United Kingdom.
> 
> To order a Verifone V660p or join a preview, [contact the Sales team](https://stripe.com/contact/sales).

The Stripe Terminal SDK connects to the reader over the internet, LAN, or handoff mode. This reader is compatible with the following integrations:

- JavaScript SDK
- iOS SDK
- Android SDK
- React Native SDK
- Server-driven

For the V660p, we recommend the [server-driven integration](https://docs.stripe.com/terminal/payments/setup-integration.md?terminal-sdk-platform=server-driven), which uses the Stripe API instead of a Terminal SDK. To view the reader’s parts and features, see the [V660P product sheet](https://docs.stripe.com/terminal/readers/product-sheets.md).

## Turn the reader on and off

Connect the reader to power by plugging the provided USB-C cable into the port on the left side of your reader. Connect the opposite end of the USB-C cable to the provided power adapter and plug it into a power outlet. The V660p requires 11W of power to operate properly. Verifone power adapters and cables are recommended for the charging and operation of the V660p and its accessories. Using alternative power adapters or cables might result in failure modes, including inadequate V660p charging, and can invalidate your product warranty.
![Verifone V660p](https://b.stripecdn.com/docs-statics-srv/assets/v660p-power.6aefe3bb0e1f5baeec254e77a1261ba0.png)

Power button

Charge the V660p device for eight hours before initial use. After the reader is fully charged, hold the start button for about 3 seconds until the device displays the startup screen. Don’t let the battery charge fall below 10% for an extended period of time, because that can permanently diminish the battery capacity.

Hold the start button for about 1 second until the message is displayed on the screen. Touch the “Off” selection to turn it off.

In a countertop deployment, leaving the device on for extended periods is expected. With a full charge, you can expect the battery to last about 10 hours or up to 72 hours in standby mode. Even when not in use, leave the V660p plugged in and powered on to receive automatic Stripe software updates.

## Access settings

To open the settings menu, swipe right from the left edge of the reader screen to reveal a **Settings** button. Tap the **Settings** button and enter the admin pin `07139`. From here, you can update your WiFi settings or generate a pairing code for device registration. Battery status appears at the top right of this screen. To close the settings menu, click the back arrow in the top left corner.
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-button.6f47bb2572f4ac12b13286dde247ad88.png)

Settings button
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-admin-pin-screen.37e0ae6a621abb2c506db9ae762c8e91.png)

Admin PIN screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-menu.e03e2092089fa18470a353da3fdad707.png)

Settings menu

## Screen timeout

The screen times out when the reader isn’t connected to a power source. The default timeout of 1 hour improves battery performance. To update this value, go to the settings, select **Appearance**, then select a new screen timeout from the dropdown. The device screen turns on automatically after a device interaction occurs (such as touching the screen or picking up the device), or when the device enters the payments flow and a payment is initiated.

## Connect the reader to the internet

Because the V660p is a smart reader, its reader software communicates directly with Stripe. Your point of sale application communicates with the reader through either a LAN (using a Terminal SDK) or the internet (using the [server-driven integration](https://docs.stripe.com/terminal/payments/setup-integration.md?terminal-sdk-platform=server-driven)).

When communicating with the reader through the LAN, you must connect the reader to the same local network as your point of sale application. If you’re running into issues connecting your reader to the internet, see the [V660p troubleshooting guide](https://docs.stripe.com/terminal/readers/reference/v660p.md).

### WiFi

To connect to WiFi or switch networks, go to the network and WiFi settings, choose the network, and connect. Attempting to join a new network disconnects the reader from any existing wireless connection. To learn more about supported WiFi networks, see [Network requirements](https://docs.stripe.com/terminal/network-requirements.md).

### Ethernet and USB Peripherals

Ethernet connectivity requires the optional Full Feature Base, which provides wired 10/100 Ethernet connectivity and allows your smart reader to remain fully charged with the charging cable. The Full Feature Base also provides two USB-A ports to connect peripherals. You can purchase the Full Feature Base separately in the [Dashboard](https://dashboard.stripe.com/terminal/shop).

To set up the feature base:

1. Connect the Ethernet cable from the feature base to your router.
2. Connect the feature base to power through the power adapter via the barrel connector. We recommend using the power adapter included with your Verifone V660p to make sure the appropriate power is provided to the feature base and attached peripherals.

To confirm the reader’s Ethernet connectivity, verify that the reader is charging and check whether the Ethernet icon is visible in the status bar.
![](https://b.stripecdn.com/docs-statics-srv/assets/wpe-battery-icon.d1e81d69ea61041f809e60d79e25be54.png)

Charging icon
![](https://b.stripecdn.com/docs-statics-srv/assets/wpe-ethernet-icon.c5ae0533a503eb51ee9c8d587a854af0.png)

Ethernet icon

The reader obtains an IP address using DHCP. As soon as the network cable is plugged in, the reader attempts to establish communication with Stripe.
![](https://b.stripecdn.com/docs-statics-srv/assets/v660p-accessories.2a8e7d3db19946cf1063846595342c99.png)

V660P and the Full Feature Base

For more information about these accessories, see [Verifone accessories](https://docs.stripe.com/terminal/payments/verifone/accessories.md).

### Network priority

The V660p prioritizes connecting through Ethernet if possible. Even if previously configured for WiFi, the reader switches to using an Ethernet connection when connected to the dock with a plugged-in Ethernet cable. If you remove the reader from the dock, it switches back to the WiFi connection.

If you dock the reader, but you don’t have an Ethernet cable plugged in, it uses WiFi. Regardless of connectivity while docked, you can still connect to WiFi and manage networks on the device.

## Change the UI appearance

By default, the UI of the V660p reader uses a light theme.
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-welcome-screen.903f1751a4041eefd1840d9a5d2f110f.png)

Welcome screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-payment-screen.4dd5fc4be4c989e6af7bd1b2a635ba5d.png)

Payment screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-processing-screen.f99410ddc0d26e095ffdda92e953e7ac.png)

Processing screen
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-approved-screen.ae53ca99ba84aefbf2cb1aacf9ef1a2e.png)

Approved screen

You can change the appearance of the UI to use a different theme in the settings menu. Go to [settings](https://docs.stripe.com/terminal/payments/setup-reader/v660p.md#settings), then select **Appearance**, and select a new theme from the dropdown.
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-menu.e03e2092089fa18470a353da3fdad707.png)

Settings menu
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-appearance-menu.b83b814d09f1344e1407174e969def1c.png)

Appearance menu
![](https://b.stripecdn.com/docs-statics-srv/assets/s700-settings-theme.b07df3b6d20482df8790ecb9e19e8893.png)

Theme menu

## Change the default reader language

Access your settings and find the language settings. Select the new language and confirm the change. You might need to restart the device for the change to take effect.

## Device specifications 

The following table provides the specifications for the Verifone V660p. The battery life is only an estimate. The actual battery life varies depending on product settings and deployed features.

| Spec | Details |
| --- | --- |
| Approximate dimensions | 205 mm x 84 mm x 64 mm / 8.07 in x 3.31 in x 2.52 in |
| Approximate weight | 456g / 16.08oz |
| Display | 5.5" HD IPS LCD touchscreen, 720 x 1440 |
| Battery capacity | Rechargeable Li-Polymer, 7.3V, 5,000mAh |
| Battery life | 3 hours time to charge, 72 hours (standby), 12 hours (active use) |
| Memory | 2GB RAM |
| Storage | 32GB |
| Processor | Quad Core Cortex A53 |
| Charging connection | USB-C port, Accessory dock |
| Communication interface | WiFi, Ethernet with optional dock |
| Operating system | Android 13 |
| Camera | Front and rear present but not supported |
| Audio jack | Supported |
| Security | End-to-end encryption, P2PE capable. [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-30568) |

## See also

- [Verifone accessories](https://docs.stripe.com/terminal/payments/verifone/accessories.md)
- [Verifone product sheets](https://docs.stripe.com/terminal/readers/product-sheets.md)

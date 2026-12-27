<!-- Source URL: https://developer.paypal.com/reference/guidelines/info-security-guidelines.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Security guidelines and best practices
description: Follow security best practices for PayPal integrations and
  information security guidelines for developers.
badges:
  - type: neutral
    text: API
---

# Security guidelines and best practices (/reference/guidelines/info-security-guidelines)



Follow these security guidelines and best practices for development projects and system integrations. The guidelines fall into two topics:

* [Security best practices for PayPal integrations](#security-best-practices-for-paypal-integrations)
* [Information security guidelines for developers](#information-security-guidelines-for-developers)

## Security best practices for PayPal integrations [#security-best-practices-for-paypal-integrations]

The following guidelines cover both [secure communications](#secure-communications) and development practices for [secure applications](#secure-applications).

### Secure communications [#secure-communications]

The [SSL/TLS protocols](https://en.wikipedia.org/wiki/Transport_Layer_Security) are the basis for secure communications on the web. They are also under constant attack. Security experts study the SSL/TLS protocols for vulnerabilities to stay ahead of attackers. The [POODLE](https://en.wikipedia.org/wiki/POODLE) and [Heartbleed](https://en.wikipedia.org/wiki/Heartbleed) vulnerabilities resulted from such studies. To help keep your integration safe from current and future security threats, follow these best practices:

1. [Discontinue use of the VeriSign G2 Root Certificate](#discontinue-use-of-the-verisign-g2-root-certificate)
2. [Upgrade to SHA-256 SSL certificates](#upgrade-to-sha-256-ssl-certificates)
3. [Use TLS version 1.2 or higher](#use-tls-version-12-or-higher)
4. [Let the protocol negotiate the highest version](#let-the-protocol-negotiate-the-highest-version)
5. [Do not hard code specific ciphers](#do-not-hard-code-specific-ciphers)
6. [Allow Perfect Forward Secrecy](#allow-perfect-forward-secrecy)
7. [Stay vigilant](#stay-vigilant)

> **Note:** **Important:** Risks of not following these best practices
>
> Your integration with PayPal might work today, but if PayPal disables certain cipher suites or protocol versions, your integration might be at risk. More importantly, you might be compromising the integrity of customer data and ultimately your brand. Review your integration for security gaps now.

* ### Discontinue use of the VeriSign G2 Root Certificate [#discontinue-use-of-the-verisign-g2-root-certificate]

  The public certificate authority industry is actively [phasing out 1024-bit root certificates](https://www.computerworld.com/article/1626082/the-end-for-1024bit-ssl-certificates-is-near-mozilla-kills-a-few-more-3.html) and replacing them with more secure 2048-bit root certificates. Discontinue use of SSL connections that rely on the older 1024-bit certificates, such as the VeriSign G2 Root Certificate.

* ### Upgrade to SHA-256 SSL certificates [#upgrade-to-sha-256-ssl-certificates]

  Increases in computing power threaten SHA-1, an older cryptographic algorithm. Transition from SSL certificates that use SHA-1 to the stronger SHA-256 signing algorithm.

* ### Use TLS version 1.2 or higher [#use-tls-version-12-or-higher]

  PayPal requires TLS 1.2 or higher for all HTTPS connections. TLS versions 1.0 and 1.1 and SSL versions 1.0, 2.0, and 3.0 are older protocols with known vulnerabilities, and PayPal deprecated them.

  PayPal also requires HTTP/1.1 for all connections.

* ### Let the protocol negotiate the highest version [#let-the-protocol-negotiate-the-highest-version]

  Because internet protocols change frequently in response to threats, do not hard code your integration to a specific version. Instead, let the protocol negotiate the highest version automatically.

* ### Do not hard code specific ciphers [#do-not-hard-code-specific-ciphers]

  Hard coding specific ciphers in your integration creates risk for the following reasons:

  * Ciphers such as [RC4](https://community.qualys.com/blogs/securitylabs/2013/03/19/rc4-in-tls-is-broken-now-what) and [DES](https://en.wikipedia.org/wiki/Data_Encryption_Standard#Security_and_cryptanalysis) are widely used for TLS but have been shown to be insecure and vulnerable to attack.
  * More advanced ciphers, such as [AES](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) and [GCM](https://en.wikipedia.org/wiki/Galois/Counter_Mode), while among the strongest available today, might prove to be vulnerable in the future.
  * Security exploits might cause PayPal to disable certain ciphers in the future.

    To minimize your vulnerability to current and future threats, do not specify particular ciphers in your integrations.

* ### Allow perfect forward secrecy [#allow-perfect-forward-secrecy]

  [Perfect forward secrecy](https://en.wikipedia.org/wiki/Forward_secrecy) (PFS) is designed to prevent the compromise of a long-term secret key from affecting the confidentiality of past or future conversations. Implement PFS in your integration.

  With PFS implemented, any secure transmissions you have recorded in the past are still secure and cannot be compromised, even if a current key is compromised. The same applies to future transmissions. Without PFS, if a single transmission is compromised, then all past and future transmissions could be compromised.

  When you implement PFS, allow the protocol to negotiate the highest version of TLS and do not use hard-coded specific ciphers. When PFS is enabled, PayPal handles the TLS protocol negotiation. Do not restrict Diffie-Hellman Key Exchange ([DHE](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange)) or Elliptic Curve Diffie–Hellman ([ECDHE](https://en.wikipedia.org/wiki/Elliptic_curve_Diffie%E2%80%93Hellman)) ciphers in your integration.

* ### Stay vigilant [#stay-vigilant]

  Integration is not a one-time, future-proof activity, because the threat of cyberattacks requires constant vigilance. PayPal continuously works to protect its sellers and stay ahead of trends in internet security. To reduce your vulnerability, check your integration against industry best practices at least once each year. Following these steps can make a major difference to the security of your integration.

### Secure applications [#secure-applications]

Follow these best practices to make the applications you develop secure and optimized for the best possible user experience.

* ### Do not use a WebView to show PayPal web pages within your application [#do-not-use-a-webview-to-show-paypal-web-pages-within-your-application]

  Your application must not use a WebView or similar custom browser mechanism to show PayPal web pages. Instead, use an appropriate PayPal SDK to manage the PayPal flow, or open the PayPal web page in the system browser or an approved browser-view mechanism, such as Safari View Controller on iOS or Chrome Custom Tabs on Android.

## Information security guidelines for developers [#information-security-guidelines-for-developers]

On the PayPal platform, developers can create applications that make purchases on behalf of third-party customers without redirecting the customers to paypal.com to complete the payment transactions. Such merchant-initiated billings for nonrecurring and nonsubscription payments include Adaptive Payments pre-approvals and Express Checkout reference transactions.

Pre-approvals and reference transactions provide a buying flow in which customers never leave the application or website where they make the purchase. However, the developer of such an application must meet the *Information Security Guidelines* in this section when they code an application that integrates merchant-initiated billing.

To use the pre-approval capability, applications must get the PayPal user's express consent for this no-login type of payment. PayPal provides developers with the consent language during the application review process, or earlier on request. For details, see the [PayPal Developer Agreement](https://www.paypal.com/webapps/mpp/ua/xdeveloper-full).

The Information Security Guidelines are specific to the pre-approval capabilities and relate to the following areas:

* Authentication
* Anti-phishing
* Cross-site scripting and cross-site request forgery protection
* Site security process
* Addition of particular content or features, on request, to help detect fraud

### Authentication requirements [#authentication-requirements]

Authentication determines who is sending any given request for access to a system or application. For example, a customer can enter a user ID and password during login. Alternatively, an application can retrieve authentication credentials from a cookie or FSO provided during a previous session on the website.

The following are PayPal's authentication requirements for applications that use the no-login type of pre-approval capability:

* #### Passwords must conform to industry best practices for content [#passwords-must-conform-to-industry-best-practices-for-content]

  Passwords should be at least six characters and contain at least one letter and one number, for example `fr1gx9`. Validate candidate passwords that meet these requirements against a dictionary of common passwords and a list of rules. For example, reject a candidate password such as `blink182`, the name of a musical group, because it is too common. Passwords that match the user ID also fail a rules test.

* #### Login passwords must be securely encrypted in transmission and must be stored in a non-reversible fashion [#login-passwords-must-be-securely-encrypted-in-transmission-and-must-be-stored-in-a-non-reversible-fashion]

  To prevent anyone from capturing the password during login, send it over an encrypted channel such as HTTPS. This prevents someone who listens on the network from capturing the password.

  Additionally, store the password on the server so that even internal employees with access to the database and encryption keys cannot retrieve the password in clear text. A common method is to hash the password with a unique identifier, or salt, associated with the individual user.

* #### Session tokens such as browser session cookies must be protected against session theft by only transmitting them in secure sessions [#session-tokens-such-as-browser-session-cookies-must-be-protected-against-session-theft-by-only-transmitting-them-in-secure-sessions]

  Websites generally use the information stored in session cookies to authenticate each request. Protect these cookies from hijacking by anyone who can listen on the same network. To do so, mark the cookie as secure so the browser transmits it only when connected to the site using HTTPS.

* #### Session tokens must be generated in such a manner as to be cryptographically strong and highly resistant to prediction of session cookie values [#session-tokens-must-be-generated-in-such-a-manner-as-to-be-cryptographically-strong-and-highly-resistant-to-prediction-of-session-cookie-values]

  Use a cryptographically strong method to generate session tokens so that attackers cannot predict session cookie values.

* #### Session tokens that have been idle for more than 15 minutes must be re-authenticated with a login before processing PayPal transactions [#session-tokens-that-have-been-idle-for-more-than-15-minutes-must-be-re-authenticated-with-a-login-before-processing-paypal-transactions]

  To confirm that someone else is not now using a computer left idle for 15 minutes, require a login before a PayPal transaction if the session has ever been idle for 15 minutes.

* #### A control must be implemented that prevents the brute force attack of login credentials [#a-control-must-be-implemented-that-prevents-the-brute-force-attack-of-login-credentials]

  A common attack against websites is to try to log in with a variety of commonly used passwords for a given login ID. Use a method that prevents this type of attack. A common solution is to lock login attempts on an account for a period of time. To keep these lockouts from becoming a means of denial-of-service attacks against accounts, cancel the lockouts after a period of time. A few hours is typical.

* #### A control must be implemented that prevents brute force guessing of passwords, especially if the attack is originating from a botnet [#a-control-must-be-implemented-that-prevents-brute-force-guessing-of-passwords-especially-if-the-attack-is-originating-from-a-botnet]

  This control typically requires collecting metadata about logons, logging the metadata in a central log store, and performing real-time analytics on that data. If the analytics detect a brute force attack, turn on a strong CAPTCHA that resists machine and scripted attacks. Other implementation techniques exist, but this technique is the least invasive from a user experience perspective. This control differs conceptually and functionally from the control that prevents brute force attacks on login credentials.

* #### Must be able to support users registered with security keys for PayPal transactions [#must-be-able-to-support-users-registered-with-security-keys-for-paypal-transactions]

  Support users who have signed up for higher levels of authentication on their PayPal account. These users must still be able to log in properly, if required. An example is the PayPal Security Key, which requires a one-time password.

* #### All communication of sensitive information, such as passwords and session cookies, must be protected by TLS [#all-communication-of-sensitive-information-such-as-passwords-and-session-cookies-must-be-protected-by-tls]

  All versions of the SSL stack are insecure. Use the newer TLS protocols instead.

* #### Technical measures should be taken to ensure that the parts of the site that don't need to be able to read, or write, to the session cookies should not be able to do so [#technical-measures-should-be-taken-to-ensure-that-the-parts-of-the-site-that-dont-need-to-be-able-to-read-or-write-to-the-session-cookies-should-not-be-able-to-do-so]

  This requirement exists because of the standard cookie and domain binding rules, which give many parts of a large application visibility into the cookie set and can cause security risks.

* #### Anti-phishing requirements [#anti-phishing-requirements]

  PayPal works to combat attackers who send emails to customers that claim to be from PayPal and link to malicious sites that look like PayPal. These sites trick the customer, capture login credentials, and sometimes steal financial and personal information.

* #### Login credentials must be collected only on pages that implement HTTPS with Extended Validation (EV) certificates [#login-credentials-must-be-collected-only-on-pages-that-implement-https-with-extended-validation-ev-certificates]

  So that customers can verify they are connected to the partner site, and to encourage good practices, collect login credentials only on pages that use HTTPS with EV certificates.

* #### Must be a process to proactively monitor for and shut down spoof sites [#must-be-a-process-to-proactively-monitor-for-and-shut-down-spoof-sites]

  PayPal uses multiple techniques to identify spoof sites that support various forms of phishing. After PayPal identifies a site, PayPal proactively shuts it down to prevent continued risk exposure to PayPal customers. To ensure end-to-end security of the model, the partner must also implement monitoring and site takedown activities.

* #### There must be a process whereby customers can report spoof sites [#there-must-be-a-process-whereby-customers-can-report-spoof-sites]

  Manually verify that the reported sites are spoof sites. After verification, send the URLs as quickly as possible to industry denylists, such as APWG's and MarkMonitor's.

* #### Cross-site scripting and cross-site request forgery protection [#cross-site-scripting-and-cross-site-request-forgery-protection]

  An attacker can reflect information from the user's browser back into a web page that contains HTML or JavaScript. The attacker uses this content to alter the look of the web page while the URL still indicates that the customer is connected to the original website. A cross-site request forgery attack presents a link to a site where the customer might already be authenticated. The link contains encoded information that causes the site to run a request that the user did not intend.

  The primary web application should:

  * Contain appropriate framework components that ensure the site is not subject to cross-site scripting [(XSS)](https://en.wikipedia.org/wiki/Cross-site_scripting) attacks.
  * Contain appropriate framework components that ensure the site is not subject to cross-site request forgery [(XSRF)](https://en.wikipedia.org/wiki/Cross-site_request_forgery) attacks.
  * Be tested periodically using a commercially available tool or service to demonstrate that it is not vulnerable to XSS or XSRF attacks. Test the site as new code is deployed.

* #### Site security process [#site-security-process]

  There must be a vulnerability management process that manages the infrastructure on which the site operates.

  There should be a feed of vulnerability information from one or more reliable sources , such as IT-ISAC, iDefense, and Symantec. The data from that feed should be reviewed to determine which vulnerabilities are relevant. Vulnerabilities should be categorized by criticality, and the relevant patches applied based on that criticality designation.

  Similarly, there must be a process by which vulnerabilities in application libraries should be managed, and the application rebuild and release process prioritized.

  There must be a secure development process, which describes the standards that help make the site secure, and all relevant staff (which need not be all developers) should be trained on secure development techniques.

  There must be a way by which the site security process can be demonstrated to be working.

  This could occur through the use of industry-standard reviews, such as PCI, auditor-driven reviews such as SAS/70, or commercial reviews such as the Cybertrust certification.

* #### Pre-approved payments product enhancements [#pre-approved-payments-product-enhancements]

  PayPal might ask you to add particular content or features to specific webpages to help detect fraud. In general, these requests involve technical changes that are lightweight to implement. However, PayPal cannot determine whether such changes are needed until the product is in a live deployment and potentially under attack by fraudsters.

  As PayPal continues to improve the pre-approved payment product, the partner implements the enhanced product version in a timely manner. In the future, PayPal might add a redirect to paypal.com to the pre-approved payments product to run risk and security checks. This redirect is normally transparent to the user unless PayPal risk controls are triggered.

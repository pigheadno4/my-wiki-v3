<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/reports/access-sftp-reports.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Access SFTP reports
---

# Access SFTP reports (/api/nvp-soap/payflow/reports/access-sftp-reports)



PayPal's report server is a secure file transfer protocol (SFTP) server that enables business partners and large merchants to fetch PayPal processing results. You can communicate with the server through the command line or any SFTP client of your choice, such as WinSCP, Cyberduck, or FileZilla. See [PayPal Secure FTP Server Specification](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/PP_LRD_SecureFTP.pdf) for more information about communicating with the server after you've set up your account.

## Know before you code [#know-before-you-code]

* It can take up to 48 hours to create an SFTP server user account. PayPal sends an email message to your primary email address when the server is ready.
* The PayPal account user interface recently changed. If you're having trouble finding the **Secure FTP** item after your account has been enabled, refer to [Secure SFTP Server Users](https://www.paypal.com/cgi-bin/webscr?cmd=_profile-dropbox). [Contact us](https://www.paypal.com/smarthelp/contact-us/) to have your PayPal account enabled for report access before you can create an SFTP user account.

## Create SFTP user account [#create-sftp-user-account]

1. Log in to your [PayPal account](https://www.paypal.com).
2. Hover over your name and then click **Account Settings** from the dropdown menu.
3. On the **Account access** page, click **Update** next to the **Secure FTP** item.
4. Follow the instructions on the screen until you complete the user account setup and the final screen displays the new user information.

## Download reports [#download-reports]

Download your reports from PayPal's live or sandbox environment.

> **Note:** **Note:** For access to any of the Transaction reports, [contact us](https://www.paypal.com/smarthelp/contact-us) to enable subscription. Once enabled, navigate to the reports section of your account and click subscribe on the report you want.

To use command-line SFTP to retrieve reports:

1. Open a Terminal window.
   * To access reports on sandbox:

     ```html lineNumbers
     $ sftp <sftp_account_username>@reports.sandbox.paypal.com
     ```
   * To access reports on live:

     ```html lineNumbers
     $ sftp <sftp_account_username>@reports.paypal.com
     ```
2. Enter your SFTP account password.
3. Change directory to your outgoing reports:

   ```text lineNumbers
   $ cd ppreports/outgoing
   ```
4. List the files in this directory:

   ```text lineNumbers
   $ ls
   ```
5. Download report files:

   ```html lineNumbers
   $ Get <filename>
   ```
6. Log off the reporting server:

   ```text lineNumbers
   $ `exit`
   ```

## See also [#see-also]

* For more information about retrieving reports by using an SFTP client such as WinSCP for Windows, go to [PayPal's Merchant Technical Support website](https://www.paypal.com/smarthelp/search?channel=mts\&q=sftp%20reports).
* [T-codes](/v5/reports/reference/t-codes/)

## See also [#see-also-1]

* [T-codes](/v5/reports/reference/t-codes/)

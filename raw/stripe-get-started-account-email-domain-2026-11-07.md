<!-- Source URL: https://docs.stripe.com/get-started/account/email-domain -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Custom email domain

Set up your own custom domain to interact with your customers.

By default, when Stripe sends invoices, receipts, and failed payment notifications to your customers, it sends them from the `stripe.com` domain. You can change this to a custom domain.

## Set up a custom email domain 

To start sending emails from your own domain, complete the following steps:

1. [Add your domain](https://docs.stripe.com/get-started/account/email-domain.md#adding_domain) in the Dashboard.
2. [Verify your domain](https://docs.stripe.com/get-started/account/email-domain.md#verifying_domain) to allow sending.
3. [Set your sending domain](https://docs.stripe.com/get-started/account/email-domain.md#setting_sending_domain) as your domain.

To modify the look and feel of your emails, go to your [Branding](https://dashboard.stripe.com/account/branding) settings.

## Add your domain

Navigate to your [Customer email](https://dashboard.stripe.com/settings/emails) settings and add the domain that you want to send customer emails from.

## Verify your domain

To verify your domain, you must configure the Domain Name System (DNS) records provided in the Dashboard. These DNS records are necessary to verify your domain ownership and reliable email delivery.

The procedure for adding DNS records to the DNS server for your domain depends on who provides your DNS service. Consult the documentation for your DNS service for specific instructions.

### Instructions for popular providers

- [Amazon Web Services](https://docs.aws.amazon.com/ja_jp/Route53/latest/DeveloperGuide/resource-record-sets-creating.html)
- [Cloudflare DNS](https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records) (Don’t proxy the provided records)
- [DreamHost](https://help.dreamhost.com/hc/en-us/articles/215414867-How-do-I-add-custom-DNS-records-)
- [GoDaddy](https://www.godaddy.com/help/add-a-cname-record-19236)
- [Squarespace](https://support.squarespace.com/hc/en-us/articles/205812348-Accessing-your-Squarespace-managed-domain-s-DNS-settings)
- [Hostgator](https://www.hostgator.com/help/article/changing-dns-records)
- [IIJ](https://manual.iij.jp/dpf/help/19630452.html)
- [MuuMuu Domain](https://support.muumuu-domain.com/hc/ja/articles/360046453854-%E3%83%A0%E3%83%BC%E3%83%A0%E3%83%BCDNS%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0%E8%A8%AD%E5%AE%9A)
- [Onamae.com](https://www.onamae.com/guide/p/70)
- [Sakura Internet](https://help.sakura.ad.jp/domain/2302/?article_anchor=js-nav-5)

It can take up to 72 hours for DNS record changes to be confirmed. Stripe lets you know whether your domain has been verified.

### Troubleshoot DNS issues 

If your domain hasn’t been verified after 72 hours, try the following:

- Correct any typos. You can check your domain records in the Dashboard’s [Customer emails](https://dashboard.stripe.com/settings/emails) settings by clicking **Verify domain** to filter issues.

- Make sure you don’t have any records that share the same name as the provided CNAME records. CNAME records must be the [only record present](https://tools.ietf.org/html/rfc2181#section-10.1) for a record name.

- Make sure the added record names don’t include your domain twice. Some providers automatically append DNS record names with the domain name. For example, to create a record with the name **bounce.example.com**, enter only `bounce` in the **Name** field.

- Check that the DNS records are published. You can verify this by using a [DNS lookup tool](https://dnschecker.org/all-dns-records-of-domain.php), which displays the published records for your domain.

If you’ve tried all of our troubleshooting recommendations and are still having trouble verifying your domain, contact your DNS provider.

### DNS records 

Each category of record that needs to be configured has a purpose.

| Record Category | Type | Purpose |
| --- | --- | --- |
| Stripe proof-of-ownership | TXT | Before you can send email from a domain, we must confirm ownership of the domain you plan to use. |
| Mail From Domain | CNAME | This specifies the source of the message to the receiving email server and the [Sender Policy Framework (SPF)](https://tools.ietf.org/html/rfc7208) policy to allow sending. |
| [DomainKeys Identified Mail (DKIM)](https://dkim.org/) | CNAME | These allow a mail server to verify that a third party didn’t modify a message in transit. |

> After we verify the domain, don’t delete the provided DNS records from your domain. Stripe frequently checks these records. If a record becomes invalid or goes missing, we notify you. Also, make sure to correct DNS records within 48 hours. If you don’t, we send customer emails from *stripe.com* until you resolve the problem.

### Sender authentication (DMARC) 

To use a custom email domain, you need to set up a DMARC policy for your domain. [Domain-based Message Authentication, Reporting & Conformance (DMARC)](https://dmarc.org/) shields your domain from impersonation attacks, such as phishing. Notably, major email providers like Google and Yahoo now necessitate DMARC for those sending bulk emails.

You publish DMARC policy as a DNS TXT record. The record’s name is always `_dmarc`, and the value comprises tag-value pairs that symbolize your policy. Additionally, you can learn about all the [supported tags and their uses](https://dmarc.org/overview/), but let’s cover some of the most significant tags:

| Tag | Description | Sample value |
| --- | --- | --- |
| v (required) | The protocol version. This must always be DMARC1. | v=DMARC1 |
| p (required) | The policy for domain. The possible values are: none, quarantine, reject. | p=none |
| rua (optional) | Address(es) to receive aggregate reports | rua=mailto:report@example.com |

If you’re new to DMARC, we suggest beginning with a `p=none` policy for initial monitoring, then switch to either `quarantine` or `reject` in due course. After you’ve settled on the appropriate policy, you must incorporate the following DNS record into your domain:

| Type | Name | Value |
| --- | --- | --- |
| TXT | `_dmarc` | Your DMARC policy. For example: `v=DMARC1; p=none; rua=mailto:report@example.com` |

> We don’t currently support strict SPF alignment. Make sure your DMARC policy doesn’t have `aspf=s`.
> 
> If you’re already using this domain to send email, use caution when adding DMARC to make sure that it doesn’t interfere with your existing configuration. Consult an email or IT professional before adding or modifying this record.

## Set your sending domain

If Stripe has verified your domain, you’ll see a **Verified** badge under the **Verification** column in your [Customer email](https://dashboard.stripe.com/settings/emails) settings. Customer emails are now sent from your domain. You can send a test email by clicking the overflow menu (⋯).

Whenever a customer replies to your emails, their responses are sent to the support email address you specified in your [public business information](https://dashboard.stripe.com/settings/public).

### Supported address configurations

After you specify a custom domain, you can send emails to your customers from the following email usernames:

- `billing`
- `card-expiring`
- `failed-payments`
- `invoice`
- `invoice+statements`
- `receipts`
- `support`
- `support+express`
- `trial-ending`
- `upcoming-invoice`

## Optional: Change email domains

We must verify each domain that you want to set as your sending domain. To switch to a new domain, return to [Add your domain](https://docs.stripe.com/get-started/account/email-domain.md#setup). You can always switch back to sending your customer emails using `stripe.com`.

When you’re no longer using a domain to send customer emails, you can remove it from your [Customer email](https://dashboard.stripe.com/settings/emails) settings. In the **Your custom email domains** section, click the overflow menu (⋯) next to the domain name and select **Remove domain**. After removing the domain from your Dashboard, remove the unused DNS records from your DNS service.

### Instructions for popular providers

- [Amazon Web Services](https://docs.aws.amazon.com/ja_jp/Route53/latest/DeveloperGuide/resource-record-sets-deleting.html)
- [Cloudflare DNS](https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records)
- [DreamHost](https://help.dreamhost.com/hc/en-us/articles/360056012291)
- [GoDaddy](https://www.godaddy.com/help/delete-dns-records-19210)
- [Squarespace](https://support.squarespace.com/hc/en-us/articles/218813967#toc-disconnect-the-domain--optional-)
- [Hostgator](https://www.hostgator.com/help/article/changing-dns-records)
- [IIJ](https://manual.iij.jp/dpf/help/19630452.html)
- [MuuMuu Domain](https://support.muumuu-domain.com/hc/ja/articles/360046453854-%E3%83%A0%E3%83%BC%E3%83%A0%E3%83%BCDNS%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0%E8%A8%AD%E5%AE%9A)
- [Onamae.com](https://www.onamae.com/guide/p/70)
- [Sakura Internet](https://help.sakura.ad.jp/domain/2302/?article_anchor=js-nav-5)

## Optional: Use the same email domain on multiple Stripe accounts

You can use the same email domain on multiple Stripe accounts by following the steps described above. To verify the domain, create one TXT record for each account, or if your provider doesn’t support this, create a single TXT record with one account per line.

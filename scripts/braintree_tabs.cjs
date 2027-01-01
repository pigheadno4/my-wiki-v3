// Read alternate examples from one public article in an isolated browser.
// The Python collector also verifies the tab order and the default example.
const url = new URL(process.argv[2])
if (url.origin !== 'https://developer.paypal.com' || !url.pathname.startsWith('/braintree/docs/')) {
  throw new Error('Expected a Braintree documentation URL')
}

async function readExamples() {
  const paths = [__dirname]
  if (process.argv[3]) paths.push(process.argv[3])
  const { chromium } = require(require.resolve('playwright', { paths }))
  const browser = await chromium.launch({ channel: process.env.BRAINTREE_CHROME_CHANNEL || 'chrome' })
  try {
    const page = await browser.newPage()
    const response = await page.goto(url.href, { waitUntil: 'load', timeout: 40000 })
    if (response.status() !== 200 || page.url() !== url.href ||
        await page.locator('link[rel="canonical"]').getAttribute('href') !== url.href) {
      throw new Error('Unexpected browser document identity')
    }
    const containers = page.locator('.main-article-content .styles_tab_container')
    const groups = []
    for (const container of await containers.all()) {
      const tabs = container.locator('ol li.styles_tab_list_item')
      if (await tabs.count() < 2) continue
      const group = []
      for (const tab of await tabs.all()) {
        await tab.click({ timeout: 5000 })
        const active = container.locator('ol li.styles_tab_list_active')
        if (await active.innerText() !== await tab.innerText()) {
          throw new Error('Example did not switch tabs')
        }
        const pre = container.locator('pre')
        group.push({
          label: (await tab.innerText()).trim(),
          lang: await pre.locator('code').getAttribute('class') || '',
          code: await pre.innerText()
        })
      }
      groups.push(group)
    }
    process.stdout.write(JSON.stringify(groups))
  } finally {
    await browser.close()
  }
}

readExamples().catch(error => {
  console.error(error.message)
  process.exitCode = 1
})

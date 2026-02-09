
const { chromium } = require('playwright');
const path = require('path');

(async () => {
    const launchOptions = {
        headless: true,
    };

    // Add proxy support
    const proxy = process.env.GLOBAL_PROXY;
    if (proxy) {
        try {
            const proxyUrl = new URL(proxy);
            // Chromium does not support SOCKS5 auth. Convert to HTTP if possible or try.
            const protocol = proxyUrl.protocol.replace('socks5', 'http');
            launchOptions.proxy = {
                server: `${protocol}//${proxyUrl.hostname}:${proxyUrl.port}`,
            };
            if (proxyUrl.username) {
                launchOptions.proxy.username = decodeURIComponent(proxyUrl.username);
            }
            if (proxyUrl.password) {
                launchOptions.proxy.password = decodeURIComponent(proxyUrl.password);
            }
            console.log(`Using proxy: ${launchOptions.proxy.server} (with auth)`);
        } catch (e) {
            console.error(`Invalid proxy URL: ${proxy}`);
            launchOptions.proxy = { server: proxy };
        }
    }

    try {
        const browser = await chromium.launch(launchOptions);
        const page = await browser.newPage();
        const targetUrl = 'https://www.google.com';
        console.log(`Navigating to ${targetUrl}...`);
        await page.goto(targetUrl, { timeout: 30000, waitUntil: 'domcontentloaded' });
        console.log(`Page title: ${await page.title()}`);

        // Set viewport
        await page.setViewportSize({ width: 1280, height: 720 });

        // Perform Search
        console.log("Typing search query...");
        try {
            // Handle "Before you continue to Google" consent if it appears (common in headless/proxy)
            const consentButton = await page.$('button:has-text("Accept all")');
            if (consentButton) {
                await consentButton.click();
                await page.waitForTimeout(1000);
            }

            await page.fill('textarea[name="q"]', 'Antigravity Browser Control');
            await page.press('textarea[name="q"]', 'Enter');

            console.log("Waiting for results...");
            await page.waitForSelector('#search', { timeout: 10000 });
        } catch (e) {
            console.log("Search interaction error (might be different selector/CAPTCHA):", e.message);
            // Verify if we are stuck on a CAPTCHA or consent page
            await page.screenshot({ path: path.join(__dirname, 'debug_error.png') });
        }

        const screenshotPath = path.join(__dirname, 'antigravity_search_result.png');
        await page.screenshot({ path: screenshotPath });
        console.log(`Screenshot saved to: ${screenshotPath}`);

        await browser.close();
        console.log("Success!");
    } catch (error) {
        console.error(`Error: ${error.message}`);
        process.exit(1);
    }
})();

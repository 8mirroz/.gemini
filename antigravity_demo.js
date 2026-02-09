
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
        const targetUrl = 'http://example.com';
        console.log(`Navigating to ${targetUrl}...`);
        await page.goto(targetUrl, { timeout: 60000, waitUntil: 'domcontentloaded' });
        console.log(`Page title: ${await page.title()}`);

        // Set viewport
        await page.setViewportSize({ width: 1280, height: 720 });

        const screenshotPath = path.join(__dirname, 'antigravity_proof.png');
        await page.screenshot({ path: screenshotPath });
        console.log(`Screenshot saved to: ${screenshotPath}`);

        await browser.close();
        console.log("Success!");
    } catch (error) {
        console.error(`Error: ${error.message}`);
        process.exit(1);
    }
})();

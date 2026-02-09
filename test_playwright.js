
const { chromium } = require('playwright');

(async () => {
    const proxy = process.env.GLOBAL_PROXY;
    const launchOptions = {
        headless: true,
    };
    if (proxy) {
        try {
            const proxyUrl = new URL(proxy);
            // Chromium does not support SOCKS5 auth. Convert to HTTP if possible or try.
            // Assuming the proxy supports HTTP CONNECT on the same port or we treat it as HTTP for auth.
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
        console.log("Navigating to example.com...");
        await page.goto('http://example.com', { timeout: 15000 });
        console.log(`Page title: ${await page.title()}`);
        await browser.close();
        console.log("Success!");
    } catch (error) {
        console.error(`Error: ${error.message}`);
        process.exit(1);
    }
})();

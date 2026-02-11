
const { chromium } = require('playwright');

(async () => {
    const launchOptions = {
        headless: true,
    };

    try {
        const browser = await chromium.launch(launchOptions);
        const page = await browser.newPage();
        console.log("Navigating to example.com WITHOUT PROXY...");
        await page.goto('http://example.com', { timeout: 15000 });
        console.log(`Page title: ${await page.title()}`);
        await browser.close();
        console.log("Success!");
    } catch (error) {
        console.error(`Error: ${error.message}`);
        process.exit(1);
    }
})();

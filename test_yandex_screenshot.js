
const { chromium } = require('playwright');
const path = require('path');

(async () => {
    const launchOptions = {
        headless: true,
    };

    try {
        const browser = await chromium.launch(launchOptions);
        const page = await browser.newPage();
        const targetUrl = 'https://yandex.ru';
        console.log(`Navigating to ${targetUrl}...`);
        await page.goto(targetUrl, { timeout: 30000, waitUntil: 'networkidle' });
        console.log(`Page title: ${await page.title()}`);

        const screenshotPath = path.join(__dirname, 'yandex_test.png');
        await page.screenshot({ path: screenshotPath });
        console.log(`Screenshot saved to: ${screenshotPath}`);

        await browser.close();
        console.log("Success!");
    } catch (error) {
        console.error(`Error: ${error.message}`);
        process.exit(1);
    }
})();

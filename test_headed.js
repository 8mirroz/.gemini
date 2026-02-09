
const { chromium } = require('playwright');

(async () => {
    console.log("Attempting to launch HEADED browser...");
    try {
        const browser = await chromium.launch({ headless: false });
        const page = await browser.newPage();
        await page.goto('http://example.com');
        console.log("Headed browser launched successfully!");
        await browser.close();
        process.exit(0);
    } catch (error) {
        console.error("Failed to launch headed browser:", error.message);
        process.exit(1);
    }
})();

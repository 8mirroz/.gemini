
import asyncio
from playwright.async_api import async_playwright
import os

async def run():
    async with async_playwright() as p:
        # Use proxy if available in env
        proxy = os.getenv('GLOBAL_PROXY')
        launch_kwargs = {
            "headless": True
        }
        if proxy:
            # Playwright proxy format: { 'server': '...', 'username': '...', 'password': '...' }
            # But the CLI allows a string.
            launch_kwargs["proxy"] = {"server": proxy}
            print(f"Using proxy: {proxy}")
        
        try:
            browser = await p.chromium.launch(**launch_kwargs)
            page = await browser.new_page()
            print("Navigating to example.com...")
            await page.goto("http://example.com", timeout=10000)
            print(f"Page title: {await page.title()}")
            await browser.close()
            print("Success!")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(run())

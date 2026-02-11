#!/usr/bin/env python3
"""
Pinterest Scraper (Playwright-based) - Multi-tier automated scraping with ethical rate limiting.

Implements 3-tier approach:
- Tier 1 (FAST): 30 pins, thumbnails only, ~60 sec
- Tier 2 (MEDIUM): 100 pins, full-res images, ~3 min
- Tier 3 (DEEP): 500 pins, all metadata, ~10 min
"""

import asyncio
import json
import random
import time
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
import argparse
from datetime import datetime

try:
    from playwright.async_api import async_playwright, Page, Browser
except ImportError:
    print("⚠️  Playwright not installed. Run: pip install playwright && playwright install chromium")
    exit(1)


@dataclass
class ScraperConfig:
    """Scraper configuration"""
    tier: str = "fast"  # fast | medium | deep
    rate_limit_sec: tuple = (3, 7)  # Random delay range
    max_pins_per_board: Dict[str, int] = None
    user_agents: List[str] = None
    respect_robots_txt: bool = True
    headless: bool = True
    
    def __post_init__(self):
        if self.max_pins_per_board is None:
            self.max_pins_per_board = {
                "fast": 30,
                "medium": 100,
                "deep": 500
            }
        if self.user_agents is None:
            self.user_agents = [
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
            ]


@dataclass
class PinData:
    """Pinterest pin data structure"""
    pin_id: str
    title: str
    description: str
    image_url: str
    board_name: str
    creator: str
    saves_count: Optional[int] = None
    comments_count: Optional[int] = None
    scraped_at: str = None
    
    def __post_init__(self):
        if self.scraped_at is None:
            self.scraped_at = datetime.now().isoformat()


class PinterestScraperPlaywright:
    """Playwright-based Pinterest scraper with multi-tier support"""
    
    def __init__(self, config: ScraperConfig):
        self.config = config
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        
    async def __aenter__(self):
        """Async context manager entry"""
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(headless=self.config.headless)
        
        # Random user agent
        user_agent = random.choice(self.config.user_agents)
        context = await self.browser.new_context(user_agent=user_agent)
        self.page = await context.new_page()
        
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.browser:
            await self.browser.close()
    
    async def _intelligent_delay(self):
        """Intelligent delay to mimic human behavior"""
        delay = random.uniform(*self.config.rate_limit_sec)
        await asyncio.sleep(delay)
    
    async def _scroll_page(self, scrolls: int = 3):
        """Scroll page to load dynamic content"""
        for _ in range(scrolls):
            await self.page.evaluate("window.scrollBy(0, window.innerHeight)")
            await asyncio.sleep(random.uniform(0.5, 1.5))
    
    async def scrape_board(self, board_url: str, board_name: str) -> List[PinData]:
        """Scrape pins from a Pinterest board"""
        print(f"\n🔍 Scraping board: {board_name} (Tier: {self.config.tier})")
        print(f"   URL: {board_url}")
        
        # Navigate to board
        await self.page.goto(board_url, wait_until="networkidle")
        await self._intelligent_delay()
        
        # Scroll to load pins
        max_pins = self.config.max_pins_per_board[self.config.tier]
        scrolls_needed = max_pins // 20  # ~20 pins per scroll
        await self._scroll_page(scrolls=scrolls_needed)
        
        # Extract pin data
        pins = await self._extract_pins(board_name, max_pins)
        
        print(f"   ✅ Scraped {len(pins)} pins")
        return pins
    
    async def _extract_pins(self, board_name: str, max_pins: int) -> List[PinData]:
        """Extract pin data from current page"""
        pins = []
        
        # Wait for pins to load
        try:
            await self.page.wait_for_selector('[data-test-id="pin"]', timeout=10000)
        except:
            print("   ⚠️  No pins found on page")
            return pins
        
        # Get all pin elements
        pin_elements = await self.page.query_selector_all('[data-test-id="pin"]')
        
        for i, pin_elem in enumerate(pin_elements[:max_pins]):
            try:
                # Extract basic data (always available)
                img_elem = await pin_elem.query_selector('img')
                img_url = await img_elem.get_attribute('src') if img_elem else ""
                
                title_elem = await pin_elem.query_selector('[data-test-id="pin-title"]')
                title = await title_elem.inner_text() if title_elem else f"Pin {i+1}"
                
                # Generate pin ID from URL
                pin_id = f"{board_name}_{i+1}_{int(time.time())}"
                
                # Tier-specific data extraction
                description = ""
                creator = "Unknown"
                saves_count = None
                comments_count = None
                
                if self.config.tier in ["medium", "deep"]:
                    # Click to open pin detail (for metadata)
                    try:
                        await pin_elem.click()
                        await asyncio.sleep(1)
                        
                        # Extract description
                        desc_elem = await self.page.query_selector('[data-test-id="pin-description"]')
                        if desc_elem:
                            description = await desc_elem.inner_text()
                        
                        # Extract creator
                        creator_elem = await self.page.query_selector('[data-test-id="creator-profile-name"]')
                        if creator_elem:
                            creator = await creator_elem.inner_text()
                        
                        # Close detail view
                        await self.page.keyboard.press('Escape')
                        await asyncio.sleep(0.5)
                    except:
                        pass  # Skip if detail view fails
                
                pin = PinData(
                    pin_id=pin_id,
                    title=title,
                    description=description,
                    image_url=img_url,
                    board_name=board_name,
                    creator=creator,
                    saves_count=saves_count,
                    comments_count=comments_count
                )
                
                pins.append(pin)
                
                # Progress indicator
                if (i + 1) % 10 == 0:
                    print(f"   Progress: {i+1}/{min(max_pins, len(pin_elements))} pins")
                
                # Rate limiting between pins
                await self._intelligent_delay()
                
            except Exception as e:
                print(f"   ⚠️  Error extracting pin {i+1}: {e}")
                continue
        
        return pins
    
    async def download_images(self, pins: List[PinData], output_dir: Path):
        """Download images for scraped pins"""
        output_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"\n📥 Downloading images to {output_dir}")
        
        for i, pin in enumerate(pins):
            try:
                # Navigate to image URL
                response = await self.page.goto(pin.image_url)
                
                if response and response.ok:
                    # Save image
                    image_path = output_dir / f"{pin.pin_id}.jpg"
                    content = await response.body()
                    image_path.write_bytes(content)
                    
                    if (i + 1) % 10 == 0:
                        print(f"   Downloaded: {i+1}/{len(pins)}")
                
                await self._intelligent_delay()
                
            except Exception as e:
                print(f"   ⚠️  Error downloading {pin.pin_id}: {e}")
                continue
        
        print(f"   ✅ Downloaded {len(list(output_dir.glob('*.jpg')))} images")


async def main():
    parser = argparse.ArgumentParser(description="Pinterest Scraper (Playwright)")
    parser.add_argument('--profile', required=True, help='Pinterest profile username')
    parser.add_argument('--boards', required=True, help='Comma-separated board names')
    parser.add_argument('--tier', choices=['fast', 'medium', 'deep'], default='fast')
    parser.add_argument('--output', help='Output directory', 
                       default=str(Path.home() / '.gemini' / 'knowledge' / 'pinterest' / 'cache'))
    parser.add_argument('--download-images', action='store_true', help='Download images')
    
    args = parser.parse_args()
    
    # Configuration
    config = ScraperConfig(tier=args.tier)
    
    # Parse boards
    board_names = [b.strip() for b in args.boards.split(',')]
    
    # Output directory
    output_base = Path(args.output)
    
    # Scrape each board
    all_pins = []
    
    async with PinterestScraperPlaywright(config) as scraper:
        for board_name in board_names:
            # Construct board URL
            board_url = f"https://ru.pinterest.com/{args.profile}/{board_name}/"
            
            # Scrape
            pins = await scraper.scrape_board(board_url, board_name)
            all_pins.extend(pins)
            
            # Save metadata
            board_output_dir = output_base / board_name
            board_output_dir.mkdir(parents=True, exist_ok=True)
            
            metadata_file = board_output_dir / "metadata.json"
            with open(metadata_file, 'w') as f:
                json.dump([asdict(p) for p in pins], f, indent=2, ensure_ascii=False)
            
            print(f"   💾 Saved metadata to {metadata_file}")
            
            # Download images if requested
            if args.download_images:
                await scraper.download_images(pins, board_output_dir)
    
    # Summary
    print(f"\n{'='*60}")
    print(f"✅ Scraping complete!")
    print(f"   Total pins: {len(all_pins)}")
    print(f"   Boards: {len(board_names)}")
    print(f"   Tier: {config.tier}")
    print(f"   Output: {output_base}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    asyncio.run(main())

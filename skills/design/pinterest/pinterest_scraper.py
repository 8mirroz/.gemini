
import os
import sys
import hashlib
import json
import time
import requests
import click
# Assuming firecrawl is installed
try:
    from firecrawl import FirecrawlApp
except ImportError:
    print("Error: firecrawl-py not installed. Run: pip install firecrawl-py")
    sys.exit(1)

CACHE_DIR = os.path.expanduser("~/.gemini/knowledge/pinterest/cache")

def get_image_hash(url):
    return hashlib.md5(url.encode()).hexdigest()

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def download_image(url, save_path):
    if os.path.exists(save_path):
        return True # Skip
    try:
        response = requests.get(url, stream=True, timeout=10)
        if response.status_code == 200:
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            return True
    except Exception as e:
        print(f"Failed to download {url}: {e}")
    return False

@click.command()
@click.option('--profile', required=True, help='Pinterest username')
@click.option('--boards', required=True, help='Comma-separated list of boards')
@click.option('--incremental', is_flag=True, help='Only download new pins')
def scrape(profile, boards, incremental):
    api_key = os.getenv("FIRECRAWL_API_KEY")
    if not api_key:
        print("Error: FIRECRAWL_API_KEY environment variable not set.")
        # Fallback instructions for user
        print("Please export FIRECRAWL_API_KEY='fc-...'")
        sys.exit(1)

    app = FirecrawlApp(api_key=api_key)
    
    board_list = [b.strip() for b in boards.split(",")]
    
    for board in board_list:
        print(f"🔍 Scraping board: {board}...")
        url = f"https://www.pinterest.com/{profile}/{board}/"
        board_dir = os.path.join(CACHE_DIR, board)
        ensure_dir(board_dir)

        try:
            # Using scrape for single page, might need crawl for depth
            # But boards often load infinitely. Let's try basic scrape first.
            crawl_result = app.scrape_url(url, params={'formats': ['html']})
            if not crawl_result or 'html' not in crawl_result:
                print(f"⚠️ Failed to scrape {url}")
                continue
            
            # Basic parsing logic (simplified for example)
            # In production, use BeautifulSoup or specialized Firecrawl extract modes
            html_content = crawl_result['html']
            
            # Simple regex to find image URLs capable of high-res
            import re
            img_urls = re.findall(r'src="(https://i.pinimg.com/[^"]+)"', html_content)
            
            # Filter for meaningful images (skip tiny avatars etc if possible)
            # Pinterest usually serves originals as /originals/ or /736x/
            high_res_urls = [u for u in img_urls if '/originals/' in u or '/736x/' in u]
            
            print(f"Found {len(high_res_urls)} potential images.")
            
            count = 0
            for img_url in set(high_res_urls):
                img_hash = get_image_hash(img_url)
                ext = img_url.split('.')[-1]
                if len(ext) > 4: ext = "jpg"
                filename = f"{img_hash}.{ext}"
                save_path = os.path.join(board_dir, filename)
                
                if download_image(img_url, save_path):
                    count += 1
                    if count % 5 == 0: print(f"Downloaded {count} images...")
                
                time.sleep(0.5) # Rate limit for downloads

            print(f"✅ Board {board} complete. {count} images saved.")

        except Exception as e:
            print(f"❌ Error scraping {board}: {e}")

if __name__ == '__main__':
    scrape()

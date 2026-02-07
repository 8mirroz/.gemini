import asyncio
import sys
import os

# Add root to sys.path to import design.adaptive_system
sys.path.append("/Users/user/.gemini")

from design.adaptive_system import AdaptiveDesignSystem

async def run_verification():
    ds = AdaptiveDesignSystem()
    
    print("--- Verifying Multi-Style Generation ---")
    styles = ["bento", "neo-brutalism", "claymorphism", "spatial-glass"]
    for style in styles:
        print(f"Testing Style: {style}")
        output = await ds.generate(
            product_type="dashboard",
            style=style,
            platforms=["web"]
        )
        print(f"Colors for {style}: {list(output.tokens.colors.keys())}")
        if style == "spatial-glass":
            print(f"Depth for {style}: {output.tokens.depth}")
        print("-" * 20)

    print("\n--- Verifying Multi-Platform Adaptation ---")
    platforms = ["web", "mobile", "vision-pro", "blockchain"]
    output_platforms = await ds.generate(
        product_type="wallet",
        style="glassmorphism",
        platforms=platforms
    )
    
    for p in platforms:
        data = output_platforms.platforms.get(p)
        print(f"Platform: {p}")
        print(f"Data: {data.get('framework') or data.get('platform')}")
        if p == "blockchain":
            print(f"States: {data.get('states')}")
        print("-" * 20)

    print("\n--- Verifying Component Extraction ---")
    print(f"Fetched {len(output_platforms.components)} component specs.")
    sources = set(c.source for c in output_platforms.components)
    print(f"Sources: {sources}")

if __name__ == "__main__":
    asyncio.run(run_verification())

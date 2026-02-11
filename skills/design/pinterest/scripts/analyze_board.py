#!/usr/bin/env python3
"""
Pinterest Board Analyzer - Computer Vision анализ изображений для извлечения design tokens.

Использует CV техники для анализа цветов, layouts, typography из Pinterest boards.
"""

import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import argparse

try:
    from PIL import Image
    import numpy as np
    from sklearn.cluster import KMeans
    from colorthief import ColorThief
except ImportError:
    print("⚠️  Требуются дополнительные зависимости. Установите:")
    print("pip install Pillow numpy scikit-learn colorthief")
    sys.exit(1)


@dataclass
class ColorPalette:
    """Represents an extracted color palette"""
    hex_colors: List[str]
    hsl_colors: List[tuple]
    dominant_color: str
    scheme_type: str  # monochromatic, complementary, triadic, etc.
    contrast_ratio: float
    wcag_compliant: bool


@dataclass
class DesignTokens:
    """Design tokens extracted from analysis"""
    colors: ColorPalette
    image_source: str
    board_name: str
    analysis_metadata: Dict[str, Any]


class PinterestBoardAnalyzer:
    """Анализ Pinterest досок с Computer Vision"""
    
    def __init__(self, board_path: Path, output_path: Path):
        self.board_path = Path(board_path)
        self.output_path = Path(output_path)
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.webp'}
        
    def rgb_to_hex(self, rgb: tuple) -> str:
        """Convert RGB tuple to hex string"""
        return '#{:02x}{:02x}{:02x}'.format(rgb[0], rgb[1], rgb[2])
    
    def rgb_to_hsl(self, rgb: tuple) -> tuple:
        """Convert RGB to HSL"""
        r, g, b = [x/255.0 for x in rgb]
        max_c = max(r, g, b)
        min_c = min(r, g, b)
        l = (max_c + min_c) / 2
        
        if max_c == min_c:
            h = s = 0
        else:
            d = max_c - min_c
            s = d / (2 - max_c - min_c) if l > 0.5 else d / (max_c + min_c)
            
            if max_c == r:
                h = (g - b) / d + (6 if g < b else 0)
            elif max_c == g:
                h = (b - r) / d + 2
            else:
                h = (r - g) / d + 4
            h /= 6
        
        return (int(h * 360), int(s * 100), int(l * 100))
    
    def calculate_contrast_ratio(self, rgb1: tuple, rgb2: tuple) -> float:
        """Calculate WCAG contrast ratio between two colors"""
        def relative_luminance(rgb):
            r, g, b = [x/255.0 for x in rgb]
            r = r/12.92 if r <= 0.03928 else ((r+0.055)/1.055)**2.4
            g = g/12.92 if g <= 0.03928 else ((g+0.055)/1.055)**2.4
            b = b/12.92 if b <= 0.03928 else ((b+0.055)/1.055)**2.4
            return 0.2126 * r + 0.7152 * g + 0.0722 * b
        
        l1 = relative_luminance(rgb1)
        l2 = relative_luminance(rgb2)
        lighter = max(l1, l2)
        darker = min(l1, l2)
        return (lighter + 0.05) / (darker + 0.05)
    
    def determine_color_scheme(self, colors: List[tuple]) -> str:
        """Determine color scheme type from palette"""
        if len(colors) < 2:
            return "single_color"
        
        hsl_colors = [self.rgb_to_hsl(c) for c in colors]
        hues = [h[0] for h in hsl_colors]
        saturations = [h[1] for h in hsl_colors]
        
        hue_diff = max(hues) - min(hues)
        sat_variance = np.std(saturations)
        
        # Simple heuristics
        if hue_diff < 30:
            return "monochromatic"
        elif 150 < hue_diff < 210:
            return "complementary"
        elif sat_variance < 10:
            return "achromatic"
        elif len(colors) >= 3:
            return "triadic" if hue_diff > 100 else "analogous"
        else:
            return "custom"
    
    def extract_colors_from_image(self, image_path: Path, n_colors: int = 5) -> ColorPalette:
        """Extract dominant colors using K-means clustering"""
        try:
            # Load image
            img = Image.open(image_path).convert('RGB')
            img = img.resize((150, 150))  # Resize for faster processing
            
            # Convert to numpy array
            img_array = np.array(img)
            pixels = img_array.reshape(-1, 3)
            
            # K-means clustering
            kmeans = KMeans(n_clusters=n_colors, random_state=42, n_init=10)
            kmeans.fit(pixels)
            colors = kmeans.cluster_centers_.astype(int)
            
            # Convert to hex and HSL
            hex_colors = [self.rgb_to_hex(tuple(c)) for c in colors]
            hsl_colors = [self.rgb_to_hsl(tuple(c)) for c in colors]
            
            # Dominant color (first cluster center)
            dominant = self.rgb_to_hex(tuple(colors[0]))
            
            # Determine scheme
            scheme = self.determine_color_scheme([tuple(c) for c in colors])
            
            # Calculate contrast (dominant vs lightest color)
            lightest_idx = max(range(len(colors)), key=lambda i: hsl_colors[i][2])
            contrast = self.calculate_contrast_ratio(tuple(colors[0]), tuple(colors[lightest_idx]))
            wcag = contrast >= 4.5  # WCAG AA for normal text
            
            return ColorPalette(
                hex_colors=hex_colors,
                hsl_colors=hsl_colors,
                dominant_color=dominant,
                scheme_type=scheme,
                contrast_ratio=round(contrast, 2),
                wcag_compliant=wcag
            )
            
        except Exception as e:
            print(f"❌ Error analyzing {image_path.name}: {e}")
            return None
    
    def analyze_board(self, incremental: bool = False) -> List[DesignTokens]:
        """Analyze all images in board directory"""
        if not self.board_path.exists():
            print(f"❌ Board path not found: {self.board_path}")
            return []
        
        # Get all images
        images = [
            f for f in self.board_path.iterdir() 
            if f.suffix.lower() in self.supported_formats
        ]
        
        if not images:
            print(f"⚠️  No images found in {self.board_path}")
            return []
        
        print(f"🔍 Analyzing {len(images)} images from {self.board_path.name}...")
        
        tokens_list = []
        for i, img_path in enumerate(images, 1):
            print(f"  [{i}/{len(images)}] {img_path.name}...", end=' ')
            
            palette = self.extract_colors_from_image(img_path)
            if palette:
                tokens = DesignTokens(
                    colors=palette,
                    image_source=img_path.name,
                    board_name=self.board_path.name,
                    analysis_metadata={
                        "n_colors": len(palette.hex_colors),
                        "timestamp": pd.Timestamp.now().isoformat() if 'pd' in dir() else "unknown"
                    }
                )
                tokens_list.append(tokens)
                print(f"✓ {palette.dominant_color} ({palette.scheme_type})")
            else:
                print("✗ Failed")
        
        return tokens_list
    
    def save_results(self, tokens_list: List[DesignTokens]):
        """Save analysis results to JSON"""
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Convert to dict
        data = {
            "board_name": self.board_path.name,
            "total_images": len(tokens_list),
            "tokens": [asdict(t) for t in tokens_list],
            "summary": self._generate_summary(tokens_list)
        }
        
        with open(self.output_path, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"\n✅ Results saved to {self.output_path}")
        print(f"📊 Summary: {data['summary']}")
    
    def _generate_summary(self, tokens_list: List[DesignTokens]) -> Dict[str, Any]:
        """Generate summary statistics"""
        if not tokens_list:
            return {}
        
        all_hex = []
        all_schemes = []
        wcag_count = 0
        
        for token in tokens_list:
            all_hex.extend(token.colors.hex_colors)
            all_schemes.append(token.colors.scheme_type)
            if token.colors.wcag_compliant:
                wcag_count += 1
        
        # Most common colors (approximate by hex)
        from collections import Counter
        common_colors = Counter(all_hex).most_common(10)
        common_schemes = Counter(all_schemes).most_common()
        
        return {
            "total_unique_colors": len(set(all_hex)),
            "most_common_colors": [{"color": c, "count": cnt} for c, cnt in common_colors],
            "color_schemes": dict(common_schemes),
            "wcag_compliant_percentage": round(wcag_count / len(tokens_list) * 100, 1)
        }


def main():
    parser = argparse.ArgumentParser(description="Analyze Pinterest board images for design tokens")
    parser.add_argument('--board', required=True, help='Board name (subdirectory in pinterest cache)')
    parser.add_argument('--output', help='Output JSON file path (optional)')
    parser.add_argument('--incremental', action='store_true', help='Analyze only new images')
    parser.add_argument('--n-colors', type=int, default=5, help='Number of colors to extract per image')
    
    args = parser.parse_args()
    
    # Paths
    cache_base = Path.home() / '.gemini' / 'knowledge' / 'pinterest' / 'cache'
    analysis_base = Path.home() / '.gemini' / 'knowledge' / 'pinterest' / 'analysis'
    
    board_path = cache_base / args.board
    output_path = Path(args.output) if args.output else (analysis_base / f"{args.board}.json")
    
    # Run analysis
    analyzer = PinterestBoardAnalyzer(board_path, output_path)
    tokens = analyzer.analyze_board(incremental=args.incremental)
    
    if tokens:
        analyzer.save_results(tokens)
    else:
        print("❌ No tokens extracted")
        sys.exit(1)


if __name__ == "__main__":
    main()

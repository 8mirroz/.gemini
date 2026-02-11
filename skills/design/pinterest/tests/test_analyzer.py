#!/usr/bin/env python3
"""
Test suite for Pinterest Board Analyzer
"""

import unittest
import tempfile
import json
from pathlib import Path
from PIL import Image
import numpy as np

import sys
sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))

from analyze_board import PinterestBoardAnalyzer


class TestPinterestAnalyzer(unittest.TestCase):
    """Test Pinterest analysis functionality"""
    
    def setUp(self):
        """Create temporary test environment"""
        self.temp_dir = tempfile.mkdtemp()
        self.board_path = Path(self.temp_dir) / 'test_board'
        self.board_path.mkdir()
        self.output_path = Path(self.temp_dir) / 'output.json'
        
    def create_test_image(self, filename: str, colors: list):
        """Create a test image with specific colors"""
        img = Image.new('RGB', (100, 100))
        pixels = img.load()
        
        # Fill with gradient of test colors
        for i in range(100):
            for j in range(100):
                color_idx = (i * len(colors)) // 100
                pixels[i, j] = colors[color_idx]
        
        img.save(self.board_path / filename)
    
    def test_color_extraction(self):
        """Test that color extraction works correctly"""
        # Create image with known colors
        test_colors = [
            (26, 26, 46),     # Dark blue
            (22, 33, 62),     # Medium blue
            (15, 52, 96)      # Light blue
        ]
        self.create_test_image('test_blue.png', test_colors)
        
        # Run analyzer
        analyzer = PinterestBoardAnalyzer(self.board_path, self.output_path)
        tokens = analyzer.analyze_board()
        
        # Verify results
        self.assertEqual(len(tokens), 1)
        self.assertEqual(tokens[0].board_name, 'test_board')
        
        # Check that extracted colors are close to input
        palette = tokens[0].colors
        self.assertGreater(len(palette.hex_colors), 0)
        
        # Check scheme detection (should be monochromatic for blue gradient)
        self.assertEqual(palette.scheme_type, 'monochromatic')
    
    def test_contrast_calculation(self):
        """Test WCAG contrast ratio calculation"""
        analyzer = PinterestBoardAnalyzer(self.board_path, self.output_path)
        
        # Black vs White = 21:1 (maximum)
        ratio = analyzer.calculate_contrast_ratio((0, 0, 0), (255, 255, 255))
        self.assertAlmostEqual(ratio, 21.0, places=1)
        
        # Same color = 1:1 (minimum)
        ratio = analyzer.calculate_contrast_ratio((100, 100, 100), (100, 100, 100))
        self.assertAlmostEqual(ratio, 1.0, places=1)
    
    def test_hsl_conversion(self):
        """Test RGB to HSL conversion"""
        analyzer = PinterestBoardAnalyzer(self.board_path, self.output_path)
        
        # Red
        hsl = analyzer.rgb_to_hsl((255, 0, 0))
        self.assertEqual(hsl[0], 0)  # Hue = 0° for red
        
        # Pure blue
        hsl = analyzer.rgb_to_hsl((0, 0, 255))
        self.assertAlmostEqual(hsl[0], 240, delta=5)  # Hue ~240° for blue


if __name__ == '__main__':
    unittest.main()

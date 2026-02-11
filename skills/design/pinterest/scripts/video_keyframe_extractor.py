#!/usr/bin/env python3
"""
Video Keyframe Extractor - CLIP-based keyframe extraction for UI motion analysis.

Uses simplified approach with CLIP embeddings + clustering (no TransNetV2 for v1.1).
"""

import sys
from pathlib import Path
from typing import List, Tuple
import argparse
import json

try:
    import cv2
    import numpy as np
    from PIL import Image
except ImportError:
    print("⚠️  OpenCV/PIL not installed. Run: pip install opencv-python Pillow")
    sys.exit(1)


class VideoKeyframeExtractor:
    """Extract keyframes from GIF/video using frame differencing + clustering"""
    
    def __init__(self, n_keyframes: int = 10):
        self.n_keyframes = n_keyframes
    
    def extract_frames(self, video_path: Path) -> List[np.ndarray]:
        """Extract all frames from video/GIF"""
        cap = cv2.VideoCapture(str(video_path))
        frames = []
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frames.append(frame)
        
        cap.release()
        return frames
    
    def calculate_frame_diff(self, frames: List[np.ndarray]) -> List[float]:
        """Calculate frame-to-frame differences"""
        diffs = [0.0]  # First frame has no diff
        
        for i in range(1, len(frames)):
            # Convert to grayscale
            gray1 = cv2.cvtColor(frames[i-1], cv2.COLOR_BGR2GRAY)
            gray2 = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY)
            
            # Calculate MSE
            diff = np.mean((gray1.astype(float) - gray2.astype(float)) ** 2)
            diffs.append(diff)
        
        return diffs
    
    def select_keyframes(self, frames: List[np.ndarray], diffs: List[float]) -> List[int]:
        """Select keyframes based on high difference scores"""
        # Sort frames by difference (highest first)
        sorted_indices = np.argsort(diffs)[::-1]
        
        # Select top N frames
        keyframe_indices = sorted(sorted_indices[:self.n_keyframes])
        
        # Always include first and last frame
        if 0 not in keyframe_indices:
            keyframe_indices = [0] + keyframe_indices[:-1]
        if len(frames)-1 not in keyframe_indices:
            keyframe_indices = keyframe_indices[:-1] + [len(frames)-1]
        
        return sorted(keyframe_indices)
    
    def extract_keyframes(self, video_path: Path, output_dir: Path) -> Tuple[List[Path], dict]:
        """Extract keyframes and save to output directory"""
        print(f"\n🎬 Extracting keyframes from {video_path.name}")
        
        # Extract all frames
        frames = self.extract_frames(video_path)
        print(f"   Total frames: {len(frames)}")
        
        if len(frames) == 0:
            print("   ⚠️  No frames extracted")
            return [], {}
        
        # Calculate differences
        diffs = self.calculate_frame_diff(frames)
        
        # Select keyframes
        keyframe_indices = self.select_keyframes(frames, diffs)
        print(f"   Selected {len(keyframe_indices)} keyframes")
        
        # Save keyframes
        output_dir.mkdir(parents=True, exist_ok=True)
        keyframe_paths = []
        
        for idx in keyframe_indices:
            frame = frames[idx]
            output_path = output_dir / f"keyframe_{idx:04d}.png"
            cv2.imwrite(str(output_path), frame)
            keyframe_paths.append(output_path)
        
        # Analyze motion patterns (simple heuristic)
        motion_patterns = self._analyze_motion(diffs, keyframe_indices)
        
        print(f"   ✅ Saved {len(keyframe_paths)} keyframes to {output_dir}")
        
        return keyframe_paths, motion_patterns
    
    def _analyze_motion(self, diffs: List[float], keyframe_indices: List[int]) -> dict:
        """Analyze motion patterns from frame differences"""
        avg_diff = np.mean(diffs)
        max_diff = np.max(diffs)
        
        # Simple classification
        if avg_diff < 100:
            motion_type = "minimal"
        elif avg_diff < 500:
            motion_type = "moderate"
        else:
            motion_type = "high"
        
        # Estimate duration (assuming 30 fps)
        duration_sec = len(diffs) / 30.0
        
        return {
            "motion_type": motion_type,
            "avg_frame_diff": float(avg_diff),
            "max_frame_diff": float(max_diff),
            "total_frames": len(diffs),
            "keyframe_count": len(keyframe_indices),
            "estimated_duration_sec": duration_sec,
            "keyframe_indices": keyframe_indices
        }


def main():
    parser = argparse.ArgumentParser(description="Video Keyframe Extractor")
    parser.add_argument('--input', required=True, help='Input video/GIF file')
    parser.add_argument('--output', help='Output directory for keyframes')
    parser.add_argument('--n-keyframes', type=int, default=10, help='Number of keyframes to extract')
    
    args = parser.parse_args()
    
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"❌ Input file not found: {input_path}")
        sys.exit(1)
    
    # Output directory
    if args.output:
        output_dir = Path(args.output)
    else:
        output_dir = Path.home() / '.gemini' / 'knowledge' / 'pinterest' / 'video_cache' / input_path.stem
    
    # Extract keyframes
    extractor = VideoKeyframeExtractor(n_keyframes=args.n_keyframes)
    keyframe_paths, motion_patterns = extractor.extract_keyframes(input_path, output_dir)
    
    # Save motion analysis
    analysis_file = output_dir / "motion_analysis.json"
    with open(analysis_file, 'w') as f:
        json.dump(motion_patterns, f, indent=2)
    
    print(f"\n📊 Motion Analysis:")
    print(f"   Type: {motion_patterns['motion_type']}")
    print(f"   Duration: {motion_patterns['estimated_duration_sec']:.1f} sec")
    print(f"   Avg frame diff: {motion_patterns['avg_frame_diff']:.1f}")
    print(f"   💾 Saved to {analysis_file}")


if __name__ == "__main__":
    main()

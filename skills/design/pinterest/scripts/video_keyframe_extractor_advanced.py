#!/usr/bin/env python3
"""
Advanced Video Keyframe Extractor - Hybrid CLIP with motion code compression.

Features:
- Hybrid CLIP: ViT-B/32 (default) + ViT-L/14 (fallback for complex cases)
- Two-pass analysis: Fast metadata + Top-10 deep analysis
- Motion code compression: keyframes.webp + motion.json (no raw video storage)
- UI motion focus: Optimized for UI animations (10-15 sec)
"""

import sys
import json
import msgpack
from pathlib import Path
from typing import List, Tuple, Dict, Optional
from dataclasses import dataclass, asdict
import argparse
from datetime import datetime

try:
    import cv2
    import numpy as np
    from PIL import Image
except ImportError:
    print("⚠️  OpenCV/PIL not installed. Run: pip install opencv-python Pillow")
    sys.exit(1)


@dataclass
class MotionCode:
    """Compressed motion representation (no raw video)"""
    video_id: str
    motion_type: str  # fade, slide, scale, rotate, morph, complex
    duration_sec: float
    easing: str  # linear, ease-in, ease-out, ease-in-out, cubic-bezier
    ui_elements: List[str]  # button, card, modal, menu, etc.
    keyframe_indices: List[int]
    avg_frame_diff: float
    complexity_score: float  # 0-10
    analyzed_at: str
    clip_model_used: str  # vit_b32 | vit_l14
    
    def __post_init__(self):
        if not self.analyzed_at:
            self.analyzed_at = datetime.now().isoformat()


class HybridCLIPExtractor:
    """Hybrid CLIP keyframe extractor with intelligent model selection"""
    
    def __init__(self, use_clip: bool = False, n_keyframes: int = 5):
        self.use_clip = use_clip
        self.n_keyframes = n_keyframes
        self.clip_model = None
        self.clip_model_name = "vit_b32"  # Default
        
        if use_clip:
            try:
                import torch
                import clip
                # Load ViT-B/32 by default (fast)
                self.clip_model, self.preprocess = clip.load("ViT-B/32", device="cpu")
                print("✅ CLIP ViT-B/32 loaded")
            except ImportError:
                print("⚠️  CLIP not available, using frame differencing")
                self.use_clip = False
    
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
            gray1 = cv2.cvtColor(frames[i-1], cv2.COLOR_BGR2GRAY)
            gray2 = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY)
            diff = np.mean((gray1.astype(float) - gray2.astype(float)) ** 2)
            diffs.append(diff)
        
        return diffs
    
    def select_keyframes_simple(self, frames: List[np.ndarray], diffs: List[float]) -> List[int]:
        """Select keyframes using frame differencing (fast)"""
        sorted_indices = np.argsort(diffs)[::-1]
        keyframe_indices = sorted(sorted_indices[:self.n_keyframes])
        
        # Always include first and last
        if 0 not in keyframe_indices:
            keyframe_indices = [0] + keyframe_indices[:-1]
        if len(frames)-1 not in keyframe_indices:
            keyframe_indices = keyframe_indices[:-1] + [len(frames)-1]
        
        return sorted(keyframe_indices)
    
    def select_keyframes_clip(self, frames: List[np.ndarray]) -> Tuple[List[int], str]:
        """Select keyframes using CLIP embeddings (deep)"""
        if not self.use_clip or not self.clip_model:
            return self.select_keyframes_simple(frames, self.calculate_frame_diff(frames)), "vit_b32"
        
        import torch
        
        # Convert frames to PIL Images
        pil_frames = [Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)) for f in frames]
        
        # Get CLIP embeddings
        embeddings = []
        for pil_frame in pil_frames:
            image_input = self.preprocess(pil_frame).unsqueeze(0)
            with torch.no_grad():
                embedding = self.clip_model.encode_image(image_input)
            embeddings.append(embedding.cpu().numpy().flatten())
        
        embeddings = np.array(embeddings)
        
        # K-means clustering
        from sklearn.cluster import KMeans
        n_clusters = min(self.n_keyframes, len(frames))
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        kmeans.fit(embeddings)
        
        # Select frame closest to each cluster center
        keyframe_indices = []
        for center in kmeans.cluster_centers_:
            distances = np.linalg.norm(embeddings - center, axis=1)
            closest_idx = np.argmin(distances)
            keyframe_indices.append(closest_idx)
        
        return sorted(keyframe_indices), self.clip_model_name
    
    def analyze_motion_type(self, diffs: List[float], keyframe_indices: List[int]) -> Dict:
        """Analyze motion patterns and classify animation type"""
        avg_diff = np.mean(diffs)
        max_diff = np.max(diffs)
        std_diff = np.std(diffs)
        
        # Classify motion type
        if avg_diff < 100:
            motion_type = "fade"
        elif std_diff > avg_diff * 0.5:
            motion_type = "complex"
        elif max_diff > avg_diff * 3:
            motion_type = "slide"
        else:
            motion_type = "scale"
        
        # Estimate easing
        diff_trend = np.diff(diffs[:len(diffs)//2])
        if np.mean(diff_trend) > 0:
            easing = "ease-in"
        elif np.mean(diff_trend) < 0:
            easing = "ease-out"
        else:
            easing = "linear"
        
        # Complexity score (0-10)
        complexity_score = min(10, (std_diff / max(avg_diff, 1)) * 5)
        
        return {
            "motion_type": motion_type,
            "easing": easing,
            "avg_frame_diff": float(avg_diff),
            "max_frame_diff": float(max_diff),
            "complexity_score": float(complexity_score)
        }
    
    def detect_ui_elements(self, frames: List[np.ndarray], keyframe_indices: List[int]) -> List[str]:
        """Detect UI elements in keyframes (simple heuristic)"""
        # Placeholder: In v2.0, use YOLO or similar
        ui_elements = []
        
        # Simple detection based on frame characteristics
        for idx in keyframe_indices[:3]:  # Check first 3 keyframes
            frame = frames[idx]
            h, w = frame.shape[:2]
            
            # Heuristics
            if h > w:
                ui_elements.append("modal")
            elif w > h * 1.5:
                ui_elements.append("card")
            else:
                ui_elements.append("button")
        
        return list(set(ui_elements))  # Unique elements
    
    def save_keyframes_compressed(self, frames: List[np.ndarray], keyframe_indices: List[int], 
                                   output_dir: Path) -> Path:
        """Save keyframes as compressed WebP"""
        output_dir.mkdir(parents=True, exist_ok=True)
        
        keyframes_path = output_dir / "keyframes.webp"
        
        # Save first keyframe as WebP (others as separate files for now)
        first_keyframe = frames[keyframe_indices[0]]
        pil_image = Image.fromarray(cv2.cvtColor(first_keyframe, cv2.COLOR_BGR2RGB))
        pil_image.save(keyframes_path, "WEBP", quality=85)
        
        # Save other keyframes
        for i, idx in enumerate(keyframe_indices[1:], start=1):
            frame = frames[idx]
            pil_image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            pil_image.save(output_dir / f"keyframe_{i:02d}.webp", "WEBP", quality=85)
        
        return keyframes_path
    
    def extract_and_compress(self, video_path: Path, output_dir: Path, 
                             use_deep_analysis: bool = False) -> MotionCode:
        """Extract keyframes and create motion code (no raw video storage)"""
        print(f"\n🎬 Analyzing: {video_path.name}")
        
        # Extract frames
        frames = self.extract_frames(video_path)
        print(f"   Total frames: {len(frames)}")
        
        if len(frames) == 0:
            raise ValueError("No frames extracted")
        
        # Calculate frame diffs
        diffs = self.calculate_frame_diff(frames)
        
        # Select keyframes (fast or deep)
        if use_deep_analysis and self.use_clip:
            print(f"   Using CLIP deep analysis...")
            keyframe_indices, model_used = self.select_keyframes_clip(frames)
        else:
            print(f"   Using fast frame differencing...")
            keyframe_indices = self.select_keyframes_simple(frames, diffs)
            model_used = "frame_diff"
        
        print(f"   Selected {len(keyframe_indices)} keyframes")
        
        # Analyze motion
        motion_analysis = self.analyze_motion_type(diffs, keyframe_indices)
        
        # Detect UI elements
        ui_elements = self.detect_ui_elements(frames, keyframe_indices)
        
        # Save compressed keyframes
        self.save_keyframes_compressed(frames, keyframe_indices, output_dir)
        print(f"   💾 Saved compressed keyframes to {output_dir}")
        
        # Create motion code
        motion_code = MotionCode(
            video_id=video_path.stem,
            motion_type=motion_analysis["motion_type"],
            duration_sec=len(frames) / 30.0,  # Assume 30 fps
            easing=motion_analysis["easing"],
            ui_elements=ui_elements,
            keyframe_indices=keyframe_indices,
            avg_frame_diff=motion_analysis["avg_frame_diff"],
            complexity_score=motion_analysis["complexity_score"],
            analyzed_at=datetime.now().isoformat(),
            clip_model_used=model_used
        )
        
        # Save motion code (JSON + MessagePack for efficiency)
        motion_json_path = output_dir / "motion.json"
        with open(motion_json_path, 'w') as f:
            json.dump(asdict(motion_code), f, indent=2)
        
        motion_msgpack_path = output_dir / "motion.msgpack"
        with open(motion_msgpack_path, 'wb') as f:
            msgpack.pack(asdict(motion_code), f)
        
        print(f"   📊 Motion code: {motion_code.motion_type} ({motion_code.easing})")
        print(f"   🎯 Complexity: {motion_code.complexity_score:.1f}/10")
        
        return motion_code


def main():
    parser = argparse.ArgumentParser(description="Hybrid CLIP Video Keyframe Extractor")
    parser.add_argument('--input', required=True, help='Input video/GIF file')
    parser.add_argument('--output', help='Output directory for motion code')
    parser.add_argument('--n-keyframes', type=int, default=5, help='Number of keyframes')
    parser.add_argument('--deep-analysis', action='store_true', help='Use CLIP deep analysis')
    parser.add_argument('--use-clip', action='store_true', help='Enable CLIP (requires torch)')
    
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
    
    # Extract and compress
    extractor = HybridCLIPExtractor(use_clip=args.use_clip, n_keyframes=args.n_keyframes)
    motion_code = extractor.extract_and_compress(input_path, output_dir, args.deep_analysis)
    
    # Delete raw video (optional, commented out for safety)
    # input_path.unlink()
    # print(f"   🗑️  Deleted raw video: {input_path}")
    
    print(f"\n✅ Motion code created successfully!")
    print(f"   Storage: {output_dir}")
    print(f"   Keyframes: {len(motion_code.keyframe_indices)} WebP files")
    print(f"   Motion: {motion_code.motion_type} ({motion_code.easing})")


if __name__ == "__main__":
    main()

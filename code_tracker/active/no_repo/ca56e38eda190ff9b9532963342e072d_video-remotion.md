ü---
name: Video Intelligence (Remotion)
description: AI-generated video content using React and Remotion
---

# Video Intelligence Skill

## Overview
Generate personalized product videos programmatically using Remotion and AI.

## Core Concept
Remotion allows creating videos using React components. AI agents can generate video scripts and translate them into Remotion code.

## Installation
```bash
npm install remotion @remotion/cli
```

## Basic Video Template
```tsx
// ProductVideo.tsx
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from 'remotion';

export const ProductVideo: React.FC<{ productName: string }> = ({ productName }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  
  const opacity = Math.min(1, frame / (fps * 0.5)); // Fade in
  
  return (
    <AbsoluteFill style={{ backgroundColor: '#000', justifyContent: 'center', alignItems: 'center' }}>
      <h1 style={{ color: '#fff', opacity, fontSize: 80 }}>
        {productName}
      </h1>
    </AbsoluteFill>
  );
};
```

## AI-Driven Generation Workflow
```python
# Using Perplexity to generate video script
async def generate_product_video(product_name: str, features: list):
    # Step 1: Generate script via Perplexity
    script = await perplexity.query(
        f"Create a 15-second video script for {product_name} highlighting: {features}"
    )
    
    # Step 2: Convert script to Remotion code
    remotion_code = await qwen3_coder.generate(
        f"Convert this script to Remotion React component: {script}"
    )
    
    # Step 3: Render video
    # remotion render src/index.ts ProductVideo out/video.mp4
    return remotion_code
```

## Use Cases
- **Product Demos:** Auto-generate demos for each product in catalog
- **Personalized Greetings:** Insert user's name and preferences
- **A/B Testing:** Create multiple video variants programmatically

## Performance
- **Render Time:** ~5-10 seconds for 15-second video (server-side)
- **File Size:** 2-5MB (optimized MP4)

## Integration with TMA
```typescript
// Display generated video in Mini App
<video 
  src={`https://cdn.yourapp.com/videos/${productId}.mp4`}
  autoPlay 
  muted 
  playsInline
/>
```

## Resources
- [Remotion Docs](https://remotion.dev/)
- [Remotion AI Skill (2026)](https://remotion.dev/ai-skill)
ü*cascade082=file:///Users/user/.gemini/skills/fullstack/video-remotion.md
---
name: AR Visualizer
description: Augmented Reality integration for Telegram Mini Apps
---

# AR Visualizer Skill

## Overview
Bridge the gap between digital and physical using AR in e-commerce.

## Standard Architecture
1. **WebXR / AR.js:** Primary libraries for browser-based AR.
2. **Model Viewer:** Google's component for 3D/AR.

## AR Component (React)
```tsx
import "@google/model-viewer";

export const ARProduct: React.FC<{ src: string; iosSrc?: string }> = ({ src, iosSrc }) => {
  return (
    <model-viewer
      src={src}
      ios-src={iosSrc}
      ar
      ar-modes="webxr scene-viewer quick-look"
      camera-controls
      poster="poster.webp"
      shadow-intensity="1"
      auto-rotate
      style={{ width: '100%', height: '400px' }}
    >
      <button slot="ar-button" style={arButtonStyle}>
        👋 View in your space
      </button>
    </model-viewer>
  );
};
```

## Integration Flow
1. **Asset Optimization:** Convert models to `.glb` (Android) and `.usdz` (iOS).
2. **Trigger:** User clicks "Try on" button in Product Card.
3. **Tracking:** Use Haptic Feedback when AR session starts.

## Use Cases
- **Furniture:** Visualize how a sofa fits in a room.
- **Accessories:** Virtual try-on for glasses/watches.
- **Art:** Preview paintings on a wall.

## Resources
- [Model Viewer](https://modelviewer.dev/)
- [AR.js](https://ar-js-org.github.io/AR.js-Docs/)

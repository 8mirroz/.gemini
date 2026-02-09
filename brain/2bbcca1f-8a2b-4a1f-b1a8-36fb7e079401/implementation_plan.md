# Refining Configurator UI v4.1

The goal is to consolidate the density, color selection, and logo upload into a single row, decouple the printing area selection, and ensure consistent visual feedback for selected options.

## Proposed Changes

### UI Layout refactoring

#### [MODIFY] [App.tsx](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/Conf/copy-of-safety-vest-configurator---pro/App.tsx)
- Consolidate **Density**, **Color**, and **Logo Upload** into a single horizontal row.
- Move **Application** (Chest/Back selection) to its own row below.
- Unify the visual style of selected **Density** buttons to match the **Size** buttons (white background, black text).
- Add a consistent "selected" effect (scale, shadow) to all interactive choices.

## Verification Plan

### Automated Tests
- Navigate to `http://localhost:3000` via Playwright.
- Verify the layout structure and button styles.
- Take a snapshot to check the UI components.

### Manual Verification
- Check if density and color selection are indeed in one row.
- Verify that clicking different printing areas changes the price correctly (+130 per area).
- Verify the logo upload modal appears.

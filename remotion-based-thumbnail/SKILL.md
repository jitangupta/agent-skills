---
name: remotion-based-thumbnail
description: Build editable YouTube thumbnails with Remotion Still using raw components, JSX/CSS layout, props JSON, reusable templates, and final PNG/JPG export. Use when Codex needs to compose a thumbnail from backgrounds, enhanced user assets, face cutouts, logos, screenshots, terminal panels, text overlays, or other components; make thumbnails easier to edit; avoid AI-generated-looking text, UI, and logos; create Remotion Still projects; render 1280x720 still images; or implement a thumbnail production engine after strategy work from the youtube-thumbnail skill.
---

# Remotion-Based Thumbnail

## Overview

Use Remotion Still as the editable composition layer for YouTube thumbnails. Generate or enhance raw assets separately, then compose the final thumbnail with React, CSS, and props so text, layout, logos, and UI remain crisp and easy to change.

This skill is the production engine. For Jitan Gupta's channel strategy, hooks, values alignment, and CTR concepting, use `$youtube-thumbnail` first when available.

## First Move

Read:
- `references/remotion-still-workflow.md`
- `references/component-rules.md`

Use the starter template in `assets/remotion-thumbnail-template/` when creating a new project or when the repo has no existing Remotion thumbnail setup.

## Workflow

1. Confirm the approved thumbnail concept.
   - Use the concept from `$youtube-thumbnail` if available.
   - If no concept exists, create only a minimal production concept before implementation.

2. Inventory raw assets.
   - background
   - user photo or subject cutout
   - screenshot, terminal panel, or UI artifact
   - tool logo
   - text overlay
   - accents, arrows, highlights, shadows

3. Keep generation and composition separate.
   - Use image generation/editing only for backgrounds or asset enhancement.
   - Render text, logos, panels, UI frames, and layout in Remotion whenever possible.
   - Do not bake important words or known logos into generated images.

4. Create or update a Remotion Still project.
   - Prefer the template from `assets/remotion-thumbnail-template/`.
   - Keep editable inputs in `thumbnail.config.json`.
   - Put raw images in `public/assets/`.
   - Keep the composition at 1280x720 unless the user asks otherwise.

5. Render the still.
   - Use `npx remotion still <entry-point> <composition-id> <output-location> --props <props-file>`.
   - On Windows, always use a props file instead of inline JSON.
   - Export PNG first for crisp review. Export JPG only when upload size requires it.

6. Deliver source and final output.
   - final rendered thumbnail path
   - Remotion source folder
   - props/config path
   - raw assets folder
   - exact render command used

## Project Shape

Default project shape:

```text
thumbnail-project/
+-- package.json
+-- remotion.config.ts
+-- thumbnail.config.json
+-- public/
|   +-- assets/
|       +-- background.png
|       +-- face.png
|       +-- logo.png
|       +-- terminal.png
+-- src/
|   +-- index.ts
|   +-- Thumbnail.tsx
|   +-- styles.css
+-- out/
    +-- final.png
```

## Commands

Install dependencies:

```powershell
npm install
```

Preview in Remotion Studio:

```powershell
npx remotion studio src/index.ts --props thumbnail.config.json
```

Render a PNG still:

```powershell
npx remotion still src/index.ts Thumbnail out/final.png --props thumbnail.config.json
```

Render a JPG still:

```powershell
npx remotion still src/index.ts Thumbnail out/final.jpg --props thumbnail.config.json --image-format jpeg --jpeg-quality 92
```

## Design Rules

Prefer Remotion for:
- text overlays
- typography
- screenshot frames
- terminal panels
- shadows
- highlights
- arrows and accents
- layout variants
- exact spacing

Prefer separate image assets for:
- backgrounds
- Jitan's photo or face cutout
- real screenshots
- official logos
- generated illustrations

Avoid:
- AI-generated text
- AI-generated terminal code intended to be read
- recreated known logos from image generation
- over-smoothed faces
- glossy generic AI visual style
- excessive glow that makes the thumbnail look synthetic

## Verification

Before delivery:
- Render the final still.
- Check dimensions are 1280x720.
- Check important content avoids the lower-right timestamp area.
- Confirm text is readable at small preview size.
- Confirm the final does not depend on baked-in AI text, malformed UI, or warped logos.
- Keep source components so the thumbnail can be rebuilt after small fixes.

## References

Official Remotion Still docs: https://www.remotion.dev/docs/cli/still

# Raw Component Workflow

Default to making thumbnails from reusable components, not a single baked AI image.

## Goal

Keep every important visual piece editable so a bad generated detail can be replaced without regenerating the whole thumbnail.

## Component Folder

For each thumbnail direction, create a folder such as:

```text
thumbnail-name/
+-- final.png
+-- final-upload.jpg
+-- manifest.json
+-- components/
|   +-- background.png
|   +-- user-photo-enhanced.png
|   +-- subject-cutout.png
|   +-- tool-logo.png
|   +-- terminal-ui.png
|   +-- text-overlay.png
|   +-- accents.png
+-- notes.txt
```

Use only the components that matter. Do not create busy layers for their own sake.

## Production Rules

Generate or edit backgrounds separately from foreground objects.

Enhance user-provided assets as raw files before placing them:
- clean crop
- contrast and color correction
- sharpen lightly
- remove clutter
- preserve natural face, skin texture, logos, and UI details

Keep text out of AI-generated backgrounds. Add text as a separate overlay so spelling, typography, and placement stay controllable.

Use real screenshots, recreated UI, or clean vector-like terminal panels for technical artifacts. Avoid AI-generated terminal text unless it is decorative and unreadable by design.

Keep logos and tool marks as separate clean assets. Do not ask image generation to recreate known logos from memory.

## Non-AI-Looking Direction

Prefer:
- real screenshots and UI panels
- natural lighting on faces
- crisp typography
- controlled shadows
- limited glow
- subtle grain or texture
- believable depth

Avoid:
- glossy plastic skin
- overdone neon glow
- garbled text
- warped icons
- impossible reflections
- random code-like noise
- painterly UI elements

## Manifest

When composition needs to be repeatable, create a `manifest.json` describing canvas size, layer order, each component path, placement, scale, and opacity.

Minimal example:

```json
{
  "canvas": {"width": 1280, "height": 720, "background": "#111111"},
  "output": "final.png",
  "layers": [
    {"path": "components/background.png", "x": 0, "y": 0, "width": 1280, "height": 720},
    {"path": "components/terminal-ui.png", "x": 590, "y": 92, "width": 560},
    {"path": "components/text-overlay.png", "x": 60, "y": 90, "width": 520},
    {"path": "components/user-photo-enhanced.png", "x": 40, "y": 240, "height": 430}
  ]
}
```

If a generated thumbnail has an issue, fix the smallest component possible, then rebuild the final.

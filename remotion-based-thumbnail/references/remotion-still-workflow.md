# Remotion Still Workflow

Use Remotion Still to render a single editable thumbnail frame from React.

## Why Remotion

Remotion makes thumbnail edits cheap:
- change text in props
- reposition assets in JSX/CSS
- preserve crisp typography
- avoid AI-generated UI/text artifacts
- reuse templates across videos
- render A/B variants from different props files

## Official Still Command

Remotion's Still CLI renders a single frame from an entry point and composition ID:

```powershell
npx remotion still src/index.ts Thumbnail out/final.png --props thumbnail.config.json
```

Use props files on Windows instead of inline JSON.

Useful flags:
- `--props thumbnail.config.json`
- `--image-format jpeg`
- `--jpeg-quality 92`
- `--scale 1`
- `--frame 0`
- `--overwrite`

## Recommended Flow

1. Place raw assets in `public/assets/`.
2. Put text, colors, and asset filenames in `thumbnail.config.json`.
3. Compose layout in `src/Thumbnail.tsx`.
4. Style with `src/styles.css`.
5. Preview with Remotion Studio.
6. Render the still to `out/final.png`.

## Composition Defaults

Use:
- width: 1280
- height: 720
- fps: 30
- durationInFrames: 1
- id: `Thumbnail`

Keep the composition static unless there is a clear reason to reuse animated video elements.

## A/B Variants

Create separate props files for serious variants:

```text
thumbnail.config.json
thumbnail.variant-artifact.json
thumbnail.variant-face.json
thumbnail.variant-pain.json
```

Each variant should change the concept or hierarchy, not only color.

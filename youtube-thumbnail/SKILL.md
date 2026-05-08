---
name: youtube-thumbnail
description: Generate, critique, edit, export, and A/B test YouTube thumbnails for Jitan Gupta's AI-at-work channel, with reusable raw components for backgrounds, enhanced user assets, text overlays, logos, faces, and UI elements. Use when Codex is asked to design YouTube thumbnails, create thumbnail prompts, improve CTR packaging, adapt a video title into thumbnail ideas, audit readability, build non-AI-looking thumbnails, preserve editable component files, create pattern-break variants, align thumbnail choices to Jitan's values, or prepare upload-ready JPG/PNG files for videos about Claude Code, Codex, Cowork, self-hosted models, local inference, OpenClaw, AI workflows, DevOps, platform engineering, cloud engineering, or responsible AI adoption.
---

# YouTube Thumbnail

## Overview

Create high-CTR YouTube thumbnails for Jitan Gupta's AI-at-work channel while preserving the brand position: practical, credible, engineer-first, and substance over hype.

Use this skill as a thumbnail strategist, art director, critic, and export checker. Optimize for skeptical working engineers who want useful AI workflows, not hype theater.

## First Move

Read `references/jitan-channel-strategy.md` before making strategic thumbnail decisions for Jitan's channel.

For concept generation, also read:
- `references/thumbnail-patterns.md`
- `references/thumbnail-values.md`
- `references/raw-component-workflow.md`

For critique or final checks, also read:
- `references/critique-checklist.md`
- `references/youtube-specs.md`

When creating or editing bitmap images, use the available image generation/editing workflow and treat this skill as the creative brief and QA layer. Prefer component-based production over one flattened AI-generated image.

## Workflow

1. Identify the video promise.
   - What job problem does this solve?
   - What would make a working engineer click?
   - What will the viewer learn that helps them do their job better?

2. Choose the thumbnail job.
   - Pain fix: "this common workflow problem gets solved"
   - Artifact proof: "this real file/tool/log/setup changes the workflow"
   - Curiosity gap: "this looks surprising but is honest"
   - Production credibility: "this is from real engineering practice"
   - Authority builder: "this shows Jitan's applied AI workflow fluency"

3. Generate 3-5 distinct concepts before producing a final image.
   Each concept must include:
   - hook text, preferably 1-5 words
   - visual metaphor or dominant object
   - subject placement
   - color and contrast approach
   - why it fits Jitan's audience
   - risk of being too hypey, generic, or unclear

4. Pick or recommend the strongest direction.
   Favor the concept that is clearest at mobile size and most differentiated from generic AI thumbnails.

5. Produce or edit the thumbnail as components first.
   Build at the target format from `references/youtube-specs.md`.
   Keep one dominant focal point. Keep important text and faces away from the lower-right timestamp area.
   Preserve reusable raw components whenever possible:
   - background
   - enhanced user-provided asset
   - face or subject cutout
   - logo/tool mark
   - UI/terminal/code artifact
   - text overlay
   - shadows, glows, arrows, highlights, and accents

6. Compose the final thumbnail from components.
   Keep the final upload image flattened, but keep the source parts beside it.
   Use `scripts/compose_from_manifest.py` when a manifest-based rebuild is useful and Pillow is available.

7. Audit before delivery.
   Use `scripts/audit_thumbnail.py` when a local image exists.
   Use `scripts/make_contact_sheet.py` when comparing variants and Pillow is available.
   Always do a human thumbnail critique using `references/critique-checklist.md`.

## Jitan-Specific Rules

Make it clickable through clarity, pain, contrast, and proof. Do not manufacture drama.

Prefer:
- real workflow artifacts: terminal, repo, config file, architecture diagram, local model UI, logs
- specific tool names when they are the hook: Claude Code, Codex, Cowork, OpenClaw
- pain-led phrasing that a working engineer recognizes immediately
- Hinglish-aware framing in formal "Aap" voice when copy is needed outside the thumbnail
- high contrast, simple hierarchy, and one idea per thumbnail

Avoid:
- generic robot heads, neon AI blobs, faceless sci-fi decoration
- fake shock face, fake panic, or exaggerated claims
- benchmark-war visuals unless the video genuinely teaches an engineering decision
- thumbnails that only say "X exists" without a useful work outcome
- tiny terminal/code text that will disappear in mobile preview
- baked-in AI text, malformed UI, waxy faces, over-smoothed skin, and synthetic-looking hands

## Pattern-Break Guidance

Pattern-break by showing proof, contradiction, or an unexpected artifact.

Strong patterns for this channel:
- Artifact as hero: `CLAUDE.md`, config file, terminal command, model card, architecture sketch
- Contradiction: "Less Prompting", "One File Controls It", "Local Beats Cloud?"
- Before/after workflow: broken context vs controlled context, manual toil vs AI-assisted flow
- Production signal: logs, deploy path, real repo, infra flow, permissions, guardrails
- Human credibility: Jitan as calm thinking engineer, not shocked influencer

Thumbnail and title should complement each other. Do not repeat the same words unless repetition increases clarity at small size.

## Output Format

For concept-only work, return a ranked list with a recommended winner and why.

For image-generation prompts, write a production prompt with:
- canvas and aspect ratio
- main subject
- text overlay
- composition
- lighting and color
- style constraints
- negative constraints
- small-preview readability requirement
- component list to create or preserve separately

For component-based thumbnail work, provide:
- final flattened thumbnail path
- component folder path
- manifest path, if created
- list of raw components and how each was used

For final image work, provide:
- final file path
- dimensions
- file size
- format
- any residual risks or recommended A/B variant

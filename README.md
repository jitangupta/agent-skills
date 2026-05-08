# Skills Commands

## YouTube Thumbnail Strategy

Use this first for hook, CTR angle, values alignment, and thumbnail concept direction:

```text
Use $youtube-thumbnail to create 3-5 high-CTR, values-aligned concepts for my video:
"[TITLE]"

After I approve one concept, use $remotion-based-thumbnail to build it as an editable Remotion Still.

Important:
- Do not create one flattened AI image.
- Keep the thumbnail componentized.
- Expose major visual pieces as separate Remotion compositions/layers.
- Export final PNG/JPG plus individual layer PNGs.
- Keep raw assets in public/assets.
- Put editable text/colors in thumbnail.config.json.
- Use real assets/logos I provide.
- Build code-rendered UI/terminal/file panels in Remotion so text stays crisp.
- Add a README explaining where assets, layers, and outputs are.
```

## Remotion Render Commands

Preview:

```powershell
npx remotion studio src/index.ts --props thumbnail.config.json
```

Render PNG:

```powershell
npx remotion still src/index.ts Thumbnail out/final.png --props thumbnail.config.json
```

Render JPG:

```powershell
npx remotion still src/index.ts Thumbnail out/final.jpg --props thumbnail.config.json --image-format jpeg --jpeg-quality 92
```

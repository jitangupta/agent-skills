# YouTube Specs

Check official YouTube Help when specs are high-stakes or the user asks for the latest requirements.

Current official guidance checked on 2026-05-07:
- Recommended custom thumbnail resolution: 1280 x 720
- Minimum width: 640 px
- Common aspect ratio: 16:9
- Accepted formats include JPG, GIF, and PNG
- Video thumbnail upload limit: under 2 MB
- Podcast thumbnail guidance differs: 1:1, 1280 x 1280, and higher file-size limit

Official source:
https://support.google.com/youtube/answer/72431

## Default Export Target

For normal YouTube long-form videos:
- 1280 x 720 px
- JPG for photographic or complex images
- PNG for crisp UI-heavy graphics when file size permits
- under 2 MB

For generated assets, export exactly at 1280 x 720 unless the user requests a higher-res working file.

## Safe Composition

Keep essential text, faces, and key objects away from:
- extreme edges
- lower-right timestamp area
- overly busy UI regions

Text should remain readable at sidebar and mobile-feed sizes.

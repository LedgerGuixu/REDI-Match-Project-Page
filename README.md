# REDI-Match · AAAI 2027

- English: https://ledgerguixu.github.io/REDI-Match-Project-Page/
- 中文：https://ledgerguixu.github.io/REDI-Match-Project-Page/zh/
- Matching code: https://github.com/YinjiGe/REDI-Match

The two language versions share the same section structure, benchmark numbers, ablation results and media. Use the language switch at the top of either page. This repository contains the paper website; the original matching-code repository is managed separately.

The main video uses the authors' desktop recording `ed2962dbaa03419e73c5f83ca31f19cb.mp4`: the first frame remains fixed as reference while all 329 original frames are independently matched using the indoor model. Source resolution is 960 × 540 at 30 fps; the 1920 × 1080 presentation preserves the input aspect ratio. Confidence, bidirectional-cycle and epipolar filters select up to 45 displayed correspondences. Weak frames remain in the clip. The controlled 360° experiment and its angle explorer have been removed.

The reading path is demo → method → experiments → analysis → citation. Detailed video settings, ablations and feature analysis are expandable. Main text remains 18px on desktop and 16px on mobile.

## Edit and preview

Edit `COPY` in `scripts/build_pages.py` for English and Chinese wording. Benchmark and ablation values are shared so the translations cannot diverge numerically. Then rebuild both static pages:

```bash
python scripts/build_pages.py
python -m http.server 8765
```

No frontend build, external fonts or CDN scripts are required. MP4 is provided at 1080p with a VP9 WebM fallback. Keep relative paths intact, including when the site is served under a GitHub Pages project subdirectory.

Publishing source: `main` branch, `/ (root)`. `.nojekyll` serves these files without a Jekyll build. Paper results and ablations follow the supplied arXiv v2 paper. The AAAI 2027 acceptance status was provided by the authors. BibTeX cites the available arXiv preprint.

Adapted from https://github.com/eliahuhorwitz/Academic-project-page-template at commit d38af1ccae1ce82c3404d2820c4c646afd409f81. Website adaptation: CC BY-SA 4.0. The retained upstream Bulma file is MIT-licensed; the current pages use the dedicated `redi.css` stylesheet. Paper, weights and research images retain their original terms.


The current video is author-provided footage; its original terms are retained. Previous TUM footage is no longer used. `static/media/provided_rotation_info.json` records the source hash and matching setup; `provided_rotation_metrics.json` contains per-frame statistics. Playback is precomputed and is not a speed benchmark.

# REDI-Match · AAAI 2027

- English: https://ledgerguixu.github.io/REDI-Match-Project-Page/
- 中文：https://ledgerguixu.github.io/REDI-Match-Project-Page/zh/
- Matching code: https://github.com/YinjiGe/REDI-Match

The two language versions share the same section structure, benchmark numbers, ablation results and media. Use the language switch at the top of either page. This repository contains the paper website; the original matching-code repository is managed separately.

The main video is the original TUM RGB-D `freiburg1_rpy` matching demonstration: the reference stays fixed at 16.00 s and every target frame from 12.00–21.00 s is independently matched (270 frames, 9 seconds, 30 fps). Playback is precomputed. The controlled 360° experiment remains removed.

The main reading path is demo → method → experiments → analysis → citation. Body text remains 18px on desktop and 16px on mobile.

## Edit and preview

Edit `COPY` in `scripts/build_pages.py` for English and Chinese wording. Benchmark and ablation values are shared so the translations cannot diverge numerically. Then rebuild both static pages:

```bash
python scripts/build_pages.py
python -m http.server 8765
```

No frontend build, external fonts or CDN scripts are required. MP4 is provided at 1080p with a VP9 WebM fallback. Keep relative paths intact, including when the site is served under a GitHub Pages project subdirectory.

Publishing source: `main` branch, `/ (root)`. `.nojekyll` serves these files without a Jekyll build. Paper results and ablations follow the supplied arXiv v2 paper. The AAAI 2027 acceptance status was provided by the authors. BibTeX cites the available arXiv preprint.

Adapted from https://github.com/eliahuhorwitz/Academic-project-page-template at commit d38af1ccae1ce82c3404d2820c4c646afd409f81. Website adaptation: CC BY-SA 4.0. The retained upstream Bulma file is MIT-licensed; the current pages use the dedicated `redi.css` stylesheet. Paper, weights and research images retain their original terms.


The current video uses TUM RGB-D data under CC BY 4.0. Attribution: J. Sturm, N. Engelhard, F. Endres, W. Burgard and D. Cremers, IROS 2012. Original recording: https://webshare.cvg.cit.tum.de/g/rgbd/dataset/ . Matching overlays and side-by-side presentation were added. Source resolution is 640 × 480; display canvas is 1920 × 1080. Provenance and per-frame statistics are in `static/media/real_rotation_info.json` and `real_rotation_metrics.json`.


Author updates (2026-12-14): REDI-Match has 103.04M parameters. The no-distillation ablation is SatAst 15.44/19.73 and MegaDepth-C4 37.66/51.22 at 5°/10°. The full updated Table 4 is displayed in both languages; these author-supplied corrections supersede the older preprint values.

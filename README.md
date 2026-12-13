# REDI-Match · AAAI 2027

- English: https://ledgerguixu.github.io/REDI-Match-Project-Page/
- 中文：https://ledgerguixu.github.io/REDI-Match-Project-Page/zh/
- Matching code: https://github.com/YinjiGe/REDI-Match

The two language versions share the same section structure, benchmark numbers, ablation results and media. Use the language switch at the top of either page. This repository contains the paper website; the original matching-code repository is managed separately.

The main video now uses real TUM RGB-D `freiburg1_rpy` footage: fixed reference at 16.00 s, continuous source segment 12.00–21.00 s, 270 independently matched frames at the original 30 fps. Matches are precomputed; playback is not a timing benchmark. The controlled 360° image-pair experiment and angle explorer remain available in an expandable section.

The main reading path is demo → method → experiments → analysis → citation. Demo protocol, full ablations and feature analysis are expandable. Figures can be opened at full resolution. Body text is 18px on desktop and 16px on mobile; benchmark method names stay left aligned, with a sticky first column on small screens.

## Edit and preview

Edit `COPY` in `scripts/build_pages.py` for English and Chinese wording. Benchmark and ablation values are shared so the translations cannot diverge numerically. Then rebuild both static pages:

```bash
python scripts/build_pages.py
python -m http.server 8765
```

No frontend build, external fonts or CDN scripts are required. MP4 is provided at 1080p with a VP9 WebM fallback. Keep relative paths intact, including when the site is served under a GitHub Pages project subdirectory.

Publishing source: `main` branch, `/ (root)`. `.nojekyll` serves these files without a Jekyll build. Paper results and ablations follow the supplied arXiv v2 paper. The AAAI 2027 acceptance status was provided by the authors. BibTeX cites the available arXiv preprint.

Adapted from https://github.com/eliahuhorwitz/Academic-project-page-template at commit d38af1ccae1ce82c3404d2820c4c646afd409f81. Website adaptation: CC BY-SA 4.0. The retained upstream Bulma file is MIT-licensed; the current pages use the dedicated `redi.css` stylesheet. Paper, weights and research images retain their original terms.


Real-footage attribution: J. Sturm, N. Engelhard, F. Endres, W. Burgard and D. Cremers, “A Benchmark for the Evaluation of RGB-D SLAM Systems,” IROS 2012. Source: https://webshare.cvg.cit.tum.de/g/rgbd/dataset/ . Data licence: CC BY 4.0. Matching overlays and side-by-side presentation were added. Source video is 640 × 480; the display canvas is 1920 × 1080. See `static/media/real_rotation_info.json` and `real_rotation_metrics.json` for provenance and per-frame statistics.

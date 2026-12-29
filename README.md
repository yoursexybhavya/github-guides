# GitHub Engineering Guides

Print-ready A4 PDF guides covering local Git, collaborative GitHub workflows, profile achievements and highlights, and the GitHub Student Developer Pack. Every document uses a plain `#FFFFFF` background, readable print typography, light code blocks, and verified documentation links.

## Guides Included

| Guide | Pages | Topics Covered | File |
| --- | --- | --- | --- |
| **Git & GitHub Field Guide** | 9 | Local Git zones, branching, Conventional Commits, undo commands, Fork-to-PR lifecycle, code reviews, merge strategies, rebase/bisect, GitHub Actions CI, branch protection, SemVer releases, and `gh` CLI cheat sheet. | [Ultimate_GitHub_Guide.pdf](guides/Ultimate_GitHub_Guide.pdf) |
| **GitHub Achievements & Profile Badges** | 8 | Profile sidebar achievements vs. bio highlights, privacy & private-repo controls, skin-tone preferences, visual tier galleries for all 4 multi-tier badges, single-tier badges, retired and unreleased badges, CLI progress checks, and troubleshooting. | [GitHub_Achievements_Guide.pdf](guides/GitHub_Achievements_Guide.pdf) |
| **GitHub Student Benefits & Developer Pack** | 8 | Core account upgrades (GitHub Pro, Copilot Student, 180h Codespaces, 3,000m Actions), verification steps & rejection fixes, all 83 live partner offers from `education.github.com/pack`, GitHub Foundations vouchers, Campus Experts, and a printable checklist. | [GitHub_Student_Benefits_Guide.pdf](guides/GitHub_Student_Benefits_Guide.pdf) |

## Repository Layout

- `guides/`: Final print-ready A4 PDFs built with headless Chromium.
- `src/`: Self-contained Python HTML builders, generated HTML sources, and `whiten_bg.swift` background normalization utility.
- `assets/`: Whitened PNG technical illustrations and `assets/badges/` PNG medallions.

## Rebuilding Locally (macOS / Linux)

Each Python builder generates its HTML source under `src/` and exports the A4 PDF to `guides/` via Google Chrome headless printing:

```bash
python3 src/build_universal_guide.py
python3 src/build_achievements_guide.py
python3 src/build_student_benefits_guide.py
```

Set `PDF_MIRROR_DIR=/path/to/folder` before running a script if you also want an automatic copy written to a secondary directory.

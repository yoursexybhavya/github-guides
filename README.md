# GitHub Engineering Guides

Print-ready A4 PDF guides covering local Git, collaborative GitHub workflows, profile achievements and highlights, and the GitHub Student Developer Pack. Every document uses a plain `#FFFFFF` background, readable print typography, light code blocks, and verified documentation links.

## Guides Included

| Guide | Pages | Topics Covered | Read Online | Download PDF |
| --- | --- | --- | --- | --- |
| **Git & GitHub Field Guide** | 9 | Local Git zones diagram, branching & safe-undo diagram, Conventional Commits, Fork-to-PR pipeline, merge strategy visuals, conflict & bisect diagram, GitHub Actions CI/CD schematic, ecosystem & OSS program marks, and `gh` CLI cheat sheet. | [View](https://github.com/yoursexybhavya/github-guides/blob/main/guides/Ultimate_GitHub_Guide.pdf) | [Raw PDF](https://github.com/yoursexybhavya/github-guides/raw/main/guides/Ultimate_GitHub_Guide.pdf) |
| **GitHub Achievements & Profile Badges** | 8 | Profile sidebar achievements vs. bio highlights schematic, privacy & private-repo controls, skin-tone preferences, visual tier galleries for all 4 multi-tier badges, single-tier badges, retired and unreleased icons, highlight program logos, CLI progress checks, and troubleshooting. | [View](https://github.com/yoursexybhavya/github-guides/blob/main/guides/GitHub_Achievements_Guide.pdf) | [Raw PDF](https://github.com/yoursexybhavya/github-guides/raw/main/guides/GitHub_Achievements_Guide.pdf) |
| **GitHub Student Benefits & Developer Pack** | 8 | Featured partner logo wall, core account upgrades (GitHub Pro, Copilot Student, 180h Codespaces, 3,000m Actions), verification steps & rejection fixes, all 83 live partner offers with embedded company logos from `education.github.com/pack`, 3-stage activation roadmap diagram, Campus Experts, and an 83-logo printable checklist. | [View](https://github.com/yoursexybhavya/github-guides/blob/main/guides/GitHub_Student_Benefits_Guide.pdf) | [Raw PDF](https://github.com/yoursexybhavya/github-guides/raw/main/guides/GitHub_Student_Benefits_Guide.pdf) |

## Repository Layout

- `guides/`: Final print-ready A4 PDFs built with headless Chromium.
- `src/`: Self-contained Python HTML builders, generated HTML sources, and `whiten_bg.swift` background normalization utility.
- `assets/`: 13 whitened PNG technical illustrations, 23 `assets/badges/` PNG medallions, and 104 normalized official partner & toolchain PNG logos in `assets/logos/`.

## Pre-Push OSS Contributor Checklist

Lessons distilled from real upstream CI workflows so pull requests land cleanly on the first review pass:

1. **Check open PRs first:** Search the repository's open pull requests by issue number before branching so you do not duplicate work already queued for merge.
2. **Match contributor author identity:** Ensure commit `Author` name/email matches the repository's `.mailmap` and your GitHub profile identity before pushing.
3. **Run full quality checks, not only fast subsets:** Standard local test runners may skip slow file-hygiene checks (such as EOF single-newline checks or release-note format validators) that CI still runs.
4. **Verify fallback environments:** If a library prints or computes differently without optional dependencies (for example SymPy without NumPy or SciPy), test fallback code paths explicitly as well as full dependency installs.
5. **Regenerate derived artifacts:** Whenever a repo builds secondary bundles, catalogs, or JSON web files from source definitions, run the build scripts and stage both source and generated outputs together.
6. **Avoid self-aliasing and parameter shadowing:** Snapshot mutable RHS containers on slice writes and verify generated function helpers stay qualified when user variable names match helper names.

## Rebuilding Locally (macOS / Linux)

Each Python builder generates its HTML source under `src/` and exports the A4 PDF to `guides/` via Google Chrome headless printing:

```bash
python3 src/build_universal_guide.py
python3 src/build_achievements_guide.py
python3 src/build_student_benefits_guide.py
```

Set `PDF_MIRROR_DIR=/path/to/folder` before running a script if you also want an automatic copy written to a secondary directory.

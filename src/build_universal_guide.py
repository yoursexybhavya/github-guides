import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
HTML_OUT = ROOT / "src" / "universal_github_guide.html"
PDF_OUT = ROOT / "guides" / "Ultimate_GitHub_Guide.pdf"
MIRROR_DIR = os.environ.get("PDF_MIRROR_DIR")

COVER_IMG = "../assets/cover_workbench_white.png"
LIFECYCLE_IMG = "../assets/pr_lifecycle_white.png"
LADDER_IMG = "../assets/oss_ladder_white.png"
CH1_ZONES_IMG = "../assets/ch1_four_zones_white.png"
CH2_BRANCH_IMG = "../assets/ch2_branch_undo_white.png"
CH4_MERGE_IMG = "../assets/ch4_merge_strategies_white.png"
CH5_BISECT_IMG = "../assets/ch5_conflict_bisect_white.png"
CH6_CI_IMG = "../assets/ch6_ci_release_white.png"


def logo_path(name: str) -> str:
    p = ASSETS / "logos" / name
    if not p.exists():
        raise FileNotFoundError(f"Missing logo asset: {p}")
    return f"../assets/logos/{name}"


def chip(logo_file: str, label: str = "", max_w: int = 44, h: int = 13) -> str:
    label_html = f"<span>{label}</span>" if label else ""
    return (
        f'<span class="brand-pill">'
        f'<img src="{logo_path(logo_file)}" alt="{label or logo_file}" style="height:{h}px; max-width:{max_w}px;" />'
        f'{label_html}'
        f'</span>'
    )


def inline_mark(logo_file: str, alt: str, h: int = 13, max_w: int = 34) -> str:
    return (
        f'<img class="inline-mark" src="{logo_path(logo_file)}" alt="{alt}" '
        f'style="height:{h}px; max-width:{max_w}px;" />'
    )


HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>Git and GitHub Field Guide: Beginner to Production Open Source</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 9mm 10mm 10mm 10mm;
    background: #FFFFFF;
  }}

  :root {{
    --bg: #FFFFFF;
    --ink: #16181D;
    --muted: #4B5563;
    --subtle: #6B7280;
    --rule: #D6DBE0;
    --rule-strong: #16181D;
    --accent: #C2410C;
    --accent-bg: #FFF9F5;
    --code-bg: #F7F8FA;
    --code-border: #DDE2E8;
    --green: #166534;
    --sans: "Helvetica Neue", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --serif: "Charter", "Georgia", "Times New Roman", serif;
    --mono: "SF Mono", "Menlo", "Monaco", monospace;
  }}

  * {{
    box-sizing: border-box;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}

  html, body {{
    margin: 0;
    padding: 0;
    background: #FFFFFF;
    color: var(--ink);
    font-family: var(--sans);
    font-size: 10.3pt;
    line-height: 1.5;
  }}

  .page {{
    width: 100%;
    min-height: 264mm;
    display: flex;
    flex-direction: column;
    page-break-after: always;
    break-after: page;
    background: #FFFFFF;
  }}
  .page:last-child {{
    page-break-after: auto;
    break-after: auto;
  }}

  /* Editorial Running Header & Footer */
  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 1.5px solid var(--rule-strong);
    padding-bottom: 4px;
    margin-bottom: 12px;
    font-size: 8.6pt;
    color: var(--muted);
    font-weight: 600;
  }}
  .top-bar .ch-num {{
    color: var(--accent);
    font-family: var(--mono);
    font-weight: 700;
  }}

  .foot-bar {{
    margin-top: auto;
    padding-top: 6px;
    border-top: 0.75pt solid var(--rule);
    display: flex;
    justify-content: space-between;
    font-size: 8.4pt;
    color: var(--subtle);
  }}

  /* Typography */
  .cover-label {{
    font-family: var(--mono);
    font-size: 9pt;
    font-weight: 700;
    color: var(--accent);
    margin: 0 0 6px 0;
  }}
  h1.cover-h1 {{
    font-size: 34pt;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.04;
    margin: 0 0 10px 0;
    color: var(--ink);
  }}
  .cover-deck {{
    font-family: var(--serif);
    font-size: 12.2pt;
    line-height: 1.48;
    color: #2D3139;
    margin: 0 0 14px 0;
    max-width: 92%;
  }}

  h2.ch-title {{
    font-size: 18.5pt;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.15;
    margin: 0 0 6px 0;
    color: var(--ink);
  }}
  .lead {{
    font-family: var(--serif);
    font-size: 11pt;
    line-height: 1.48;
    color: #2A2E35;
    margin: 0 0 11px 0;
  }}
  h3.sec {{
    font-size: 11.4pt;
    font-weight: 700;
    margin: 9px 0 4px 0;
    padding-bottom: 3px;
    border-bottom: 0.75pt solid var(--rule);
    color: var(--ink);
  }}
  p {{
    margin: 0 0 7px 0;
  }}

  code {{
    font-family: var(--mono);
    font-size: 9.1pt;
    background: #F1F3F5;
    color: #111827;
    padding: 1px 4px;
    border-radius: 2px;
  }}

  /* Light Print-Friendly Code Blocks (ZERO dark backgrounds) */
  pre.code {{
    background: var(--code-bg);
    border: 1px solid var(--code-border);
    border-left: 3.5px solid var(--ink);
    padding: 8px 11px;
    margin: 5px 0 8px 0;
    font-family: var(--mono);
    font-size: 9.0pt;
    line-height: 1.48;
    color: #111827;
    white-space: pre;
    overflow: hidden;
    break-inside: avoid;
  }}
  .c-cm {{ color: #5C6672; font-style: italic; }}
  .c-cmd {{ color: #0F172A; font-weight: 700; }}
  .c-arg {{ color: #B91C1C; font-weight: 600; }}
  .c-kw {{ color: #166534; font-weight: 700; }}

  /* Clean Editorial Columns & Callouts */
  .cols-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    align-items: start;
  }}
  .cols-3 {{
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 14px;
    align-items: start;
  }}
  .cols-5 {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 8px;
    align-items: start;
  }}

  .note {{
    border-left: 3px solid var(--accent);
    background: var(--accent-bg);
    padding: 8px 12px;
    margin: 8px 0;
    font-size: 9.8pt;
    break-inside: avoid;
  }}
  .note-neutral {{
    border-left: 3px solid var(--ink);
    background: #F8F9FA;
    padding: 8px 12px;
    margin: 8px 0;
    font-size: 9.8pt;
    break-inside: avoid;
  }}

  /* Clean Book Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 5px 0 9px 0;
    font-size: 9.3pt;
    line-height: 1.4;
    break-inside: avoid;
  }}
  th {{
    text-align: left;
    font-weight: 700;
    font-size: 8.8pt;
    color: var(--ink);
    border-top: 1.5px solid var(--ink);
    border-bottom: 1.2px solid var(--ink);
    padding: 5px 7px;
    background: #FFFFFF;
  }}
  td {{
    padding: 5px 7px;
    border-bottom: 0.75pt solid var(--rule);
    vertical-align: top;
  }}
  tr:last-child td {{
    border-bottom: 1.2px solid var(--ink);
  }}

  /* Full-Bleed White Illustrations */
  .illus {{
    background: #FFFFFF;
    text-align: center;
    margin: 6px 0 10px 0;
    break-inside: avoid;
  }}
  .illus img {{
    display: block;
    margin: 0 auto;
    max-width: 100%;
    height: auto;
    background: #FFFFFF;
  }}
  .caption {{
    font-size: 8.5pt;
    color: var(--subtle);
    margin-top: 4px;
    text-align: center;
  }}

  ul, ol {{
    margin: 4px 0 9px 0;
    padding-left: 18px;
  }}
  li {{
    margin-bottom: 4px;
  }}

  /* Ecosystem Brand Chips & Inline Icons */
  .brand-strip {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    align-items: center;
    margin: 6px 0 8px 0;
  }}
  .brand-pill {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 3px 8px;
    border: 0.75px solid var(--code-border);
    border-radius: 3px;
    background: #FFFFFF;
    font-size: 8.1pt;
    font-weight: 600;
    color: var(--ink);
    line-height: 1.2;
  }}
  .brand-pill img {{
    display: block;
    width: auto;
    object-fit: contain;
  }}
  .card-lite {{
    border: 0.75px solid var(--code-border);
    border-radius: 4px;
    padding: 7px 10px;
    background: #FFFFFF;
  }}
  .card-head {{
    display: flex;
    align-items: center;
    gap: 7px;
    margin-bottom: 4px;
    font-weight: 700;
    font-size: 9.8pt;
  }}
  .card-head img {{
    height: 16px;
    width: auto;
    max-width: 44px;
    object-fit: contain;
    display: block;
  }}
  .sec-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 7px 0 4px 0;
    padding-bottom: 3px;
    border-bottom: 0.75pt solid var(--rule);
  }}
  .sec-row h3.sec {{
    margin: 0;
    padding: 0;
    border-bottom: none;
  }}
  .sec-marks {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }}
  .inline-mark {{
    display: inline-block;
    width: auto;
    vertical-align: middle;
    object-fit: contain;
  }}
  table.compact th, table.compact td {{
    padding: 3.5px 6px;
    font-size: 8.9pt;
    line-height: 1.35;
  }}
  pre.code-tight {{
    padding: 6px 9px;
    margin: 4px 0 6px 0;
    font-size: 8.5pt;
    line-height: 1.38;
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER ==================== -->
<div class="page">
  <div style="display:flex; justify-content:space-between; border-top:2.5px solid var(--ink); border-bottom:1px solid var(--ink); padding:6px 0; margin-bottom:18px; font-size:8.8pt; font-weight:700;">
    <span>GITHUB ENGINEERING FIELD GUIDE</span>
    <span style="color:var(--subtle); font-weight:500;">COMPLETE EDITION · BEGINNER TO PRODUCTION</span>
  </div>

  <p class="cover-label">VERSION CONTROL · PULL REQUESTS · CI/CD · OPEN SOURCE</p>
  <h1 class="cover-h1">Git &amp; GitHub<br/>Field Guide.</h1>
  <p class="cover-deck">
    A print-ready engineering guide covering everything from your first commit and pull request to resolving merge conflicts, automating CI/CD workflows, and contributing to production open-source software.
  </p>

  <div class="brand-strip" style="margin: 2px 0 8px 0; gap: 5px;">
    {chip("extra_git_brand.png", "Git", 16, 12)}
    {chip("extra_icon_github.png", "GitHub", 16, 12)}
    {chip("extra_github_cli.png", "GitHub CLI", 16, 12)}
    {chip("extra_github_actions.png", "Actions", 16, 12)}
    {chip("extra_icon_vscode.png", "VS Code", 16, 12)}
    {chip("partner_github_desktop.png", "Desktop", 16, 12)}
    {chip("partner_jetbrains.png", "", 54, 11)}
  </div>

  <div class="illus" style="margin: 4px 0 10px 0;">
    <img src="{COVER_IMG}" alt="Engineering workbench illustration" style="max-height: 112mm; width: auto;" />
  </div>

  <div style="margin-top:auto; border-top:1.5px solid var(--ink); padding-top:10px;">
    <div style="font-size:9pt; font-weight:700; margin-bottom:7px; color:var(--accent);">WHAT THIS GUIDE COVERS</div>
    <div class="cols-2" style="gap:18px; font-size:9.4pt; line-height:1.45;">
      <div>
        <p style="margin-bottom:4px;"><strong>Part I: Foundations (Ch. 1 to 2):</strong> How Git and GitHub fit together, repository anatomy, branches, clean commits, and undoing mistakes safely.</p>
        <p style="margin-bottom:0;"><strong>Part II: Collaboration (Ch. 3 to 4):</strong> The complete Fork → Branch → Pull Request lifecycle, maintainer code reviews, and writing PRs that get merged.</p>
      </div>
      <div>
        <p style="margin-bottom:4px;"><strong>Part III: Production Workflows (Ch. 5 to 6):</strong> Resolving merge conflicts, interactive rebase, git bisect, GitHub Actions CI/CD, branch protection, and releases.</p>
        <p style="margin-bottom:0;"><strong>Part IV: Open Source &amp; Reference (Ch. 7 to 8):</strong> Finding active beginner issues, repository health checks, OSS programs, and a desk cheat sheet.</p>
      </div>
    </div>
  </div>
</div>

<!-- ==================== PAGE 2: CHAPTER 1 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Chapter 01</span> &nbsp; Mental Model &amp; Repository Anatomy</span>
    <span>Foundations</span>
  </div>

  <h2 class="ch-title">How Git and GitHub Work Together</h2>
  <p class="lead" style="margin-bottom:8px;">
    Many beginners treat Git and GitHub as the same tool. Separating them in your head makes every command logical instead of memorization.
  </p>

  <div class="cols-2" style="margin-bottom:6px; gap:12px;">
    <div class="card-lite">
      <div class="card-head">
        {inline_mark("extra_git_brand.png", "Git", 16, 18)}
        <span>Git (Local Engine)</span>
      </div>
      <p style="margin:0; font-size:9.3pt; line-height:1.42;">A local version-control engine running directly on your computer. It tracks line-by-line snapshots offline and switches timelines (branches) in milliseconds.</p>
    </div>
    <div class="card-lite">
      <div class="card-head">
        {inline_mark("extra_icon_github.png", "GitHub", 16, 18)}
        <span>GitHub (Cloud Platform)</span>
      </div>
      <p style="margin:0; font-size:9.3pt; line-height:1.42;">A cloud collaboration layer built around Git. Stores remote repositories and adds Issues, Forks, Pull Requests, Code Reviews, and CI checks.</p>
    </div>
  </div>

  <h3 class="sec" style="margin-top:6px;">The Four Zones Every Change Travels Through</h3>
  <div class="illus" style="margin:2px 0 5px 0;">
    <img src="{CH1_ZONES_IMG}" alt="Four Zones Git Data Flow Diagram" style="max-height:38mm; width:auto;" />
  </div>
  <table class="compact">
    <thead>
      <tr>
        <th style="width:22%;">Zone</th>
        <th style="width:24%;">Where It Lives</th>
        <th style="width:54%;">What Happens Here</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Working Tree</strong></td>
        <td>Your laptop folder</td>
        <td>Files you actively edit in your code editor before Git records them.</td>
      </tr>
      <tr>
        <td><strong>2. Staging Index</strong></td>
        <td>Local <code>.git</code> index</td>
        <td>Staging tray built with <code>git add</code>, selecting the exact edits included in the next snapshot.</td>
      </tr>
      <tr>
        <td><strong>3. Local Repo</strong></td>
        <td>Local <code>.git</code> history</td>
        <td>Permanent snapshots created by <code>git commit</code>. Safe even without internet.</td>
      </tr>
      <tr>
        <td><strong>4. Remote Repo</strong></td>
        <td>GitHub servers</td>
        <td>Shared cloud copy synced via <code>git push</code> and <code>git pull</code>. Usually named <code>origin</code> (yours) or <code>upstream</code> (original project).</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sec" style="margin-top:6px;">Anatomy of a Professional Repository</h3>
  <table class="compact">
    <thead>
      <tr>
        <th style="width:24%;">File / Folder</th>
        <th style="width:76%;">Purpose in Real Projects</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>README.md</code></td>
        <td>Front page of the repo: what the project does, screenshots, setup steps, and usage examples.</td>
      </tr>
      <tr>
        <td><code>LICENSE</code></td>
        <td>Legal rules (MIT, Apache-2.0, GPL) stating how others may use, modify, or distribute the code.</td>
      </tr>
      <tr>
        <td><code>.gitignore</code></td>
        <td>Tells Git which generated or secret files to never track (<code>node_modules/</code>, <code>.env</code>, <code>.DS_Store</code>, build outputs).</td>
      </tr>
      <tr>
        <td><code>CONTRIBUTING.md</code></td>
        <td>Maintainer rules for contributors: how to run tests locally, branch naming, and PR expectations.</td>
      </tr>
      <tr>
        <td><code>.github/</code></td>
        <td>Stores GitHub Actions CI workflows, Issue templates, PR templates, and <code>CODEOWNERS</code>.</td>
      </tr>
    </tbody>
  </table>

  <div class="sec-row">
    <h3 class="sec">Clean One-Time Machine Setup</h3>
    <span class="sec-marks">
      {inline_mark("extra_git_brand.png", "Git", 13, 18)}
      {inline_mark("extra_github_cli.png", "GitHub CLI", 13, 18)}
      {inline_mark("extra_icon_vscode.png", "VS Code", 13, 18)}
    </span>
  </div>
  <pre class="code code-tight"><span class="c-cm"># Set your commit author identity (must match your GitHub account email)</span>
<span class="c-cmd">git config</span> <span class="c-arg">--global user.name</span> "Your Full Name"
<span class="c-cmd">git config</span> <span class="c-arg">--global user.email</span> "you@example.com"
<span class="c-cmd">git config</span> <span class="c-arg">--global init.defaultBranch</span> main

<span class="c-cm"># Authenticate securely with GitHub CLI (avoids expired password prompts)</span>
<span class="c-cmd">gh auth login</span></pre>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide</span>
    <span>Page 2</span>
  </div>
</div>

<!-- ==================== PAGE 3: CHAPTER 2 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Chapter 02</span> &nbsp; Branches and Clean Commits</span>
    <span>Foundations</span>
  </div>

  <h2 class="ch-title" style="margin-bottom:4px;">Branches, Clean Commits &amp; Undoing Mistakes Safely</h2>
  <p class="lead" style="margin-bottom:5px; font-size:10.3pt; line-height:1.42;">
    Standard engineering practice: <strong>keep <code>main</code> deployable and isolate every change on a dedicated branch.</strong> If an experiment breaks, deleting a branch leaves <code>main</code> untouched.
  </p>

  <div class="illus" style="margin:1px 0 4px 0;">
    <img src="{CH2_BRANCH_IMG}" alt="Git branching, stash drawer, and safe undo mechanisms" style="max-height:36mm; width:auto;" />
  </div>

  <div class="sec-row" style="margin:4px 0 3px 0;">
    <h3 class="sec">Starting a Repo &amp; Working on Feature Branches</h3>
    <span class="sec-marks">
      {inline_mark("extra_git_brand.png", "Git", 13, 18)}
      {inline_mark("extra_github_cli.png", "GitHub CLI", 13, 18)}
    </span>
  </div>
  <pre class="code code-tight" style="margin-bottom:4px; line-height:1.34;"><span class="c-cm"># Option A: Start a brand-new local project and publish it</span>
<span class="c-cmd">git init</span>
<span class="c-cmd">gh repo create</span> my-project <span class="c-arg">--public --source=. --push</span>

<span class="c-cm"># Option B: Clone an existing repo and create an isolated work branch</span>
<span class="c-cmd">git clone</span> https://github.com/owner/project.git &amp;&amp; <span class="c-cmd">cd</span> project
<span class="c-cmd">git switch -c</span> feat/user-search     <span class="c-cm"># Modern replacement for git checkout -b</span></pre>

  <h3 class="sec" style="margin:5px 0 3px 0;">Writing Meaningful Commits (Conventional Commits)</h3>
  <p style="font-size:9.2pt; margin-bottom:4px; line-height:1.38;">
    Before committing, inspect edits with <code>git status</code> and <code>git diff</code>. Stage selectively (<code>git add -p</code>) and start commit subjects with an explicit type prefix:
  </p>
  <table class="compact" style="margin-bottom:5px;">
    <thead>
      <tr>
        <th style="width:15%; padding:2.5px 6px;">Prefix</th>
        <th style="width:33%; padding:2.5px 6px;">When to Use</th>
        <th style="width:52%; padding:2.5px 6px;">Example Commit Message</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding:2.5px 6px;"><code>feat:</code></td>
        <td style="padding:2.5px 6px;">Adding a new user-facing capability</td>
        <td style="padding:2.5px 6px;"><code>feat(auth): add password reset email endpoint</code></td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;"><code>fix:</code></td>
        <td style="padding:2.5px 6px;">Fixing a bug or edge case</td>
        <td style="padding:2.5px 6px;"><code>fix(navbar): prevent dropdown overlap on mobile</code></td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;"><code>docs:</code></td>
        <td style="padding:2.5px 6px;">README, guides, or inline docstrings</td>
        <td style="padding:2.5px 6px;"><code>docs: clarify local Docker setup in README</code></td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;"><code>test:</code></td>
        <td style="padding:2.5px 6px;">Adding or updating automated tests</td>
        <td style="padding:2.5px 6px;"><code>test(parser): cover empty CSV input case</code></td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;"><code>refactor:</code></td>
        <td style="padding:2.5px 6px;">Restructuring code without behavior changes</td>
        <td style="padding:2.5px 6px;"><code>refactor(api): extract shared retry helper</code></td>
      </tr>
    </tbody>
  </table>

  <div class="sec-row" style="margin:4px 0 3px 0;">
    <h3 class="sec">Safe Undo Reference (Recover Commits and Edits)</h3>
    <span class="sec-marks">
      {inline_mark("extra_git_brand.png", "Git", 13, 18)}
      {inline_mark("partner_gitlens.png", "GitLens", 12, 42)}
      {inline_mark("partner_github_desktop.png", "GitHub Desktop", 13, 18)}
    </span>
  </div>
  <table class="compact" style="margin-bottom:4px;">
    <thead>
      <tr>
        <th style="width:30%; padding:2.5px 6px;">Situation</th>
        <th style="width:35%; padding:2.5px 6px;">Command</th>
        <th style="width:35%; padding:2.5px 6px;">What It Does</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding:2.5px 6px;">Edited file by mistake (not staged)</td>
        <td style="padding:2.5px 6px;"><code>git restore file.js</code></td>
        <td style="padding:2.5px 6px;">Reverts file to last committed version.</td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;">Staged a file you didn't want yet</td>
        <td style="padding:2.5px 6px;"><code>git restore --staged file.js</code></td>
        <td style="padding:2.5px 6px;">Unstages file while keeping your edits.</td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;">Forgot a file or typo in last commit</td>
        <td style="padding:2.5px 6px;"><code>git commit --amend</code></td>
        <td style="padding:2.5px 6px;">Updates the most recent local commit cleanly.</td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;">Undo last commit, keep edits in editor</td>
        <td style="padding:2.5px 6px;"><code>git reset --soft HEAD~1</code></td>
        <td style="padding:2.5px 6px;">Moves branch pointer back 1 commit safely.</td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;">Need to switch branches mid-work</td>
        <td style="padding:2.5px 6px;"><code>git stash push -m "wip"</code></td>
        <td style="padding:2.5px 6px;">Shelves dirty edits; restore via <code>git stash pop</code>.</td>
      </tr>
      <tr>
        <td style="padding:2.5px 6px;">Accidentally deleted or reset a commit</td>
        <td style="padding:2.5px 6px;"><code>git reflog</code></td>
        <td style="padding:2.5px 6px;">Shows 30+ days of local moves to recover SHAs.</td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide</span>
    <span>Page 3</span>
  </div>
</div>

<!-- ==================== PAGE 4: CHAPTER 3 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Chapter 03</span> &nbsp; The Pull Request Lifecycle</span>
    <span>Collaboration</span>
  </div>

  <h2 class="ch-title">From Fork to Merged Pull Request</h2>
  <p class="lead">
    Because strangers cannot push directly to someone else's <code>main</code> branch, GitHub uses a safe five-step handoff: you fork the project, build your fix on a branch, and send a Pull Request for review.
  </p>

  <div class="illus" style="margin:2px 0 6px 0;">
    <img src="{LIFECYCLE_IMG}" alt="Five-stage Pull Request pipeline" style="max-height:60mm; width:auto;" />
  </div>

  <div class="cols-5" style="margin-bottom:8px; font-size:8.9pt; border-top:1px solid var(--rule); border-bottom:1px solid var(--rule); padding:5px 0;">
    <div><strong style="color:var(--ink);">1. Fork</strong><br/>Copy upstream repo to your GitHub account.</div>
    <div><strong style="color:var(--accent);">2. Branch</strong><br/>Create an isolated lane off updated <code>main</code>.</div>
    <div><strong style="color:var(--ink);">3. Commit</strong><br/>Edit, test locally, and review <code>git diff</code>.</div>
    <div><strong style="color:var(--accent);">4. Open PR</strong><br/>Push to your fork and propose the change.</div>
    <div><strong style="color:var(--green);">5. Merged</strong><br/>CI passes, reviewer approves, lands in <code>main</code>.</div>
  </div>

  <div class="sec-row">
    <h3 class="sec">Step-by-Step Terminal Workflow</h3>
    <span class="sec-marks">
      {inline_mark("extra_git_brand.png", "Git", 13, 18)}
      {inline_mark("extra_github_cli.png", "GitHub CLI", 13, 18)}
      {inline_mark("partner_github.png", "GitHub", 12, 40)}
    </span>
  </div>
  <pre class="code"><span class="c-cm"># 1. Fork the upstream repository and clone your fork locally in one step</span>
<span class="c-cmd">gh repo fork</span> owner/repo <span class="c-arg">--clone</span>
<span class="c-cmd">cd</span> repo

<span class="c-cm"># 2. Verify remotes: "origin" points to your fork, "upstream" points to the original repo</span>
<span class="c-cmd">git remote -v</span>

<span class="c-cm"># 3. Create a descriptive branch for a single issue or feature</span>
<span class="c-cmd">git switch -c</span> fix/handle-empty-search

<span class="c-cm"># 4. Make focused edits, run the project's test suite, and inspect every changed line</span>
<span class="c-cmd">git diff</span>
<span class="c-cmd">git add</span> src/search.ts tests/search.test.ts
<span class="c-cmd">git commit -m</span> <span class="c-arg">"fix(search): return empty array for blank query (#42)"</span>

<span class="c-cm"># 5. Push your branch to your fork ("origin") and open the Pull Request</span>
<span class="c-cmd">git push -u origin</span> fix/handle-empty-search
<span class="c-cmd">gh pr create</span> <span class="c-arg">--web</span></pre>

  <h3 class="sec">Keeping Your Fork Synced Before Starting Any New Branch</h3>
  <pre class="code"><span class="c-cmd">git switch</span> main
<span class="c-cmd">git fetch</span> upstream                       <span class="c-cm"># Download new commits from original repo</span>
<span class="c-cmd">git merge</span> upstream/main                  <span class="c-cm"># Fast-forward your local main</span>
<span class="c-cmd">git push</span> origin main                     <span class="c-cm"># Update your GitHub fork's main</span></pre>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide</span>
    <span>Page 4</span>
  </div>
</div>

<!-- ==================== PAGE 5: CHAPTER 4 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Chapter 04</span> &nbsp; Code Review &amp; Maintainer Expectations</span>
    <span>Collaboration</span>
  </div>

  <h2 class="ch-title">How Maintainers Review Pull Requests (And How to Get Merged)</h2>
  <p class="lead" style="margin-bottom:8px;">
    Maintainers review dozens of PRs a week in limited spare time. The PRs that get merged quickly share four traits: narrow scope, linked context, passing checks, and clear proof of verification.
  </p>

  <div class="cols-2" style="margin-bottom:4px; font-size:9.3pt; line-height:1.4;">
    <div>
      <h3 class="sec" style="margin-top:2px;">What Earns Fast Approvals</h3>
      <ul>
        <li><strong>One issue per PR:</strong> Keep the diff small and directly tied to the ticket.</li>
        <li><strong>Auto-link issues:</strong> Writing <code>Fixes #42</code> or <code>Closes #42</code> closes the issue automatically upon merge.</li>
        <li><strong>Visual or test proof:</strong> Attach before/after screenshots for UI edits, or paste passing test output.</li>
        <li><strong>Follow existing style:</strong> Run the repo's formatter/linter only on files you touched.</li>
      </ul>
    </div>
    <div>
      <h3 class="sec" style="margin-top:2px;">Common Mistakes to Avoid</h3>
      <ul>
        <li><strong>Noisy auto-formatting:</strong> Reformatting 20 untouched files hides your real 5-line bugfix.</li>
        <li><strong>Unverified AI dumps:</strong> Submitting code you haven't run or cannot explain in review.</li>
        <li><strong>Unannounced rewrites:</strong> Ask on an Issue or Discussion before changing core architecture.</li>
        <li><strong>Closing &amp; reopening PRs:</strong> Push review fixes to the <em>same</em> branch instead of opening duplicate PRs.</li>
      </ul>
    </div>
  </div>

  <div class="sec-row" style="margin-top:5px;">
    <h3 class="sec">Template: A Merge-Ready Pull Request Description</h3>
    <span class="sec-marks">{inline_mark("partner_github.png", "GitHub PR Template", 12, 42)}</span>
  </div>
  <pre class="code code-tight"><span class="c-kw">## Summary</span>
Fixes #42. Prevents a crash when submitting an empty query in the search bar.

<span class="c-kw">## Changes Made</span>
- Added early return in `runSearch()` when `query.trim()` is empty (`src/search.ts`).
- Added unit test verifying empty and whitespace-only inputs (`tests/search.test.ts`).

<span class="c-kw">## How I Verified</span>
- Ran `npm test` (38/38 passing) and `npm run lint` locally.
- Manually tested empty search submission in Chrome; attached screenshot below.</pre>

  <h3 class="sec" style="margin-top:5px;">Understanding GitHub's Three Merge Strategies</h3>
  <div class="illus" style="margin:2px 0 5px 0;">
    <img src="{CH4_MERGE_IMG}" alt="Merge Commit vs Squash and Merge vs Rebase and Merge" style="max-height:39mm; width:auto;" />
  </div>
  <table class="compact">
    <thead>
      <tr>
        <th style="width:22%;">Merge Method</th>
        <th style="width:42%;">How It Updates <code>main</code></th>
        <th style="width:36%;">Best Used When</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Merge Commit</strong></td>
        <td>Preserves every individual commit plus one merge bubble commit.</td>
        <td>Long feature branches where intermediate commits have value.</td>
      </tr>
      <tr>
        <td><strong>Squash &amp; Merge</strong></td>
        <td>Combines all your branch commits into a single clean commit on <code>main</code>.</td>
        <td>Default for open-source PRs; keeps <code>main</code> history linear.</td>
      </tr>
      <tr>
        <td><strong>Rebase &amp; Merge</strong></td>
        <td>Replays each branch commit linearly on top of <code>main</code> with no merge bubble.</td>
        <td>Repos enforcing strict linear history with atomic commits.</td>
      </tr>
    </tbody>
  </table>

  <div class="note" style="padding:6px 10px; margin:5px 0; font-size:9.1pt;">
    <strong>Handling "Changes Requested":</strong> Review feedback indicates a maintainer intends to merge the PR after revisions. Address each note locally, commit and push to the <em>same branch</em>, reply briefly on each thread, and click <em>Re-request review</em>.
  </div>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide</span>
    <span>Page 5</span>
  </div>
</div>

<!-- ==================== PAGE 6: CHAPTER 5 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Chapter 05</span> &nbsp; Advanced Git: Conflicts, Rebase &amp; Bisect</span>
    <span>Production Workflows</span>
  </div>

  <h2 class="ch-title">Resolving Merge Conflicts &amp; History Inspection Tools</h2>
  <p class="lead" style="margin-bottom:6px;">
    Once you collaborate with multiple engineers, two PRs will inevitably edit the same lines of code. Knowing how to resolve conflicts, clean commit history, and trace regressions prepares you for production repositories.
  </p>

  <div class="illus" style="margin:2px 0 5px 0;">
    <img src="{CH5_BISECT_IMG}" alt="Three-way conflict resolution and binary search git bisect" style="max-height:42mm; width:auto;" />
  </div>

  <div class="sec-row">
    <h3 class="sec">1. Resolving Merge Conflicts</h3>
    <span class="sec-marks">
      {inline_mark("extra_git_brand.png", "Git", 13, 18)}
      {inline_mark("extra_icon_vscode.png", "VS Code Merge Editor", 13, 18)}
      {inline_mark("partner_gitkraken.png", "GitKraken", 11, 52)}
    </span>
  </div>
  <p style="font-size:9.3pt; margin-bottom:4px;">When another PR merges to <code>main</code> first and touches your file, Git pauses and inserts clear markers showing both versions:</p>
  <pre class="code code-tight"><span class="c-cmd">git fetch</span> upstream &amp;&amp; <span class="c-cmd">git merge</span> upstream/main   <span class="c-cm"># or: git rebase upstream/main</span>

<span class="c-cm"># Edit the conflicted block to keep the intended code and remove marker lines:</span>
&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD (Your branch)
const timeoutMs = 5000;
=======
const timeoutMs = 8000;
&gt;&gt;&gt;&gt;&gt;&gt;&gt; upstream/main (Latest main)

<span class="c-cmd">git add</span> src/config.ts &amp;&amp; <span class="c-cmd">git commit</span>             <span class="c-cm"># (or: git rebase --continue)</span>
<span class="c-cmd">git push</span> origin fix/handle-empty-search</pre>

  <h3 class="sec" style="margin-top:5px;">2. Squashing Messy Commits with Interactive Rebase</h3>
  <p style="font-size:9.3pt; margin-bottom:3px;">If your branch has noisy commits (<code>wip</code>, <code>fix typo</code>), polish them into one clean commit before asking for review:</p>
  <pre class="code code-tight"><span class="c-cmd">git rebase -i</span> HEAD~3       <span class="c-cm"># Keep "pick" on line 1, change lines 2-3 to "squash"</span>
<span class="c-cmd">git push</span> <span class="c-arg">--force-with-lease</span> origin my-branch   <span class="c-cm"># Aborts safely if branch updated</span></pre>

  <h3 class="sec" style="margin-top:5px;">3. History Inspection &amp; Debugging Commands</h3>
  <table class="compact">
    <thead>
      <tr>
        <th style="width:28%;">Command</th>
        <th style="width:72%;">Practical Use</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>git revert &lt;sha&gt;</code></td>
        <td>Creates a <strong>new inverse commit</strong> that safely undoes a bad merge on shared <code>main</code> without rewriting public history.</td>
      </tr>
      <tr>
        <td><code>git cherry-pick &lt;sha&gt;</code></td>
        <td>Copies one specific bugfix commit from another branch onto your current branch (ideal for hotfixes).</td>
      </tr>
      <tr>
        <td><code>git bisect</code></td>
        <td>Binary-searches commit history to pinpoint the exact commit that broke a feature in <code>O(log N)</code> steps (1,000 commits checked in ~10 steps).</td>
      </tr>
      <tr>
        <td><code>git blame file.py</code></td>
        <td>Shows who wrote each line and in which commit or PR so you can check the original reasoning before modifying tricky code.</td>
      </tr>
    </tbody>
  </table>

  <div class="note-neutral" style="padding:6px 10px; margin:5px 0; font-size:9.1pt;">
    <strong>Rule of Thumb for Rewriting History:</strong> Never run <code>rebase</code> or <code>reset</code> on shared branches like <code>main</code> that teammates pull from. Rewrite history only on your own private feature branch before it is merged.
  </div>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide</span>
    <span>Page 6</span>
  </div>
</div>

<!-- ==================== PAGE 7: CHAPTER 6 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Chapter 06</span> &nbsp; High-Level GitHub: CI/CD, Security &amp; Releases</span>
    <span>Production Workflows</span>
  </div>

  <h2 class="ch-title">Automating Quality with GitHub Actions, Governance &amp; Releases</h2>
  <p class="lead" style="margin-bottom:6px;">
    Modern engineering teams use GitHub not just for storage, but as an automated quality gatekeeper. Every Pull Request runs tests, security scanners, and style checks before a human ever reads line one.
  </p>

  <div class="illus" style="margin:2px 0 5px 0;">
    <img src="{CH6_CI_IMG}" alt="GitHub Actions parallel CI runners, branch protection gate, and v1.2.0 release" style="max-height:43mm; width:auto;" />
  </div>

  <div class="sec-row">
    <h3 class="sec">Your First GitHub Actions Workflow (<code>.github/workflows/ci.yml</code>)</h3>
    <span class="sec-marks">
      {inline_mark("extra_github_actions.png", "GitHub Actions", 15, 18)}
      {inline_mark("extra_nodejs_org.png", "Node.js", 14, 18)}
      {inline_mark("extra_python_org.png", "Python", 14, 18)}
      {inline_mark("partner_codecov.png", "Codecov", 11, 44)}
    </span>
  </div>
  <p style="font-size:9.3pt; margin-bottom:4px;">Drop a YAML file inside <code>.github/workflows/</code> and GitHub automatically spins up clean cloud runners on every push and Pull Request:</p>
  <pre class="code code-tight"><span class="c-kw">name:</span> CI
<span class="c-kw">on:</span> [push, pull_request]
<span class="c-kw">jobs:</span>
  <span class="c-kw">test:</span>
    <span class="c-kw">runs-on:</span> ubuntu-latest
    <span class="c-kw">steps:</span>
      - <span class="c-kw">uses:</span> actions/checkout@v4
      - <span class="c-kw">uses:</span> actions/setup-node@v4
        <span class="c-kw">with:</span> {{ node-version: 22, cache: 'npm' }}
      - <span class="c-kw">run:</span> npm ci &amp;&amp; npm run lint &amp;&amp; npm test</pre>

  <div class="sec-row">
    <h3 class="sec">Production Repository Controls &amp; Governance</h3>
    <span class="sec-marks">
      {inline_mark("partner_github.png", "GitHub", 11, 38)}
      {inline_mark("partner_sentry.png", "Sentry", 11, 42)}
      {inline_mark("partner_travis_ci.png", "Travis CI", 12, 42)}
    </span>
  </div>
  <table class="compact">
    <thead>
      <tr>
        <th style="width:26%;">Feature</th>
        <th style="width:74%;">How Maintainers Use It in Production</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Branch Protection</strong></td>
        <td>Blocks direct pushes to <code>main</code>, requires 1+ approving review, and enforces passing CI checks before merging is allowed.</td>
      </tr>
      <tr>
        <td><strong><code>CODEOWNERS</code></strong></td>
        <td>File in <code>.github/CODEOWNERS</code> that auto-assigns domain experts whenever specific folders (e.g., <code>/auth/</code>) are edited.</td>
      </tr>
      <tr>
        <td><strong>Dependabot &amp; Secret Scan</strong></td>
        <td>Auto-opens PRs to patch vulnerable dependencies and alerts immediately if an API key is accidentally committed.</td>
      </tr>
      <tr>
        <td><strong>Issue &amp; PR Templates</strong></td>
        <td>Structured forms in <code>.github/ISSUE_TEMPLATE/</code> so bug reports include reproduction steps, OS, and logs.</td>
      </tr>
    </tbody>
  </table>

  <div class="sec-row">
    <h3 class="sec">Semantic Versioning (SemVer) &amp; Publishing Releases</h3>
    <span class="sec-marks">
      {inline_mark("extra_git_brand.png", "Git Tags", 13, 18)}
      {inline_mark("extra_github_cli.png", "gh CLI Releases", 13, 18)}
    </span>
  </div>
  <p style="font-size:9.3pt; margin-bottom:4px;">Releases freeze a specific commit with a version tag (<code>MAJOR.MINOR.PATCH</code>, e.g., <code>v2.4.1</code>) and attach compiled binaries or release notes:</p>
  <pre class="code code-tight"><span class="c-cm"># MAJOR (breaking change) . MINOR (backward-compatible feature) . PATCH (bugfix)</span>
<span class="c-cmd">git tag -a</span> v1.2.0 <span class="c-arg">-m</span> "Release v1.2.0: add dark mode export"
<span class="c-cmd">git push</span> origin v1.2.0
<span class="c-cmd">gh release create</span> v1.2.0 <span class="c-arg">--generate-notes</span>    <span class="c-cm"># Generates changelog from merged PRs</span></pre>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide</span>
    <span>Page 7</span>
  </div>
</div>

<!-- ==================== PAGE 8: CHAPTER 7 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Chapter 07</span> &nbsp; Open-Source Contribution Playbook</span>
    <span>Open Source</span>
  </div>

  <h2 class="ch-title">Finding Active Repositories &amp; Building Maintainer Trust</h2>
  <p class="lead">
    The primary barrier for first-time contributors is rarely writing code; it is picking an active project whose maintainers review and merge external PRs.
  </p>

  <div class="cols-2" style="align-items:center; margin-bottom:6px;">
    <div class="illus" style="margin:0;">
      <img src="{LADDER_IMG}" alt="Four-tier open source progression ladder" style="max-height:72mm; width:auto;" />
    </div>
    <div style="font-size:9.4pt;">
      <p><strong>Stage 1: Documentation &amp; Reproduction:</strong> Fix unclear setup instructions, clarify edge cases, or add missing tests while learning the codebase.</p>
      <p><strong>Stage 2: Scoped Bugfixes:</strong> Tackle labeled <code>good first issue</code> bugs with clean unit tests.</p>
      <p><strong>Stage 3: Feature PRs:</strong> Implement requested enhancements after aligning on design in the issue thread.</p>
      <p style="margin-bottom:0;"><strong>Stage 4: Ecosystem &amp; Maintainership:</strong> Help triage issues, review peer PRs, and apply to programs such as <strong>GSoC</strong>, <strong>MLH Fellowship</strong>, or maintainer teams.</p>
    </div>
  </div>

  <div class="brand-strip" style="margin: 2px 0 6px 0;">
    {chip("extra_gsoc_sun.png", "Google Summer of Code", 18, 14)}
    {chip("extra_mlh_org.png", "Fellowship", 34, 13)}
    {chip("extra_opensource_org.png", "Open Source Initiative", 18, 13)}
    {chip("extra_github_community_exchange.png", "GitHub Community Exchange", 18, 13)}
    {chip("extra_python_org.png", "Python", 18, 13)}
    {chip("extra_nodejs_org.png", "Node.js", 18, 13)}
  </div>

  <h3 class="sec">The 60-Second Repo Health Checklist (Before Writing Any Code)</h3>
  <table>
    <thead>
      <tr>
        <th style="width:28%;">Signal to Inspect</th>
        <th style="width:36%;">Healthy Green Flag</th>
        <th style="width:36%;">Warning Red Flag</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Last Commit &amp; Merged PRs</strong></td>
        <td>Commits within 14–30 days; external PRs merged recently.</td>
        <td>Last commit &gt;6 months ago or 50+ ignored open PRs.</td>
      </tr>
      <tr>
        <td><strong>Contributor Docs</strong></td>
        <td>Clear <code>CONTRIBUTING.md</code> and reproducible local test command.</td>
        <td>No build instructions or broken setup scripts.</td>
      </tr>
      <tr>
        <td><strong>Issue Activity</strong></td>
        <td>Unclaimed <code>good first issue</code> or <code>help wanted</code> labels.</td>
        <td>Someone already opened an active PR linked to the issue.</td>
      </tr>
    </tbody>
  </table>

  <div class="sec-row">
    <h3 class="sec">Search Queries on GitHub.com &amp; <code>gh</code> CLI</h3>
    <span class="sec-marks">
      {inline_mark("extra_github_cli.png", "GitHub CLI", 13, 18)}
      {inline_mark("partner_github.png", "GitHub Search", 11, 38)}
    </span>
  </div>
  <pre class="code"><span class="c-cm"># Paste into github.com/search to find active beginner issues in your language:</span>
is:issue is:open label:"good first issue" language:TypeScript pushed:&gt;2026-01-01 no:assignee

<span class="c-cm"># Or search right from your terminal with GitHub CLI:</span>
<span class="c-cmd">gh search issues</span> <span class="c-arg">--state=open --label="good first issue" --language=Python --sort=updated</span></pre>

  <div class="note-neutral">
    <strong>Issue Claiming Note:</strong> Instead of commenting <em>"Assign me please"</em>, reproduce the bug first and write: <em>"Hello, I reproduced this locally and traced it to <code>path/to/file</code>. Happy to open a PR fixing this and adding a test if that approach works for you."</em>
  </div>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide</span>
    <span>Page 8</span>
  </div>
</div>

<!-- ==================== PAGE 9: REFERENCE CHEAT SHEET ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="ch-num">Appendix</span> &nbsp; Desk Reference &amp; Command Cheat Sheet</span>
    <span>Print &amp; Pin</span>
  </div>

  <h2 class="ch-title">Complete Git &amp; GitHub CLI (<code>gh</code>) Quick Reference</h2>
  <p class="lead" style="margin-bottom:6px;">
    Print this final sheet and keep it next to your keyboard. Every essential command from your first clone to advanced debugging lives on one page.
  </p>

  <div class="brand-strip" style="margin: 0 0 8px 0;">
    {chip("extra_git_brand.png", "Git Engine", 18, 13)}
    {chip("extra_github_cli.png", "GitHub CLI (gh)", 18, 13)}
    {chip("extra_icon_github.png", "GitHub", 18, 13)}
    {chip("extra_github_actions.png", "GitHub Actions", 18, 13)}
    {chip("extra_icon_vscode.png", "VS Code", 18, 13)}
    {chip("partner_github_desktop.png", "GitHub Desktop", 18, 13)}
  </div>

  <div class="cols-2" style="gap:14px;">
    <div>
      <h3 class="sec" style="margin-top:2px;">1. Setup &amp; Cloning</h3>
      <pre class="code" style="font-size:8.4pt; padding:7px 9px;"><span class="c-cmd">gh auth login</span>                 <span class="c-cm"># Sign in once</span>
<span class="c-cmd">gh repo fork</span> org/repo <span class="c-arg">--clone</span> <span class="c-cm"># Fork + clone</span>
<span class="c-cmd">git clone</span> &lt;url&gt;               <span class="c-cm"># Clone a repo</span>
<span class="c-cmd">git remote -v</span>                 <span class="c-cm"># Check remotes</span></pre>

      <h3 class="sec">2. Branching &amp; Committing</h3>
      <pre class="code" style="font-size:8.4pt; padding:7px 9px;"><span class="c-cmd">git switch -c</span> fix/my-bug      <span class="c-cm"># New branch</span>
<span class="c-cmd">git status</span>                    <span class="c-cm"># Modified files</span>
<span class="c-cmd">git diff</span>                      <span class="c-cm"># Review edits</span>
<span class="c-cmd">git add -p</span>                    <span class="c-cm"># Stage hunks</span>
<span class="c-cmd">git commit -m</span> <span class="c-arg">"fix: reason"</span>   <span class="c-cm"># Save commit</span>
<span class="c-cmd">git push -u origin</span> fix/my-bug <span class="c-cm"># Push branch</span></pre>

      <h3 class="sec">3. Pull Requests &amp; Fork Sync</h3>
      <pre class="code" style="font-size:8.4pt; padding:7px 9px;"><span class="c-cmd">gh pr create</span> <span class="c-arg">--web</span>            <span class="c-cm"># Open PR in UI</span>
<span class="c-cmd">gh pr status</span>                  <span class="c-cm"># Check PR &amp; CI</span>
<span class="c-cmd">gh pr checkout</span> 123            <span class="c-cm"># Pull PR #123</span>
<span class="c-cmd">git fetch</span> upstream            <span class="c-cm"># Pull upstream</span>
<span class="c-cmd">git merge</span> upstream/main       <span class="c-cm"># Sync branch</span>
<span class="c-cmd">gh repo sync</span>                  <span class="c-cm"># Sync fork main</span></pre>
    </div>

    <div>
      <h3 class="sec" style="margin-top:2px;">4. Inspecting &amp; Undoing Safely</h3>
      <pre class="code" style="font-size:8.4pt; padding:7px 9px;"><span class="c-cmd">git log --oneline --graph</span>     <span class="c-cm"># Visual log</span>
<span class="c-cmd">git restore</span> file.txt          <span class="c-cm"># Discard edit</span>
<span class="c-cmd">git restore --staged</span> f.txt    <span class="c-cm"># Unstage file</span>
<span class="c-cmd">git commit --amend</span>            <span class="c-cm"># Fix last msg</span>
<span class="c-cmd">git reset --soft HEAD~1</span>       <span class="c-cm"># Undo commit</span>
<span class="c-cmd">git stash push</span> / <span class="c-cmd">pop</span>          <span class="c-cm"># Shelve edits</span></pre>

      <h3 class="sec">5. History &amp; Debugging Tools</h3>
      <pre class="code" style="font-size:8.4pt; padding:7px 9px;"><span class="c-cmd">git rebase -i</span> HEAD~3          <span class="c-cm"># Squash commits</span>
<span class="c-cmd">git push --force-with-lease</span>   <span class="c-cm"># Safe force push</span>
<span class="c-cmd">git cherry-pick</span> &lt;sha&gt;         <span class="c-cm"># Copy 1 commit</span>
<span class="c-cmd">git revert</span> &lt;sha&gt;              <span class="c-cm"># Safe public undo</span>
<span class="c-cmd">git bisect start</span>              <span class="c-cm"># Hunt bad commit</span>
<span class="c-cmd">git reflog</span>                    <span class="c-cm"># Recover commits</span></pre>

      <h3 class="sec">6. Tags, Releases &amp; CI</h3>
      <pre class="code" style="font-size:8.4pt; padding:7px 9px;"><span class="c-cmd">git tag -a</span> v1.0 <span class="c-arg">-m</span> "Release"  <span class="c-cm"># Annotated tag</span>
<span class="c-cmd">git push origin</span> v1.0          <span class="c-cm"># Push tag</span>
<span class="c-cmd">gh release create</span> v1.0        <span class="c-cm"># Publish release</span>
<span class="c-cmd">gh run watch</span>                  <span class="c-cm"># Watch Actions CI</span></pre>
    </div>
  </div>

  <div class="note-neutral" style="margin-top:10px;">
    <strong>Pre-PR 5-Point Check Before Every Push:</strong> &nbsp; (1) On a dedicated branch off fresh <code>main</code> &nbsp;·&nbsp; (2) <code>git diff</code> has zero unrelated edits or secrets &nbsp;·&nbsp; (3) Tests and linter pass locally &nbsp;·&nbsp; (4) PR links <code>Fixes #issue</code> &nbsp;·&nbsp; (5) Screenshot or test output attached.
  </div>

  <div class="foot-bar">
    <span>Git and GitHub Field Guide · Universal Print Edition</span>
    <span>Page 9</span>
  </div>
</div>

</body>
</html>
"""

if "<svg" in HTML.lower():
    raise RuntimeError("Forbidden <svg tag detected in HTML output")

import re
_clean_scan = HTML.replace("<!DOCTYPE html>", "").replace("!important", "")
AI_SLOP_RE = re.compile(r"(\u2014|!|\b(?:mastering|unlock|seamless|elevate|superpower|delve|game[- ]changer)\b)", re.I)
slop_hits = AI_SLOP_RE.findall(_clean_scan)
print("AI-slop hits:", sorted(set(slop_hits)))

HTML_OUT.write_text(HTML, encoding="utf-8")
PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
print("Wrote HTML:", HTML_OUT)

chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cmd = [
    chrome,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={PDF_OUT}",
    HTML_OUT.as_uri(),
]
res = subprocess.run(cmd, capture_output=True, text=True)
print("Chrome exit:", res.returncode)
if PDF_OUT.exists():
    if MIRROR_DIR:
        mirror_path = Path(MIRROR_DIR) / PDF_OUT.name
        mirror_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PDF_OUT, mirror_path)
    print("PDF exists:", PDF_OUT.exists(), "size:", PDF_OUT.stat().st_size)

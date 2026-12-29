import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
HTML_OUT = ROOT / "src" / "github_student_benefits_guide.html"
PDF_OUT = ROOT / "guides" / "GitHub_Student_Benefits_Guide.pdf"
MIRROR_DIR = os.environ.get("PDF_MIRROR_DIR")

COVER_IMG = "../assets/student_cover_white.png"
FLOW_IMG = "../assets/verification_flow_white.png"
ROADMAP_IMG = "../assets/student_roadmap_white.png"

SPECIAL_SLUGS = {
    "Microsoft Azure (13-17)": "microsoft_azure_for_ages_13_17",
}


def partner_slug(name: str) -> str:
    if name in SPECIAL_SLUGS:
        return SPECIAL_SLUGS[name]
    norm = name.replace("é", "e").lower()
    return re.sub(r"[^a-z0-9]+", "_", norm).strip("_")


def logo_src(filename: str) -> str:
    p = ASSETS / "logos" / filename
    if not p.exists():
        raise FileNotFoundError(f"Missing logo asset: {p}")
    return f"../assets/logos/{filename}"


def partner_src(name: str) -> str:
    return logo_src(f"partner_{partner_slug(name)}.png")


def logo_row(files_and_widths: list[tuple[str, int]], h: int = 13) -> str:
    imgs = []
    for fname, max_w in files_and_widths:
        imgs.append(
            f'<img src="{logo_src(fname)}" alt="{fname}" '
            f'style="height:{h}px; max-width:{max_w}px; width:auto; object-fit:contain; display:block;" />'
        )
    return '<div class="logo-row">' + "".join(imgs) + "</div>"


def p_badge_cell(title: str, logos: list[tuple[str, int]], h: int = 12) -> str:
    return f'<div class="p-cell"><div><strong>{title}</strong></div>{logo_row(logos, h=h)}</div>'


# Verified live 83 partners extracted from https://education.github.com/pack (Dec 29, 2026)
ALL_83_PARTNERS = sorted([
    ".TECH", "1Password", "Adafruit", "AlgoExpert", "Appfigures", "Appwrite", "Arduino",
    "AstraSecurity", "Blackfire", "Blockchair", "Boot.dev", "Bootstrap Studio", "BrowserStack",
    "Camber", "CARTO", "Clerk", "Codecov", "Codedex", "CodeScene", "ConfigCat", "Dashlane",
    "DataCamp", "Datadog", "Deepnote", "DeepScan", "DevCycle", "Doppler", "Educative",
    "FrontendMasters", "GitHub", "GitHub Campus Experts", "GitHub Codespaces", "GitHub Copilot",
    "GitHub Desktop", "GitHub Pages", "GitKraken", "GitLens", "GoRails", "HazeOver", "Heroku",
    "Honeybadger", "Icons8", "IconScout", "Imgbot", "InterviewCake", "JetBrains", "LambdaTest",
    "LocalStack", "Microsoft 365", "Microsoft Azure", "Microsoft Azure (13-17)",
    "Microsoft Visual Studio Dev Essentials", "MongoDB", "Name.com", "Namecheap", "New Relic",
    "Notion", "Notion Template Collection", "Octicons", "Pageclip", "POEditor", "Polypane",
    "PomoDone", "PopSQL", "Requestly", "Scrimba", "Sentry", "SimpleAnalytics", "SQLGate",
    "Stripe", "SymfonyCasts", "Termius", "Testmail", "Themeisle", "ToDiagram", "Tower",
    "Travis CI", "Vaadin", "Visme", "Visual Studio Code", "WorkingCopy", "Xojo", "Zyte"
], key=lambda s: s.lower())

checklist_cols = [[], [], []]
per_col = (len(ALL_83_PARTNERS) + 2) // 3
for idx, name in enumerate(ALL_83_PARTNERS):
    src = partner_src(name)
    checklist_cols[idx // per_col].append(
        f'<li><span class="chk">&#9744;</span>'
        f'<span class="chk-ic"><img src="{src}" alt="{name}" /></span>'
        f'<span class="chk-lbl">{idx + 1}. {name}</span></li>'
    )

CHECKLIST_HTML = (
    "<div class='cols-3' style='gap:9px; font-size:7.9pt; line-height:1.25;'>"
    + "".join(f"<ul class='chk-list'>{''.join(col)}</ul>" for col in checklist_cols)
    + "</div>"
)

COVER_WALL_LOGOS = [
    ("partner_github.png", "GitHub", 48),
    ("partner_github_copilot.png", "Copilot", 20),
    ("partner_microsoft_azure.png", "Azure", 54),
    ("partner_jetbrains.png", "JetBrains", 54),
    ("partner_visual_studio_code.png", "VS Code", 20),
    ("partner_heroku.png", "Heroku", 46),
    ("partner_mongodb.png", "MongoDB", 54),
    ("partner_appwrite.png", "Appwrite", 54),
    ("partner_namecheap.png", "Namecheap", 54),
    ("partner_name_com.png", "Name.com", 20),
    ("partner_datadog.png", "Datadog", 48),
    ("partner_sentry.png", "Sentry", 48),
    ("partner_stripe.png", "Stripe", 40),
    ("partner_notion.png", "Notion", 20),
    ("partner_datacamp.png", "DataCamp", 52),
    ("partner_1password.png", "1Password", 56),
]

COVER_WALL_HTML = (
    '<div class="logo-wall">'
    + "".join(
        f'<div class="wall-tile"><img src="{logo_src(f)}" alt="{alt}" style="max-width:{mw}px;" /></div>'
        for f, alt, mw in COVER_WALL_LOGOS
    )
    + "</div>"
)

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>GitHub Student Benefits and Developer Pack: Complete Guide</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 9mm 10mm 10mm 10mm;
    background: #FFFFFF;
  }}

  :root {{
    --bg: #FFFFFF;
    --ink: #111827;
    --body: #1F2937;
    --muted: #4B5563;
    --subtle: #6B7280;
    --rule: #E5E7EB;
    --surface: #F7F8FA;
    --accent: #047857;
    --accent-soft: #ECFDF5;
    --blue: #1D4ED8;
    --blue-soft: #EEF2FF;
    --amber: #92400E;
    --amber-soft: #FBF3DB;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}

  html, body {{
    background: #FFFFFF;
    color: var(--body);
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Avenir Next", "Helvetica Neue", sans-serif;
    font-size: 9.8pt;
    line-height: 1.44;
    font-variant-numeric: tabular-nums;
  }}

  a {{
    color: var(--blue);
    text-decoration: underline;
    text-underline-offset: 2px;
  }}

  .page {{
    width: 190mm;
    height: 277mm;
    padding: 0;
    background: #FFFFFF;
    page-break-after: always;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .page:last-child {{
    page-break-after: auto;
  }}

  .top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.4px solid var(--ink);
    padding-bottom: 5px;
    margin-bottom: 9px;
    font-size: 8.5pt;
    font-weight: 600;
    color: var(--subtle);
  }}
  .top-bar .sec-num {{
    color: var(--accent);
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }}

  .foot-bar {{
    margin-top: auto;
    padding-top: 6px;
    border-top: 1px solid var(--rule);
    display: flex;
    justify-content: space-between;
    font-size: 8.4pt;
    color: var(--subtle);
  }}

  .cover-eyebrow {{
    font-size: 8.8pt;
    font-weight: 700;
    letter-spacing: 0.06em;
    color: var(--accent);
    margin-bottom: 7px;
  }}
  .cover-h1 {{
    font-size: 30pt;
    line-height: 1.05;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--ink);
    margin-bottom: 9px;
  }}
  .cover-deck {{
    font-size: 10.6pt;
    line-height: 1.46;
    color: var(--muted);
    max-width: 175mm;
    margin-bottom: 8px;
  }}

  h2.title {{
    font-size: 17.2pt;
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--ink);
    margin-bottom: 4px;
  }}
  p.lead {{
    font-size: 9.7pt;
    line-height: 1.42;
    color: var(--muted);
    margin-bottom: 8px;
  }}
  h3.sub {{
    font-size: 10.8pt;
    font-weight: 700;
    color: var(--ink);
    margin-top: 8px;
    margin-bottom: 5px;
    padding-bottom: 2px;
    border-bottom: 1px solid var(--rule);
  }}

  p {{
    margin-bottom: 5px;
  }}

  code {{
    font-family: "SF Mono", "JetBrains Mono", Menlo, monospace;
    font-size: 8.6pt;
    background: var(--surface);
    color: var(--ink);
    padding: 1px 4px;
    border-radius: 3px;
    border: 0.8px solid var(--rule);
  }}

  .note {{
    background: var(--surface);
    border-left: 3.5px solid var(--accent);
    border-top: 0.8px solid var(--rule);
    border-right: 0.8px solid var(--rule);
    border-bottom: 0.8px solid var(--rule);
    border-radius: 0 5px 5px 0;
    padding: 7px 10px;
    margin: 6px 0 6px 0;
    font-size: 9.1pt;
    line-height: 1.4;
    color: var(--ink);
  }}

  .note-amber {{
    background: var(--amber-soft);
    border-left: 3.5px solid var(--amber);
    border-top: 0.8px solid #E5D6B3;
    border-right: 0.8px solid #E5D6B3;
    border-bottom: 0.8px solid #E5D6B3;
    border-radius: 0 5px 5px 0;
    padding: 7px 10px;
    margin: 6px 0 6px 0;
    font-size: 9.1pt;
    line-height: 1.4;
    color: var(--ink);
  }}

  .cols-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 11px;
  }}
  .cols-3 {{
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 9px;
  }}
  .cols-4 {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
  }}

  .kpi-card {{
    border: 1px solid var(--rule);
    background: var(--surface);
    border-radius: 6px;
    padding: 8px 9px;
  }}
  .kpi-val {{
    font-size: 13pt;
    font-weight: 800;
    color: var(--ink);
    line-height: 1.15;
    margin-bottom: 2px;
  }}
  .kpi-lbl {{
    font-size: 8.2pt;
    color: var(--muted);
    line-height: 1.25;
  }}

  .card {{
    border: 1px solid var(--rule);
    background: #FFFFFF;
    border-radius: 6px;
    padding: 8px 10px;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 4px 0 7px 0;
    font-size: 8.85pt;
  }}
  th {{
    background: var(--surface);
    color: var(--ink);
    font-weight: 700;
    text-align: left;
    padding: 4.5px 6px;
    border-top: 1.2px solid var(--ink);
    border-bottom: 1.2px solid var(--ink);
  }}
  td {{
    padding: 4.5px 6px;
    border-bottom: 1px solid var(--rule);
    vertical-align: top;
    line-height: 1.36;
  }}
  tr:last-child td {{
    border-bottom: 1.2px solid var(--ink);
  }}

  .illus {{
    background: #FFFFFF;
    text-align: center;
    margin: 4px 0 6px 0;
  }}
  .illus img {{
    display: block;
    margin: 0 auto;
    max-width: 100%;
    height: auto;
    background: #FFFFFF;
  }}

  .tag {{
    display: inline-block;
    font-size: 7.4pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 3px;
    letter-spacing: 0.02em;
  }}
  .tag-green {{ background: var(--accent-soft); color: var(--accent); }}
  .tag-blue {{ background: var(--blue-soft); color: var(--blue); }}
  .tag-amber {{ background: var(--amber-soft); color: var(--amber); }}

  ul {{
    margin: 3px 0 6px 0;
    padding-left: 16px;
  }}
  li {{
    margin-bottom: 3px;
  }}
  ul.chk-list {{
    list-style: none;
    padding-left: 0;
    margin: 0;
  }}
  ul.chk-list li {{
    display: flex;
    align-items: center;
    gap: 4px;
    margin-bottom: 1.5px;
    border-bottom: 0.6px dotted var(--rule);
    padding-bottom: 1.5px;
  }}
  .chk {{
    color: var(--subtle);
    font-size: 8.4pt;
    flex-shrink: 0;
  }}
  .chk-ic {{
    width: 24px;
    height: 11.5px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .chk-ic img {{
    max-width: 24px;
    max-height: 11px;
    width: auto;
    height: auto;
    object-fit: contain;
    display: block;
  }}
  .chk-lbl {{
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}

  /* Cover Wall & Table Partner Logos */
  .logo-wall {{
    display: grid;
    grid-template-columns: repeat(8, 1fr);
    gap: 5px;
    margin: 4px 0 8px 0;
  }}
  .wall-tile {{
    border: 0.75px solid var(--rule);
    border-radius: 4px;
    background: #FFFFFF;
    height: 22px;
    padding: 2px 4px;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .wall-tile img {{
    max-height: 14px;
    width: auto;
    height: auto;
    object-fit: contain;
    display: block;
  }}
  .p-cell {{
    display: flex;
    flex-direction: column;
    gap: 2.5px;
  }}
  .logo-row {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 6px;
  }}
  .sub-flex {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 6px;
    margin-bottom: 4px;
    padding-bottom: 2px;
    border-bottom: 1px solid var(--rule);
  }}
  .sub-flex h3.sub {{
    margin: 0;
    padding: 0;
    border-bottom: none;
  }}
  .card-head-flex {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 4px;
  }}
  table.dense th, table.dense td {{
    padding: 3.1px 5px;
    font-size: 8.45pt;
    line-height: 1.29;
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER ==================== -->
<div class="page">
  <div style="display:flex; justify-content:space-between; border-top:2.5px solid var(--ink); border-bottom:1px solid var(--ink); padding:6px 0; margin-bottom:15px; font-size:8.6pt; font-weight:700;">
    <span>GITHUB EDUCATION STUDENT HANDBOOK</span>
    <span style="color:var(--subtle); font-weight:500;">COPILOT STUDENT · 83 PACK OFFERS · CAMPUS PROGRAMS</span>
  </div>

  <p class="cover-eyebrow">VERIFICATION · CLOUD CREDITS · DOMAINS · IDES · CERTIFICATIONS</p>
  <h1 class="cover-h1">GitHub Student Benefits<br/>&amp; Developer Pack.</h1>
  <p class="cover-deck">
    A print-ready reference to qualifying for GitHub Education, activating free GitHub Pro and Copilot Student, claiming all 83 live partner tools from education.github.com/pack, earning certifications, and joining Campus Experts.
  </p>

  {COVER_WALL_HTML}

  <div class="illus" style="margin: 2px 0 6px 0;">
    <img src="{COVER_IMG}" alt="Isometric diagram of student developer toolkit" style="max-height: 92mm; width: auto;" />
  </div>

  <div style="margin-top:auto;">
    <div style="font-size:8.5pt; font-weight:700; color:var(--accent); margin-bottom:5px;">VERIFIED ACCOUNT QUOTAS &amp; PACK SCOPE (GITHUB EDUCATION)</div>
    <div class="cols-4" style="margin-bottom:10px;">
      <div class="kpi-card">
        <div class="kpi-val">$0 / mo</div>
        <div class="kpi-lbl">GitHub Pro + Copilot Student (unlimited completions &amp; AI credits)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">180 hrs</div>
        <div class="kpi-lbl">Codespaces core-hrs/mo + 20 GB storage &amp; 3,000 Actions min/mo</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">83 Offers</div>
        <div class="kpi-lbl">Live verified partner grants listed on education.github.com/pack</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">$412+</div>
        <div class="kpi-lbl">Core cloud credits ($100 Azure 18+ &amp; $13/mo x 24mo Heroku)</div>
      </div>
    </div>

    <div class="cols-2" style="border-top:1.4px solid var(--ink); padding-top:8px; font-size:9pt; line-height:1.4;">
      <div>
        <p style="margin-bottom:2px;"><strong>Sections 1 to 3:</strong> Core account benefits, step-by-step approval workflow (ID, email, 2FA, rejection fixes), and Cloud / Domains / Database grants.</p>
      </div>
      <div>
        <p style="margin-bottom:2px;"><strong>Sections 4 to 7:</strong> All IDEs, DevTools, Security, Learning &amp; IoT offers, GitHub Foundations vouchers, Campus Experts, and a printable 83-partner checklist.</p>
      </div>
    </div>
  </div>
</div>

<!-- ==================== PAGE 2: CORE GITHUB STUDENT BENEFITS ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 01</span> &nbsp; Core GitHub Platform Benefits &amp; Experiences</span>
    <span>Included on Approval</span>
  </div>

  <h2 class="title">What Your Personal GitHub Account Receives First</h2>
  <p class="lead">
    Once your GitHub Education application is approved at <a href="https://github.com/settings/education/benefits">github.com/settings/education/benefits</a>, native platform upgrades attach automatically without entering a credit card.
  </p>

  <table class="dense">
    <thead>
      <tr>
        <th style="width:25%;">Benefit</th>
        <th style="width:35%;">Exact Student Allocation</th>
        <th style="width:40%;">Where You Use It</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("GitHub Pro", [("extra_icon_github.png", 16), ("partner_github.png", 40)], h=12)}</td>
        <td>Free while enrolled (highlights badge + unlimited public/private repos).</td>
        <td>Protected branches, <code>CODEOWNERS</code>, required reviewers, draft PRs, wiki on private repos, and repository insights.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("GitHub Copilot Student", [("partner_github_copilot.png", 20), ("extra_github_copilot_glow.png", 18)], h=13)}</td>
        <td>Unlimited inline completions &amp; next-edit suggestions + monthly GitHub AI Credits + limited chat/agent (auto model selection).</td>
        <td>Activate at <a href="https://github.com/settings/copilot">github.com/settings/copilot</a> inside VS Code, JetBrains IDEs, Neovim, or GitHub CLI.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("GitHub Codespaces", [("partner_github_codespaces.png", 20), ("extra_icon_codespaces.png", 18)], h=13)}</td>
        <td><strong>180 core-hours/month</strong> plus <strong>20 GB storage/month</strong> at Pro limits.</td>
        <td>Launch full cloud Linux devcontainers in a browser when working from low-RAM laptops or lab PCs.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("GitHub Actions", [("extra_github_actions.png", 18)], h=13)}</td>
        <td><strong>3,000 CI/CD minutes/month</strong> plus <strong>2 GB</strong> GitHub Packages storage.</td>
        <td>Run automated unit tests, linters, Docker builds, and releases across private coursework repos.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("GitHub Pages", [("partner_github_pages.png", 18)], h=14)}</td>
        <td>1 personal/org site (<code>user.github.io</code>) + unlimited project sites.</td>
        <td>Host static portfolios, project documentation, and class demos with HTTPS on custom student domains.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("GitHub Desktop &amp; CLI", [("partner_github_desktop.png", 18), ("extra_github_cli.png", 18)], h=13)}</td>
        <td>Free official GUI (<a href="https://desktop.github.com/">desktop.github.com</a>) &amp; CLI (<a href="https://cli.github.com/">cli.github.com</a>).</td>
        <td>Manage forks, PRs, Actions logs, and releases cleanly from desktop or terminal.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:6px;">GitHub Education Experiences (Curated Multi-Tool Starter Bundles)</h3>
  <p style="font-size:9.1pt; margin-bottom:5px;">Inside <a href="https://education.github.com/pack">education.github.com/pack</a>, GitHub pairs relevant Pack offers together with guided primers:</p>
  <div class="cols-2">
    <div class="card" style="padding:7px 9px;">
      <div class="card-head-flex">
        <span style="font-weight:700; color:var(--ink);">Foundational Coding &amp; Workflow Bundles</span>
        {logo_row([("extra_icon_vscode.png", 14), ("extra_icon_opensource.png", 14)], h=12)}
      </div>
      <ul style="font-size:8.7pt; margin-bottom:0;">
        <li><strong>Intro to Copilot:</strong> GitHub Copilot Student + Codespaces + VS Code templates.</li>
        <li><strong>Intro to GitHub Flow:</strong> Branching, commits, and Pull Requests using <code>/experiences/intro_to_github</code>.</li>
        <li><strong>LaunchPad Profile README:</strong> Portfolio layout and custom profile repository templates.</li>
        <li><strong>Intro to Open Source:</strong> Issue discovery, repository vocabulary, and contributor pathways.</li>
      </ul>
    </div>
    <div class="card" style="padding:7px 9px;">
      <div class="card-head-flex">
        <span style="font-weight:700; color:var(--ink);">Specialization &amp; Career Tracks</span>
        {logo_row([("extra_github_foundations_badge.png", 16), ("extra_icon_datacamp.png", 14)], h=13)}
      </div>
      <ul style="font-size:8.7pt; margin-bottom:0;">
        <li><strong>GitHub Foundations Certification:</strong> DataCamp prep track + Azure + exam voucher guides.</li>
        <li><strong>ML &amp; Data Science / Intro to Web Dev / Mobile App Dev:</strong> Language-specific Pack activation kits.</li>
        <li><strong>AI Prompt Engineering &amp; Tech Writing:</strong> Documentation and prompt structuring workflows.</li>
        <li><strong>Virtual Event Kit:</strong> Name.com, Namecheap, Azure, and Notion tools for running hackathons.</li>
      </ul>
    </div>
  </div>

  <div class="note">
    <strong>Activation Note:</strong> GitHub Pro and increased Actions/Codespaces quotas activate on your account automatically upon Education approval. Partner offers (JetBrains, Namecheap, Heroku, Azure, Copilot Student) require clicking the claim flow from the verified Student Developer Pack portal or signing in via GitHub OAuth on the partner site.
  </div>

  <div class="foot-bar">
    <span>GitHub Student Benefits and Developer Pack Guide</span>
    <span>Page 2</span>
  </div>
</div>

<!-- ==================== PAGE 3: VERIFICATION WALKTHROUGH ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 02</span> &nbsp; Application &amp; Verification Rules</span>
    <span>Approval Guide</span>
  </div>

  <h2 class="title">Qualifying and Getting Approved on Your First Attempt</h2>
  <p class="lead">
    Most rejections come from mismatched billing names, unverified institutional emails, or cropped screenshots. Following GitHub Education's exact verification rules avoids multi-week support queues.
  </p>

  <div class="illus" style="margin:2px 0 4px 0;">
    <img src="{FLOW_IMG}" alt="Four-step student verification pipeline" style="max-height:58mm; width:auto;" />
  </div>

  <div class="cols-4" style="font-size:8.6pt; border-top:1px solid var(--rule); border-bottom:1px solid var(--rule); padding:5px 0; margin-bottom:8px;">
    <div><strong style="color:var(--ink);">1. Account Security</strong><br/>Enable TOTP/passkey 2FA &amp; set real billing name matching your ID.</div>
    <div><strong style="color:var(--accent);">2. School Email</strong><br/>Add &amp; verify academic email when required by your college profile.</div>
    <div><strong style="color:var(--ink);">3. Proof Capture</strong><br/>Submit dated Student ID, schedule, transcript, or registrar letter.</div>
    <div><strong style="color:var(--accent);">4. Pack Access</strong><br/>Activate Pro, Copilot Student &amp; all 83 live partner tools.</div>
  </div>

  <div class="sub-flex" style="margin-top:2px;">
    <h3 class="sub">Official Eligibility Criteria</h3>
    {logo_row([("extra_icon_github.png", 16), ("partner_github.png", 38)], h=12)}
  </div>
  <ul style="font-size:9.3pt;">
    <li><strong>Age &amp; Enrollment:</strong> Aged <strong>13+</strong> and currently enrolled in a degree- or diploma-granting institution (high school, college, university, or accredited homeschool).</li>
    <li><strong>Personal Account &amp; Security:</strong> Owned personal GitHub account protected with two-factor authentication (<code>github.com/settings/security</code>).</li>
    <li><strong>Billing Information Match:</strong> Enter your full legal name and institution name under <code>github.com/settings/billing/payment_information</code> (even with no card on file) so it matches your student document exactly.</li>
    <li><strong>Institutional Email Rule:</strong> If recent students from your campus verified with a college email, GitHub requires you to add and verify that school email under <code>github.com/settings/emails</code> first. If your college issues no student email, upload official registrar documentation stating that policy.</li>
  </ul>

  <h3 class="sub">Common Rejection Reasons and Exact Fixes</h3>
  <table>
    <thead>
      <tr>
        <th style="width:28%;">Rejection / Block Reason</th>
        <th style="width:34%;">What Triggers Automated Rejections</th>
        <th style="width:38%;">How to Fix Before Re-Applying</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Missing Current Date on ID</strong></td>
        <td>College ID shows enrollment year without explicit validity or expiry date.</td>
        <td>Upload a dated current-semester fee receipt, enrollment verification letter, or official class schedule showing today's term.</td>
      </tr>
      <tr>
        <td><strong>Edited Screenshot / PDF Upload</strong></td>
        <td>Upload appears cropped, blurry, heavily glare-washed, or taken of another monitor.</td>
        <td>Place the physical card or printed letter flat in bright natural light and capture directly via device camera.</td>
      </tr>
      <tr>
        <td><strong>Name or Location Mismatch</strong></td>
        <td>Profile name differs from ID card, or active VPN places your IP outside your campus country.</td>
        <td>Disable VPN during submission and update GitHub profile/billing name to match your official document.</td>
      </tr>
      <tr>
        <td><strong>Unrecognized Campus Domain</strong></td>
        <td>School email domain is new to GitHub Education's database.</td>
        <td>Submit a ticket to GitHub Education Support with your school's full legal name, public website URL, and email domain.</td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>GitHub Student Benefits and Developer Pack Guide</span>
    <span>Page 3</span>
  </div>
</div>

<!-- ==================== PAGE 4: DOMAINS, CLOUD & DATABASES ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 03</span> &nbsp; Pack Catalog Part 1: Domains, Cloud &amp; Databases</span>
    <span>Verified Offers</span>
  </div>

  <h2 class="title">Domains, Cloud Hosting, Databases &amp; Data Science</h2>
  <p class="lead">
    All offers below are verified directly against the live catalog at <a href="https://education.github.com/pack">education.github.com/pack</a>. Note that DigitalOcean is no longer listed in the live catalog, while Heroku, Azure, Appwrite, MongoDB, and Camber provide active compute and data allocations.
  </p>

  <h3 class="sub" style="margin-top:2px;">Domains &amp; SSL Certificates (3 Offers)</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:22%;">Partner</th>
        <th style="width:44%;">Verified Student Benefit</th>
        <th style="width:34%;">Support &amp; Notes</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("Name.com", [("partner_name_com.png", 18)], h=13)}</td>
        <td>Free domain for 1 year from 25+ extensions (<code>.live</code>, <code>.studio</code>, <code>.software</code>, <code>.app</code>, <code>.dev</code>, and more).</td>
        <td><a href="https://www.name.com/support-ticket">name.com/support-ticket</a><br/>Use a unique account email/address to avoid duplicate blocks.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Namecheap", [("partner_namecheap.png", 54)], h=12)}</td>
        <td>1 year domain registration on <code>.me</code> TLD plus 1 free SSL certificate for 1 year.</td>
        <td><a href="https://www.namecheap.com/support.aspx">namecheap.com/support.aspx</a><br/>Connect cleanly to GitHub Pages via A/CNAME DNS records.</td>
      </tr>
      <tr>
        <td>{p_badge_cell(".TECH", [("partner_tech.png", 26)], h=13)}</td>
        <td>One standard <code>.TECH</code> domain registration free for 1 year.</td>
        <td><code>techsquad@get.tech</code></td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:5px;">Cloud Compute, Emulators &amp; Deployment Platforms (6 Offers)</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:25%;">Partner</th>
        <th style="width:47%;">Verified Student Benefit</th>
        <th style="width:28%;">Support / Eligibility</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("Microsoft Azure (18+)", [("partner_microsoft_azure.png", 56)], h=11)}</td>
        <td><strong>$100</strong> in Azure credit plus free access to <strong>25+</strong> Azure cloud services (no credit card required).</td>
        <td><a href="https://azure.microsoft.com/en-us/support/options/">azure.microsoft.com/support</a><br/>Ages 18+ with university verification.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Microsoft Azure (13 to 17)", [("partner_microsoft_azure_for_ages_13_17.png", 56)], h=11)}</td>
        <td>Free access to Azure App Services, Functions, Notification Hubs, MySQL in-app, Application Insights, Azure DevOps.</td>
        <td>Designed specifically for secondary / high-school learners aged 13 to 17.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("VS Dev Essentials", [("partner_microsoft_visual_studio_dev_essentials.png", 52)], h=12)}</td>
        <td>Visual Studio Community, Pluralsight training, and 1 free year of Azure services (includes $200 1st-month credit).</td>
        <td>Bundled via Microsoft account link inside the Pack portal.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Heroku", [("partner_heroku.png", 44)], h=12)}</td>
        <td><strong>$13 USD/month</strong> platform credit for <strong>24 months</strong> ($312 total value) to deploy web backends and workers.</td>
        <td><a href="https://help.heroku.com">help.heroku.com</a></td>
      </tr>
      <tr>
        <td>{p_badge_cell("Appwrite", [("partner_appwrite.png", 54)], h=11)}</td>
        <td>Free Education plan (equivalent to Pro limits across 2 projects, $40/mo value) for <strong>6 months</strong>.</td>
        <td>Managed Auth, Databases, Storage &amp; Functions backend.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("LocalStack", [("partner_localstack.png", 52)], h=12)}</td>
        <td>Free license to LocalStack's AWS cloud emulator for local integration testing without cloud bills.</td>
        <td>Emulates S3, Lambda, DynamoDB, SQS &amp; IAM offline.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:5px;">Databases, Data Science &amp; Backend Infrastructure (7 Offers)</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:23%;">Partner</th>
        <th style="width:50%;">Verified Student Benefit</th>
        <th style="width:27%;">Category / Details</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("MongoDB", [("partner_mongodb.png", 52)], h=12)}</td>
        <td><strong>$50</strong> MongoDB Atlas Credits + MongoDB Compass + MongoDB University &amp; free certification ($150 value).</td>
        <td>NoSQL cloud cluster + recognized database credential.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Camber", [("partner_camber.png", 52)], h=11)}</td>
        <td>Free Student plan while enrolled: scientific/data coding agent with <strong>40 compute hrs/mo</strong>, 50 GB storage, 50 messages/mo (connects Postgres, Trino, S3; MCP support).</td>
        <td>Cloud compute continues long data jobs after laptop sleep.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Deepnote", [("partner_deepnote.png", 52)], h=11)}</td>
        <td>Free Team plan while enrolled: unlimited projects/members, 30-day history, 5 GB RAM / 2 vCPU notebooks, BigQuery/Snowflake connectors.</td>
        <td>Collaborative Jupyter &amp; SQL analytics workspace.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("SQLGate &amp; PopSQL", [("partner_sqlgate.png", 44), ("partner_popsql.png", 40)], h=10)}</td>
        <td><strong>SQLGate:</strong> Standard Subscription for 1 yr. &nbsp; <strong>PopSQL:</strong> Free Premium collaborative SQL editor while enrolled.</td>
        <td>Database querying &amp; visualization tools.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("CARTO &amp; Zyte", [("partner_carto.png", 36), ("partner_zyte.png", 30)], h=11)}</td>
        <td><strong>CARTO:</strong> Upgraded spatial storage &amp; Location Services Credits (2 yrs). &nbsp; <strong>Zyte:</strong> 1 Free Forever Scrapy Cloud Unit (120-day retention).</td>
        <td>Geospatial analysis &amp; scalable web scraping jobs.</td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>GitHub Student Benefits and Developer Pack Guide</span>
    <span>Page 4</span>
  </div>
</div>

<!-- ==================== PAGE 5: IDES, GIT CLIENTS & DEVTOOLS ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 04</span> &nbsp; Pack Catalog Part 2: IDEs, Git Clients &amp; Testing</span>
    <span>Verified Offers</span>
  </div>

  <h2 class="title">Desktop IDEs, Git Clients, CI/CD &amp; Testing Suites</h2>
  <p class="lead">
    Professional desktop development environments, multi-device test clouds, API debugging proxies, and feature-flag pipelines available through your student verification.
  </p>

  <h3 class="sub" style="margin-top:2px;">IDEs, Code Editors &amp; Git GUI Clients</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:25%;">Partner</th>
        <th style="width:49%;">Verified Student Benefit</th>
        <th style="width:26%;">Support / Scope</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("JetBrains All Products", [("partner_jetbrains.png", 54)], h=11)}</td>
        <td>Free full educational subscription to IntelliJ IDEA Ultimate, PyCharm Pro, WebStorm, CLion, GoLand, Rider, DataGrip, and PhpStorm (renewed annually).</td>
        <td><a href="https://intellij-support.jetbrains.com/hc/en-us">intellij-support.jetbrains.com</a></td>
      </tr>
      <tr>
        <td>{p_badge_cell("Visual Studio Code", [("partner_visual_studio_code.png", 18), ("extra_icon_vscode.png", 16)], h=12)}</td>
        <td>Official Coding Packs pre-configured for Java, Python, and .NET setup.</td>
        <td>Instant setup bundles for coursework.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("GitKraken &amp; GitLens", [("partner_gitkraken.png", 56), ("partner_gitlens.png", 44)], h=10)}</td>
        <td>GitKraken Student Plan: <strong>6 months free</strong>, then up to <strong>80% off</strong> Pro while enrolled (applies to desktop client &amp; GitLens VS Code extension).</td>
        <td>Visual commit graph, rebase UI &amp; blame lenses.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Tower &amp; WorkingCopy", [("partner_tower.png", 40), ("partner_workingcopy.png", 42)], h=11)}</td>
        <td><strong>Tower (Mac/Win):</strong> 6 mo Pro free, then 70% off up to 4 yrs. &nbsp; <strong>WorkingCopy (iOS):</strong> All Pro Git features free while enrolled.</td>
        <td>Desktop &amp; iPad/iPhone native Git repositories.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:5px;">Cross-Browser Testing, API Proxies, CI &amp; Static Analysis</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:25%;">Partner</th>
        <th style="width:48%;">Verified Student Benefit</th>
        <th style="width:27%;">Use Case</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("BrowserStack", [("partner_browserstack.png", 54)], h=12)}</td>
        <td>Free Automate Mobile Plan (1 parallel, 1 user) for <strong>1 year</strong>.</td>
        <td>Test apps on real iOS &amp; Android devices.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("LambdaTest", [("partner_lambdatest.png", 54)], h=11)}</td>
        <td>Free LambdaTest Live Plan for <strong>1 year</strong> across cloud desktop &amp; mobile browsers.</td>
        <td>Interactive cross-browser QA debugging.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Requestly", [("partner_requestly.png", 50)], h=11)}</td>
        <td>Free Requestly Professional Plan (<strong>$270 value</strong>) for <strong>1 year</strong>.</td>
        <td>HTTP mocking, API header/script overrides.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Travis CI &amp; Codecov", [("partner_travis_ci.png", 42), ("partner_codecov.png", 46)], h=11)}</td>
        <td><strong>Travis CI:</strong> Free private repository builds while student. &nbsp; <strong>Codecov:</strong> Free coverage reporting on public &amp; private repos.</td>
        <td>Automated test pipelines &amp; coverage gates.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("CodeScene &amp; DeepScan", [("partner_codescene.png", 50), ("partner_deepscan.png", 48)], h=10)}</td>
        <td><strong>CodeScene:</strong> Student account for private repo behavioral analysis. &nbsp; <strong>DeepScan:</strong> 6-month JS/TS static analysis trial.</td>
        <td>Spot code hotspots, debt &amp; subtle JS bugs.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:5px;">Developer Infrastructure, Feature Flags, SSH &amp; App Builders</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:28%;">Tool / Service</th>
        <th style="width:72%;">Exact Student Entitlement</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("Termius", [("partner_termius.png", 44)], h=12)}</td>
        <td>All Termius Pro &amp; Termius Team SSH/SFTP terminal features free while enrolled (macOS, Linux, Windows, iOS, Android).</td>
      </tr>
      <tr>
        <td>{p_badge_cell("DevCycle &amp; ConfigCat", [("partner_devcycle.png", 48), ("partner_configcat.png", 40)], h=11)}</td>
        <td><strong>DevCycle:</strong> 1 Free Year Starter Plan (unlimited seats, flags &amp; usage). &nbsp; <strong>ConfigCat:</strong> 1,000 feature flags, unlimited users free.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("POEditor &amp; ToDiagram", [("partner_poeditor.png", 42), ("partner_todiagram.png", 46)], h=11)}</td>
        <td><strong>POEditor:</strong> Plus localization plan free for 1 year. &nbsp; <strong>ToDiagram:</strong> Pro plan (editor, no data limits, 10 cloud docs; excludes AI assistant).</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Testmail &amp; Pageclip", [("partner_testmail.png", 46), ("partner_pageclip.png", 46)], h=10)}</td>
        <td><strong>Testmail:</strong> Essential automated email-testing plan free while student. &nbsp; <strong>Pageclip:</strong> Basic HTML form backend free while student.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Vaadin / Xojo / Bootstrap / Polypane", [("partner_vaadin.png", 38), ("partner_xojo.png", 36), ("partner_bootstrap_studio.png", 42), ("partner_polypane.png", 42)], h=10)}</td>
        <td><strong>Vaadin:</strong> Pro commercial Java UI components free. &nbsp; <strong>Xojo:</strong> Pro desktop/web/mobile license free while student. &nbsp; <strong>Bootstrap Studio:</strong> Free desktop web builder license. &nbsp; <strong>Polypane:</strong> 1 year Individual responsive dev browser.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Blockchair &amp; Imgbot", [("partner_blockchair.png", 44), ("partner_imgbot.png", 38)], h=11)}</td>
        <td><strong>Blockchair:</strong> 100,000 free multi-chain blockchain API requests. &nbsp; <strong>Imgbot:</strong> Free automatic PR image compression for public &amp; private repos.</td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>GitHub Student Benefits and Developer Pack Guide</span>
    <span>Page 5</span>
  </div>
</div>

<!-- ==================== PAGE 6: SECURITY, LEARNING, PRODUCTIVITY, IOT ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 05</span> &nbsp; Pack Catalog Part 3: Security, Learning, Design &amp; IoT</span>
    <span>Verified Offers</span>
  </div>

  <h2 class="title">Security, Monitoring, Courses, Productivity &amp; Hardware</h2>
  <p class="lead">
    Production error tracking, secrets management, coding &amp; interview prep subscriptions, UI asset libraries, payment fee credits, and hardware/IoT memberships included in the live Student Pack.
  </p>

  <h3 class="sub" style="margin-top:2px;">Security, Secrets, Auth &amp; Observability (10 Offers)</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:27%;">Partner</th>
        <th style="width:73%;">Exact Student Allocation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("1Password &amp; Dashlane", [("partner_1password.png", 52), ("partner_dashlane.png", 44)], h=10)}</td>
        <td><strong>1Password:</strong> Free for <strong>2 years</strong> including 1Password Developer Tools (SSH agent, CLI). &nbsp; <strong>Dashlane:</strong> Premium free for <strong>6 months</strong>.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Doppler &amp; Clerk", [("partner_doppler.png", 48), ("partner_clerk.png", 40)], h=10)}</td>
        <td><strong>Doppler:</strong> Free Team secrets management subscription while enrolled. &nbsp; <strong>Clerk:</strong> Free Pro user-authentication plan while student.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Sentry", [("partner_sentry.png", 46)], h=11)}</td>
        <td>Team features with 50K errors, 100K performance transactions, 1 GB attachments, and 500 session replays (1 yr, renewable).</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Datadog &amp; New Relic", [("partner_datadog.png", 46), ("partner_new_relic.png", 18)], h=12)}</td>
        <td><strong>Datadog:</strong> Pro Account covering up to 10 servers free for <strong>2 years</strong>. &nbsp; <strong>New Relic:</strong> Full free observability tier while enrolled ($300/mo value).</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Honeybadger / Blackfire / Astra", [("partner_honeybadger.png", 46), ("partner_blackfire.png", 40), ("partner_astrasecurity.png", 34)], h=10)}</td>
        <td><strong>Honeybadger:</strong> Free Small error-tracking account (1 yr). &nbsp; <strong>Blackfire:</strong> Developer PHP/Python profiler free. &nbsp; <strong>AstraSecurity:</strong> 6 mo firewall &amp; malware scanner.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:4px;">Interactive Coding Courses &amp; Interview Prep (10 Offers)</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:27%;">Learning Platform</th>
        <th style="width:49%;">Verified Offer Duration &amp; Scope</th>
        <th style="width:24%;">Primary Focus</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("DataCamp", [("partner_datacamp.png", 48)], h=11)}</td>
        <td><strong>3 months free</strong> (includes GitHub Foundations cert prep path).</td>
        <td>Python, SQL, Data &amp; ML</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Educative", [("partner_educative.png", 52)], h=10)}</td>
        <td><strong>6 months free</strong> across 70+ text courses + 30% off upgrades.</td>
        <td>Backend, Systems &amp; DSA</td>
      </tr>
      <tr>
        <td>{p_badge_cell("FrontendMasters", [("partner_frontendmasters.png", 52)], h=11)}</td>
        <td><strong>6 months free</strong> full access to all workshops and video paths.</td>
        <td>TypeScript, React, Web Perf</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Boot.dev", [("partner_boot_dev.png", 42)], h=12)}</td>
        <td><strong>3 months free</strong> full interactive backend membership.</td>
        <td>Go, Python, DevOps, SQL</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Scrimba &amp; Codédex", [("partner_scrimba.png", 48), ("partner_codedex.png", 48)], h=9)}</td>
        <td><strong>Scrimba:</strong> 1 month Pro (40+ interactive courses). &nbsp; <strong>Codédex:</strong> 1 month Codédex Club.</td>
        <td>Interactive Web &amp; Python</td>
      </tr>
      <tr>
        <td>{p_badge_cell("GoRails &amp; SymfonyCasts", [("partner_gorails.png", 46), ("partner_symfonycasts.png", 46)], h=10)}</td>
        <td><strong>GoRails:</strong> 12 months free all Rails/JS lessons. &nbsp; <strong>SymfonyCasts:</strong> 3 months free PHP/Symfony.</td>
        <td>Ruby on Rails &amp; PHP</td>
      </tr>
      <tr>
        <td>{p_badge_cell("AlgoExpert &amp; InterviewCake", [("partner_algoexpert.png", 48), ("partner_interviewcake.png", 48)], h=10)}</td>
        <td><strong>AlgoExpert:</strong> 20 free interview questions + 10% discount. &nbsp; <strong>InterviewCake:</strong> 1 week full prep course.</td>
        <td>Technical Interviews</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:4px;">Productivity, Design Assets, Payments, Analytics &amp; Hardware/IoT</h3>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:29%;">Category &amp; Tools</th>
        <th style="width:71%;">Verified Benefits</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_badge_cell("Productivity &amp; Docs", [("partner_microsoft_365.png", 46), ("partner_notion.png", 16), ("partner_notion_template_collection.png", 36), ("partner_hazeover.png", 34), ("partner_pomodone.png", 36)], h=10)}</td>
        <td><strong>Microsoft 365:</strong> Free/discounted AI-enabled Office apps + 1 TB cloud storage. &nbsp; <strong>Notion:</strong> Education Plus plan + additional AI responses + Student Template Collection. &nbsp; <strong>HazeOver:</strong> Free macOS window-focus app license. &nbsp; <strong>PomoDone:</strong> 2 yrs Lite plan.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Design &amp; UI Assets", [("partner_iconscout.png", 44), ("partner_icons8.png", 36), ("partner_visme.png", 44), ("partner_themeisle.png", 18), ("partner_octicons.png", 16)], h=10)}</td>
        <td><strong>IconScout:</strong> 60 premium icons/mo for 1 yr. &nbsp; <strong>Icons8:</strong> 3 mo icons, photos, illustrations &amp; music. &nbsp; <strong>Visme:</strong> 3 mo Starter presentations/graphics. &nbsp; <strong>Themeisle:</strong> 1 yr Neve Agency WordPress theme. &nbsp; <strong>Octicons:</strong> Open-source GitHub Figma icon resources.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Payments &amp; Analytics", [("partner_stripe.png", 36), ("partner_simpleanalytics.png", 48), ("partner_appfigures.png", 42)], h=10)}</td>
        <td><strong>Stripe:</strong> <strong>$25</strong> fee-offset credits on Stripe Payments &amp; Billing. &nbsp; <strong>SimpleAnalytics:</strong> 1 yr Starter (100k pageviews/mo). &nbsp; <strong>Appfigures:</strong> 1 yr App Store intelligence.</td>
      </tr>
      <tr>
        <td>{p_badge_cell("Hardware &amp; IoT", [("partner_arduino.png", 22), ("partner_adafruit.png", 38)], h=11)}</td>
        <td><strong>Arduino:</strong> 6 months Arduino Cloud + hardware discounts. &nbsp; <strong>Adafruit:</strong> 1 year Adafruit IO+ cloud MQTT + store discounts.</td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>GitHub Student Benefits and Developer Pack Guide</span>
    <span>Page 6</span>
  </div>
</div>

<!-- ==================== PAGE 7: CERTIFICATIONS, CAMPUS EXPERTS & PLAYBOOK ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 06</span> &nbsp; Certifications, Campus Experts &amp; Claim Playbook</span>
    <span>Campus &amp; Career</span>
  </div>

  <h2 class="title">Certifications, Campus Experts &amp; Activation Strategy</h2>
  <p class="lead" style="margin-bottom:6px;">
    Beyond software licenses, GitHub Education offers recognized credentials, open-source project exchange, and campus community leadership training for student organizers.
  </p>

  <div class="cols-2">
    <div class="card" style="padding:7px 9px;">
      <div class="card-head-flex">
        <span style="font-weight:800; color:var(--ink); font-size:9.8pt;">1. GitHub Certifications &amp; Skills</span>
        {logo_row([("extra_github_foundations_badge.png", 18), ("extra_github_skills.png", 18)], h=14)}
      </div>
      <ul style="font-size:8.55pt; margin-bottom:0;">
        <li><strong>Exam Pathways:</strong> Official credentials include <em>GitHub Foundations (GH-900)</em>, <em>GitHub Actions</em>, <em>GitHub Advanced Security</em>, and <em>GitHub Copilot</em> at <a href="https://learn.github.com/credentials">learn.github.com/credentials</a>.</li>
        <li><strong>Student Voucher Route:</strong> Inside the Student Pack <em>GitHub Foundations Certification</em> Experience, complete the linked DataCamp learning track to become eligible for exam voucher coverage.</li>
        <li><strong>Free Interactive Labs:</strong> Practice Actions, Merge Conflicts, Pages, and Markdown via repository bot workflows at <a href="https://learn.github.com/skills">learn.github.com/skills</a>.</li>
      </ul>
    </div>

    <div class="card" style="padding:7px 9px;">
      <div class="card-head-flex">
        <span style="font-weight:800; color:var(--ink); font-size:9.8pt;">2. Community Exchange &amp; Event Kit</span>
        {logo_row([("extra_github_community_exchange.png", 18), ("partner_namecheap.png", 38), ("partner_stripe.png", 28)], h=12)}
      </div>
      <ul style="font-size:8.55pt; margin-bottom:0;">
        <li><strong>GitHub Community Exchange:</strong> Submit student repositories to collaborate with peers and learn maintainer workflows across campuses (<a href="https://docs.github.com/en/education/contribute-with-github-community-exchange/getting-started-with-github-community-exchange">Docs guide</a>).</li>
        <li><strong>Hackathon Event Support:</strong> Combine Pack Virtual Event tools (Name.com, Namecheap, Azure, Notion templates, Stripe credits) when hosting student hackathons or coding clubs.</li>
      </ul>
    </div>
  </div>

  <div class="sub-flex" style="margin-top:6px;">
    <h3 class="sub">GitHub Campus Experts Program (<a href="https://github.com/education/students/campus-expert">github.com/education/students/campus-expert</a>)</h3>
    {logo_row([("partner_github_campus_experts.png", 44)], h=15)}
  </div>
  <table class="dense">
    <thead>
      <tr>
        <th style="width:24%;">Phase</th>
        <th style="width:76%;">Official Eligibility, Application &amp; Training Structure</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Eligibility Prerequisites</strong></td>
        <td>Aged <strong>18+</strong>, enrolled in a formal higher-education university/college with <strong>more than 1 year left before graduation</strong>, active on GitHub for <strong>at least 6 months</strong>, and holding an approved <strong>Student Developer Pack</strong>.</td>
      </tr>
      <tr>
        <td><strong>Two-Stage Application</strong></td>
        <td>(1) Written application covering local community challenges you want to solve and event plans. &nbsp; (2) Shortlisted candidates submit a short video resume outlining leadership goals.</td>
      </tr>
      <tr>
        <td><strong>6-Week Online Training</strong></td>
        <td>Self-paced modules in public speaking, technical writing, event organizing, community analysis, and authoring a Campus Impact Proposal reviewed by GitHub staff.</td>
      </tr>
      <tr>
        <td><strong>Program Outcomes</strong></td>
        <td>Earns the permanent <strong>GitHub Campus Expert</strong> Profile Highlight badge, direct mentorship from GitHub Education, event resources/swag, and support connecting your university globally.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:5px;">Recommended Order to Activate Benefits (Avoid Wasting Limited Timers)</h3>
  <div class="illus" style="margin:2px 0 4px 0;">
    <img src="{ROADMAP_IMG}" alt="Three-stage Student Developer Pack activation roadmap" style="max-height:37mm; width:auto;" />
  </div>
  <p style="font-size:8.65pt; margin-bottom:4px;">Claim always-enrolled core tools on Day 1 and wait to trigger 3-month, 6-month, or 1-week partner timers until you launch a real project or prep week:</p>
  <div class="cols-2">
    <div class="note" style="margin:0; padding:6px 9px; font-size:8.55pt;">
      <strong>Stage 01: Claim Immediately (Day 1 Setup)</strong><br/>
      1. GitHub Pro + Copilot Student<br/>
      2. JetBrains All Products Pack (annual renewal)<br/>
      3. 1Password (2 years) + Termius SSH<br/>
      4. Namecheap <code>.me</code> or <code>Name.com</code> portfolio domain
    </div>
    <div class="note-amber" style="margin:0; padding:6px 9px; font-size:8.55pt;">
      <strong>Stages 02 &amp; 03: Claim at Launch / Interview Prep</strong><br/>
      1. Heroku ($13/mo x 24 mo) + MongoDB ($50) + Azure ($100)<br/>
      2. DataCamp (3 mo), Educative (6 mo), FrontendMasters (6 mo)<br/>
      3. InterviewCake (1 week timer: claim 7 days before interviews)<br/>
      4. Sentry / Datadog / BrowserStack right before launch
    </div>
  </div>

  <div class="foot-bar">
    <span>GitHub Student Benefits and Developer Pack Guide</span>
    <span>Page 7</span>
  </div>
</div>

<!-- ==================== PAGE 8: FULL 83-PARTNER INDEX & VERIFIED LINKS ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 07</span> &nbsp; Complete 83-Partner Printable Checklist &amp; Official Links</span>
    <span>Catalog Index</span>
  </div>

  <h2 class="title">All 83 Live Pack Partners &amp; Verification Links</h2>
  <p class="lead" style="margin-bottom:5px;">
    Every partner listed below was verified live on <code>https://education.github.com/pack</code>. Check off each tool as you activate it during your degree program.
  </p>

  <div class="card" style="padding:6px 8px; margin-bottom:6px;">
    {CHECKLIST_HTML}
  </div>

  <h3 class="sub" style="margin-top:3px;">Verified Official GitHub Education URLs (Clickable &amp; Print-Readable)</h3>
  <table class="dense" style="font-size:8.25pt; margin-bottom:0;">
    <thead>
      <tr>
        <th style="width:32%;">Resource</th>
        <th style="width:68%;">Official URL</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Student Developer Pack Portal</strong></td>
        <td><a href="https://education.github.com/pack">https://education.github.com/pack</a></td>
      </tr>
      <tr>
        <td><strong>Student Program Overview</strong></td>
        <td><a href="https://github.com/education/students">https://github.com/education/students</a></td>
      </tr>
      <tr>
        <td><strong>Direct Application Portal</strong></td>
        <td><a href="https://github.com/settings/education/benefits">https://github.com/settings/education/benefits</a></td>
      </tr>
      <tr>
        <td><strong>Applying as a Student (Official Docs)</strong></td>
        <td><a href="https://docs.github.com/en/education/about-github-education/github-education-for-students/apply-to-github-education-as-a-student">https://docs.github.com/en/education/about-github-education/github-education-for-students/apply-to-github-education-as-a-student</a></td>
      </tr>
      <tr>
        <td><strong>GitHub Copilot Plans &amp; Credits</strong></td>
        <td><a href="https://docs.github.com/en/copilot/get-started/plans">https://docs.github.com/en/copilot/get-started/plans</a></td>
      </tr>
      <tr>
        <td><strong>GitHub Campus Experts</strong></td>
        <td><a href="https://github.com/education/students/campus-expert">https://github.com/education/students/campus-expert</a></td>
      </tr>
      <tr>
        <td><strong>GitHub Certifications &amp; Skills</strong></td>
        <td><a href="https://learn.github.com/credentials">https://learn.github.com/credentials</a> &nbsp;|&nbsp; <a href="https://learn.github.com/skills">https://learn.github.com/skills</a></td>
      </tr>
      <tr>
        <td><strong>Education Community Discussions</strong></td>
        <td><a href="https://github.com/orgs/community/discussions/categories/github-education">https://github.com/orgs/community/discussions/categories/github-education</a></td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>GitHub Student Benefits and Developer Pack Guide &middot; Verified Catalog</span>
    <span>Page 8</span>
  </div>
</div>

</body>
</html>
"""

if "<svg" in HTML.lower():
    raise RuntimeError("Forbidden <svg tag detected in HTML output")

HTML_OUT.parent.mkdir(parents=True, exist_ok=True)
PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
HTML_OUT.write_text(HTML, encoding="utf-8")
print("Wrote HTML:", HTML_OUT)

body_text = HTML.split("</style>", 1)[1]
for idx, line in enumerate(body_text.splitlines(), 1):
    if re.search(r"(&mdash;|!|Mastering|Superpower|High-Leverage|Unlock|Seamless|Actually|Calmly|Real-World|Golden habit|Never Lose|Delve|Elevate|\u2014)", line, re.I):
        if "<!--" not in line:
            print(f"SLOP WARNING line {idx}: {line}")

chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
res = subprocess.run(
    [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUT}",
        HTML_OUT.as_uri(),
    ],
    capture_output=True,
    text=True,
)
print("Chrome exit:", res.returncode)
if PDF_OUT.exists():
    if MIRROR_DIR:
        mirror_path = Path(MIRROR_DIR) / PDF_OUT.name
        mirror_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PDF_OUT, mirror_path)
    print("PDF size:", PDF_OUT.stat().st_size)

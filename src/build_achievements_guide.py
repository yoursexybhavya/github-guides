import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BADGES = ASSETS / "badges"
HTML_OUT = ROOT / "src" / "github_achievements_guide.html"
PDF_OUT = ROOT / "guides" / "GitHub_Achievements_Guide.pdf"
MIRROR_DIR = os.environ.get("PDF_MIRROR_DIR")


def badge_uri(filename: str) -> str:
    p = BADGES / filename
    if not p.exists():
        raise FileNotFoundError(f"Missing badge image: {p}")
    return f"../assets/badges/{filename}"


def logo_src(filename: str) -> str:
    p = ASSETS / "logos" / filename
    if not p.exists():
        raise FileNotFoundError(f"Missing logo asset: {p}")
    return f"../assets/logos/{filename}"


def p_cell(title: str, uris_and_w: list[tuple[str, int]], h: int = 12) -> str:
    imgs = "".join(
        f'<img src="{u}" alt="{title}" style="height:{h}px; max-width:{mw}px; width:auto; object-fit:contain; display:block;" />'
        for u, mw in uris_and_w
    )
    return (
        f'<div style="display:flex; flex-direction:column; gap:2.5px;">'
        f'<div><strong>{title}</strong></div>'
        f'<div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">{imgs}</div>'
        f'</div>'
    )


COVER_IMG = "../assets/achievements_cover_white.png"
PROFILE_ZONES_IMG = "../assets/profile_zones_white.png"

# Active Multi-Tier Badges (16 PNGs)
PS_DEF = badge_uri("pull-shark-default.png")
PS_BRZ = badge_uri("pull-shark-bronze.png")
PS_SLV = badge_uri("pull-shark-silver.png")
PS_GLD = badge_uri("pull-shark-gold.png")

PE_DEF = badge_uri("pair-extraordinaire-default.png")
PE_BRZ = badge_uri("pair-extraordinaire-bronze.png")
PE_SLV = badge_uri("pair-extraordinaire-silver.png")
PE_GLD = badge_uri("pair-extraordinaire-gold.png")

SS_DEF = badge_uri("starstruck-default.png")
SS_BRZ = badge_uri("starstruck-bronze.png")
SS_SLV = badge_uri("starstruck-silver.png")
SS_GLD = badge_uri("starstruck-gold.png")

GB_DEF = badge_uri("galaxy-brain-default.png")
GB_BRZ = badge_uri("galaxy-brain-bronze.png")
GB_SLV = badge_uri("galaxy-brain-silver.png")
GB_GLD = badge_uri("galaxy-brain-gold.png")

# Single-Tier Earnable Badges (3 PNGs)
QD_DEF = badge_uri("quickdraw-default.png")
YOLO_DEF = badge_uri("yolo-default.png")
SPON_DEF = badge_uri("public-sponsor-default.png")

# Retired & Unreleased Badges (4 PNGs)
ACV_DEF = badge_uri("arctic-code-vault-contributor-default.png")
MARS_DEF = badge_uri("mars-2020-contributor-default.png")
HOYS_DEF = badge_uri("heart-on-your-sleeve-default.png")
OS_DEF = badge_uri("open-sourcerer-default.png")

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>GitHub Achievements and Profile Badges: Visual Reference Guide</title>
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
    --accent: #1D4ED8;
    --accent-soft: #EEF2FF;
    --green: #166534;
    --green-soft: #EDF3EC;
    --amber: #92400E;
    --amber-soft: #FBF3DB;
    --gray-soft: #F3F4F6;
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
    font-size: 10pt;
    line-height: 1.46;
    font-variant-numeric: tabular-nums;
  }}

  a {{
    color: var(--accent);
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
    margin-bottom: 10px;
    font-size: 8.6pt;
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
    font-size: 8.5pt;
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
    font-size: 32pt;
    line-height: 1.04;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--ink);
    margin-bottom: 10px;
  }}
  .cover-deck {{
    font-size: 11pt;
    line-height: 1.48;
    color: var(--muted);
    max-width: 170mm;
    margin-bottom: 8px;
  }}

  h2.title {{
    font-size: 18pt;
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--ink);
    margin-bottom: 5px;
  }}
  p.lead {{
    font-size: 10pt;
    line-height: 1.45;
    color: var(--muted);
    margin-bottom: 10px;
  }}
  h3.sub {{
    font-size: 11.2pt;
    font-weight: 700;
    color: var(--ink);
    margin-top: 10px;
    margin-bottom: 5px;
    padding-bottom: 2px;
    border-bottom: 1px solid var(--rule);
  }}

  p {{
    margin-bottom: 6px;
  }}

  code {{
    font-family: "SF Mono", "JetBrains Mono", Menlo, monospace;
    font-size: 8.9pt;
    background: var(--surface);
    color: var(--ink);
    padding: 1px 4px;
    border-radius: 3px;
    border: 0.8px solid var(--rule);
  }}

  pre.code {{
    background: var(--surface);
    border: 1px solid #D1D5DB;
    border-left: 3.5px solid var(--accent);
    border-radius: 5px;
    padding: 8px 11px;
    font-family: "SF Mono", "JetBrains Mono", Menlo, monospace;
    font-size: 8.6pt;
    line-height: 1.45;
    color: var(--ink);
    margin: 5px 0 8px 0;
    white-space: pre-wrap;
  }}
  .c-cm {{ color: #6B7280; }}
  .c-cmd {{ color: #1D4ED8; font-weight: 700; }}
  .c-arg {{ color: #9A3412; }}

  .note {{
    background: var(--surface);
    border-left: 3.5px solid var(--accent);
    border-top: 0.8px solid var(--rule);
    border-right: 0.8px solid var(--rule);
    border-bottom: 0.8px solid var(--rule);
    border-radius: 0 5px 5px 0;
    padding: 7px 11px;
    margin: 6px 0 8px 0;
    font-size: 9.4pt;
    line-height: 1.43;
    color: var(--ink);
  }}

  .note-amber {{
    background: var(--amber-soft);
    border-left: 3.5px solid var(--amber);
    border-top: 0.8px solid #E5D6B3;
    border-right: 0.8px solid #E5D6B3;
    border-bottom: 0.8px solid #E5D6B3;
    border-radius: 0 5px 5px 0;
    padding: 7px 11px;
    margin: 6px 0 8px 0;
    font-size: 9.4pt;
    line-height: 1.43;
    color: var(--ink);
  }}

  .cols-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }}
  .cols-3 {{
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 10px;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 4px 0 8px 0;
    font-size: 9.2pt;
  }}
  th {{
    background: var(--surface);
    color: var(--ink);
    font-weight: 700;
    text-align: left;
    padding: 5px 7px;
    border-top: 1.2px solid var(--ink);
    border-bottom: 1.2px solid var(--ink);
  }}
  td {{
    padding: 5px 7px;
    border-bottom: 1px solid var(--rule);
    vertical-align: top;
    line-height: 1.4;
  }}
  tr:last-child td {{
    border-bottom: 1.2px solid var(--ink);
  }}

  .illus {{
    background: #FFFFFF;
    text-align: center;
    margin: 4px 0 8px 0;
  }}
  .illus img {{
    display: block;
    margin: 0 auto;
    max-width: 100%;
    height: auto;
    background: #FFFFFF;
  }}
  table.compact th, table.compact td {{
    padding: 3.3px 6px;
    font-size: 8.55pt;
    line-height: 1.32;
  }}
  .brand-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
    align-items: center;
    margin: 2px 0 6px 0;
  }}
  .brand-chip {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 2.5px 7px;
    border: 0.75px solid var(--rule);
    border-radius: 4px;
    background: #FFFFFF;
    font-size: 7.9pt;
    font-weight: 600;
    color: var(--ink);
  }}
  .brand-chip img {{
    height: 12px;
    width: auto;
    max-width: 34px;
    object-fit: contain;
    display: block;
  }}

  .tag {{
    display: inline-block;
    font-size: 7.8pt;
    font-weight: 700;
    padding: 1.5px 6px;
    border-radius: 4px;
    letter-spacing: 0.02em;
  }}
  .tag-blue {{ background: var(--accent-soft); color: var(--accent); }}
  .tag-green {{ background: var(--green-soft); color: var(--green); }}
  .tag-amber {{ background: var(--amber-soft); color: var(--amber); }}
  .tag-gray {{ background: var(--gray-soft); color: var(--muted); }}

  /* Badge Gallery Cards */
  .badge-card {{
    border: 1px solid var(--rule);
    border-radius: 8px;
    padding: 10px 12px;
    background: #FFFFFF;
    margin-bottom: 9px;
  }}
  .badge-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
    padding-bottom: 5px;
    border-bottom: 1px solid var(--rule);
  }}
  .badge-name {{
    font-size: 12pt;
    font-weight: 800;
    color: var(--ink);
  }}
  .tier-strip {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin: 7px 0;
  }}
  .tier-box {{
    border: 1px solid var(--rule);
    background: var(--surface);
    border-radius: 6px;
    padding: 6px 5px;
    text-align: center;
  }}
  .tier-box img {{
    width: 24mm;
    height: 24mm;
    object-fit: contain;
    display: block;
    margin: 0 auto 4px auto;
  }}
  .tier-label {{
    font-size: 8.3pt;
    font-weight: 700;
    color: var(--ink);
  }}
  .tier-count {{
    font-size: 8.2pt;
    color: var(--accent);
    font-weight: 700;
  }}

  .single-card {{
    border: 1px solid var(--rule);
    border-radius: 8px;
    padding: 9px 11px;
    background: #FFFFFF;
    display: flex;
    gap: 12px;
    align-items: flex-start;
    margin-bottom: 8px;
  }}
  .single-card img {{
    width: 26mm;
    height: 26mm;
    object-fit: contain;
    flex-shrink: 0;
  }}

  .preview-strip {{
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 6px;
    margin-top: 6px;
    padding: 8px;
    border: 1px solid var(--rule);
    border-radius: 8px;
    background: var(--surface);
  }}
  .preview-item {{
    text-align: center;
  }}
  .preview-item img {{
    width: 17mm;
    height: 17mm;
    object-fit: contain;
    display: block;
    margin: 0 auto 3px auto;
  }}
  .preview-item span {{
    font-size: 7.5pt;
    font-weight: 700;
    color: var(--ink);
    display: block;
    line-height: 1.2;
  }}

  ul {{
    margin: 4px 0 6px 0;
    padding-left: 17px;
  }}
  li {{
    margin-bottom: 3.5px;
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER ==================== -->
<div class="page">
  <div style="display:flex; justify-content:space-between; border-top:2.5px solid var(--ink); border-bottom:1px solid var(--ink); padding:6px 0; margin-bottom:16px; font-size:8.6pt; font-weight:700;">
    <span>GITHUB PROFILE ENGINEERING GUIDE</span>
    <span style="color:var(--subtle); font-weight:500;">ACHIEVEMENTS · BADGE TIERS · HIGHLIGHTS</span>
  </div>

  <p class="cover-eyebrow">PROFILE RECOGNITION · CRITERIA · CLI AUDITS · PRIVACY SETTINGS</p>
  <h1 class="cover-h1">GitHub Achievements<br/>&amp; Profile Badges.</h1>
  <p class="cover-deck">
    A visual, print-ready reference to every badge rendered on a GitHub profile: active multi-tier achievements, single-tier milestones, retired historical records, unreleased concepts, and official Profile Highlights.
  </p>

  <div class="brand-row">
    <span class="brand-chip"><img src="{logo_src("extra_icon_github.png")}" alt="GitHub"/><span>GitHub Profiles</span></span>
    <span class="brand-chip"><img src="{logo_src("partner_github_campus_experts.png")}" alt="Campus Experts"/><span>Campus Experts</span></span>
    <span class="brand-chip"><img src="{SPON_DEF}" alt="GitHub Sponsors"/><span>GitHub Sponsors</span></span>
    <span class="brand-chip"><img src="{logo_src("extra_github_skills.png")}" alt="GitHub Skills"/><span>GitHub Skills</span></span>
    <span class="brand-chip"><img src="{logo_src("extra_github_cli.png")}" alt="gh CLI"/><span>gh CLI Audits</span></span>
  </div>

  <div class="illus" style="margin: 2px 0 8px 0;">
    <img src="{COVER_IMG}" alt="Isometric diagram of developer achievements" style="max-height: 95mm; width: auto;" />
  </div>

  <div style="margin-top:auto;">
    <div style="font-size:8.6pt; font-weight:700; color:var(--accent); margin-bottom:4px;">ACTIVE EARNABLE BADGE GALLERY (7 TOTAL: 4 TIERED + 3 SINGLE-TIER)</div>
    <div class="preview-strip">
      <div class="preview-item"><img src="{PS_DEF}" alt="Pull Shark"/><span>Pull Shark</span></div>
      <div class="preview-item"><img src="{PE_DEF}" alt="Pair Extraordinaire"/><span>Pair Extraordinaire</span></div>
      <div class="preview-item"><img src="{SS_DEF}" alt="Starstruck"/><span>Starstruck</span></div>
      <div class="preview-item"><img src="{GB_DEF}" alt="Galaxy Brain"/><span>Galaxy Brain</span></div>
      <div class="preview-item"><img src="{QD_DEF}" alt="Quickdraw"/><span>Quickdraw</span></div>
      <div class="preview-item"><img src="{YOLO_DEF}" alt="YOLO"/><span>YOLO</span></div>
      <div class="preview-item"><img src="{SPON_DEF}" alt="Public Sponsor"/><span>Public Sponsor</span></div>
    </div>

    <div class="cols-2" style="margin-top:10px; border-top:1.4px solid var(--ink); padding-top:8px; font-size:9.1pt; line-height:1.42;">
      <div>
        <p style="margin-bottom:3px;"><strong>Sections 1 to 3:</strong> How GitHub evaluates badge triggers, privacy and skin-tone settings, and visual breakdowns for all 4 multi-tier achievements (Default, Bronze, Silver, Gold).</p>
      </div>
      <div>
        <p style="margin-bottom:3px;"><strong>Sections 4 to 6:</strong> Single-tier badges, retired and unreleased icons, Profile Highlights programs (Pro, Campus Expert, Bug Bounty), CLI verification queries, and official links.</p>
      </div>
    </div>
  </div>
</div>

<!-- ==================== PAGE 2: SYSTEM ARCHITECTURE & SETTINGS ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 01</span> &nbsp; Profile System Architecture &amp; Controls</span>
    <span>How Badges Work</span>
  </div>

  <h2 class="title" style="margin-bottom:3px;">Achievements vs. Highlights and How Visibility Works</h2>
  <p class="lead" style="margin-bottom:6px; font-size:9.3pt; line-height:1.38;">
    GitHub separates automated contribution milestones (Achievements) from program or account affiliations (Highlights). Understanding which settings control counting keeps your public profile accurate.
  </p>

  <div class="cols-2" style="margin-bottom:4px; gap:9px;">
    <div class="badge-card" style="margin-bottom:0; padding:6px 9px;">
      <div style="font-weight:700; color:var(--ink); margin-bottom:2px; font-size:9.6pt;">Profile Achievements (Right Sidebar)</div>
      <p style="font-size:8.6pt; line-height:1.34; margin-bottom:0;">Triggered automatically by qualifying events on GitHub (merged PRs, co-authored commits, repo stars, accepted discussion answers, fast closes, and sponsorships). Multi-tier badges upgrade across 4 levels as counts grow.</p>
    </div>
    <div class="badge-card" style="margin-bottom:0; padding:6px 9px;">
      <div style="font-weight:700; color:var(--ink); margin-bottom:2px; font-size:9.6pt;">Profile Highlights (Below Your Bio)</div>
      <p style="font-size:8.6pt; line-height:1.34; margin-bottom:0;">Recognize account plans or formal community roles rather than raw counts: <strong>GitHub Pro</strong>, <strong>Developer Program Member</strong>, <strong>GitHub Campus Expert</strong>, and <strong>GitHub Security Bug Bounty Hunter</strong>.</p>
    </div>
  </div>

  <div class="illus" style="margin:2px 0 4px 0;">
    <img src="{PROFILE_ZONES_IMG}" alt="GitHub profile layout showing Highlights below bio, Achievements sidebar, and Contribution Matrix" style="max-height:43mm; width:auto;" />
  </div>

  <h3 class="sub" style="margin-top:4px; margin-bottom:3px; font-size:10.2pt;">Complete Badge Classification Summary</h3>
  <table class="compact" style="margin-bottom:4px;">
    <thead>
      <tr>
        <th style="width:24%;">Category</th>
        <th style="width:42%;">Badges Included</th>
        <th style="width:34%;">Status &amp; Earning Model</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Active Multi-Tier (4)</strong></td>
        <td>Pull Shark, Pair Extraordinaire, Starstruck, Galaxy Brain</td>
        <td><span class="tag tag-green">Earnable</span> Default, Bronze (x2), Silver (x3), Gold (x4)</td>
      </tr>
      <tr>
        <td><strong>Active Single-Tier (3)</strong></td>
        <td>Quickdraw, YOLO, Public Sponsor</td>
        <td><span class="tag tag-blue">Earnable</span> One-time award on qualifying event</td>
      </tr>
      <tr>
        <td><strong>Retired Historical (2)</strong></td>
        <td>Arctic Code Vault Contributor, Mars 2020 Contributor</td>
        <td><span class="tag tag-gray">Retired</span> Frozen snapshot programs (2020 to 2021)</td>
      </tr>
      <tr>
        <td><strong>Unreleased Concepts (2)</strong></td>
        <td>Heart On Your Sleeve, Open Sourcerer</td>
        <td><span class="tag tag-amber">Inactive</span> Not publicly enabled on accounts</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:4px; margin-bottom:3px; font-size:10.2pt;">Privacy, Private Repositories &amp; Skin-Tone Settings</h3>
  <table class="compact" style="margin-bottom:4px;">
    <thead>
      <tr>
        <th style="width:27%;">Setting Control</th>
        <th style="width:34%;">Exact Path on GitHub.com</th>
        <th style="width:39%;">Behavior &amp; Edge Cases</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Private Repository Counting</strong></td>
        <td>Profile &rarr; Contribution settings &rarr; <em>Show private contributions &amp; achievements</em></td>
        <td>Off by default (only public repos count). Enabling it lets private PRs and stars increment badges without exposing private repo URLs.</td>
      </tr>
      <tr>
        <td><strong>Hide Individual Badges</strong></td>
        <td><code>github.com/settings/profile</code> &rarr; <em>Profile settings</em></td>
        <td>You can toggle achievements visibility off completely or hide any single badge you prefer not to show on your sidebar.</td>
      </tr>
      <tr>
        <td><strong>Emoji Skin-Tone Variants</strong></td>
        <td><code>github.com/settings/appearance</code> &rarr; <em>Emoji skin tone preference</em></td>
        <td>Dynamically updates the artwork layers on badges featuring hands (<strong>Quickdraw</strong> and <strong>Starstruck</strong>) to match your tone.</td>
      </tr>
      <tr>
        <td><strong>Deleted Repositories</strong></td>
        <td>Automatic background sync</td>
        <td>If a repo containing a qualifying issue or merged PR is deleted or made private/inaccessible, single-tier triggers may recount.</td>
      </tr>
    </tbody>
  </table>

  <div class="note" style="margin:3px 0 4px 0; padding:5px 9px; font-size:8.65pt; line-height:1.34;">
    <strong>Commit Email Link Check:</strong> Achievements such as <strong>Pull Shark</strong> and <strong>Pair Extraordinaire</strong> only link activity to your account if the commit author or <code>Co-authored-by</code> email address is verified in <code>github.com/settings/emails</code>. Always check <code>git config user.email</code> before pushing.
  </div>

  <div class="foot-bar">
    <span>GitHub Achievements and Profile Badges Guide</span>
    <span>Page 2</span>
  </div>
</div>

<!-- ==================== PAGE 3: MULTI-TIER PART 1 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 02</span> &nbsp; Active Multi-Tier Achievements (Part 1)</span>
    <span>Pull Requests &amp; Pairing</span>
  </div>

  <h2 class="title">Pull Shark and Pair Extraordinaire</h2>
  <p class="lead">
    Both of these badges track merged pull requests rather than raw commits pushed straight to <code>main</code>. Opening focused pull requests is the cleanest way to level them through legitimate software delivery.
  </p>

  <!-- PULL SHARK -->
  <div class="badge-card">
    <div class="badge-head">
      <span class="badge-name">1. Pull Shark <span style="font-weight:500; color:var(--subtle); font-size:9.5pt;">&middot; Merged Pull Requests</span></span>
      <span class="tag tag-green">Earnable &middot; 4 Tiers</span>
    </div>
    <p style="font-size:9.3pt;">Awarded when pull requests you authored are merged into a repository's default branch. External open-source PRs, team repositories, and your own repositories all count when visibility rules allow.</p>
    <div class="tier-strip">
      <div class="tier-box">
        <img src="{PS_DEF}" alt="Pull Shark Default"/>
        <div class="tier-label">Default (x1)</div>
        <div class="tier-count">2 merged PRs</div>
      </div>
      <div class="tier-box">
        <img src="{PS_BRZ}" alt="Pull Shark Bronze"/>
        <div class="tier-label">Bronze (x2)</div>
        <div class="tier-count">16 merged PRs</div>
      </div>
      <div class="tier-box">
        <img src="{PS_SLV}" alt="Pull Shark Silver"/>
        <div class="tier-label">Silver (x3)</div>
        <div class="tier-count">128 merged PRs</div>
      </div>
      <div class="tier-box">
        <img src="{PS_GLD}" alt="Pull Shark Gold"/>
        <div class="tier-label">Gold (x4)</div>
        <div class="tier-count">1,024 merged PRs</div>
      </div>
    </div>
    <ul style="font-size:9pt; margin-bottom:2px;">
      <li><strong>All 3 merge styles count:</strong> Standard Merge Commit, Squash &amp; Merge, and Rebase &amp; Merge all preserve PR credit when merged via GitHub.</li>
      <li><strong>Closed without merging does not count:</strong> Unmerged or closed PRs never increment the Pull Shark counter.</li>
    </ul>
  </div>

  <!-- PAIR EXTRAORDINAIRE -->
  <div class="badge-card">
    <div class="badge-head">
      <span class="badge-name">2. Pair Extraordinaire <span style="font-weight:500; color:var(--subtle); font-size:9.5pt;">&middot; Co-Authored Commits in Merged PRs</span></span>
      <span class="tag tag-green">Earnable &middot; 4 Tiers</span>
    </div>
    <p style="font-size:9.3pt;">Awarded when you co-author at least one commit included inside a merged pull request. Both the primary author and every named co-author earn credit once the pull request lands.</p>
    <div class="tier-strip">
      <div class="tier-box">
        <img src="{PE_DEF}" alt="Pair Extraordinaire Default"/>
        <div class="tier-label">Default (x1)</div>
        <div class="tier-count">1 co-authored PR</div>
      </div>
      <div class="tier-box">
        <img src="{PE_BRZ}" alt="Pair Extraordinaire Bronze"/>
        <div class="tier-label">Bronze (x2)</div>
        <div class="tier-count">10 co-authored PRs</div>
      </div>
      <div class="tier-box">
        <img src="{PE_SLV}" alt="Pair Extraordinaire Silver"/>
        <div class="tier-label">Silver (x3)</div>
        <div class="tier-count">24 co-authored PRs</div>
      </div>
      <div class="tier-box">
        <img src="{PE_GLD}" alt="Pair Extraordinaire Gold"/>
        <div class="tier-label">Gold (x4)</div>
        <div class="tier-count">48 co-authored PRs</div>
      </div>
    </div>
    <p style="font-size:9pt; margin-bottom:3px;"><strong>Exact Trailer Syntax (Must follow two blank lines or at least one blank line after the subject):</strong></p>
    <pre class="code" style="margin:2px 0 4px 0;"><span class="c-cmd">git commit</span> <span class="c-arg">-m</span> "fix(api): validate pagination cursor" \\
  <span class="c-arg">-m</span> "Co-authored-by: Teammate Name &lt;teammate@users.noreply.github.com&gt;"</pre>
    <ul style="font-size:8.9pt; margin-bottom:0;">
      <li><strong>No direct-push credit:</strong> Co-authored commits pushed directly to <code>main</code> outside a PR do not trigger Pair Extraordinaire.</li>
      <li><strong>Verified email required:</strong> Use the collaborator's primary or <code>@users.noreply.github.com</code> verified address.</li>
    </ul>
  </div>

  <div class="foot-bar">
    <span>GitHub Achievements and Profile Badges Guide</span>
    <span>Page 3</span>
  </div>
</div>

<!-- ==================== PAGE 4: MULTI-TIER PART 2 ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 03</span> &nbsp; Active Multi-Tier Achievements (Part 2)</span>
    <span>Stars &amp; Discussions</span>
  </div>

  <h2 class="title">Starstruck and Galaxy Brain</h2>
  <p class="lead">
    These two badges recognize projects people bookmark with stars and technical troubleshooting answers marked as accepted solutions in repository Discussions.
  </p>

  <!-- STARSTRUCK -->
  <div class="badge-card">
    <div class="badge-head">
      <span class="badge-name">3. Starstruck <span style="font-weight:500; color:var(--subtle); font-size:9.5pt;">&middot; Repository Stars Earned</span></span>
      <span class="tag tag-green">Earnable &middot; Skin-Tone Enabled</span>
    </div>
    <p style="font-size:9.3pt;">Awarded when a repository you own passes public star milestones (organization-owned repositories typically do not attribute personal Starstruck tiers to individual members unless ownership qualifies).</p>
    <div class="tier-strip">
      <div class="tier-box">
        <img src="{SS_DEF}" alt="Starstruck Default"/>
        <div class="tier-label">Default (x1)</div>
        <div class="tier-count">16 stars</div>
      </div>
      <div class="tier-box">
        <img src="{SS_BRZ}" alt="Starstruck Bronze"/>
        <div class="tier-label">Bronze (x2)</div>
        <div class="tier-count">128 stars</div>
      </div>
      <div class="tier-box">
        <img src="{SS_SLV}" alt="Starstruck Silver"/>
        <div class="tier-label">Silver (x3)</div>
        <div class="tier-count">512 stars</div>
      </div>
      <div class="tier-box">
        <img src="{SS_GLD}" alt="Starstruck Gold"/>
        <div class="tier-label">Gold (x4)</div>
        <div class="tier-count">4,096 stars</div>
      </div>
    </div>
    <ul style="font-size:9pt; margin-bottom:2px;">
      <li><strong>What makes a repo earn real stars:</strong> Clear problem statement in lines 1 to 3 of <code>README.md</code>, a short terminal demo GIF or screenshot, single-command install instructions, repository topics tags, and working tagged releases.</li>
    </ul>
  </div>

  <!-- GALAXY BRAIN -->
  <div class="badge-card">
    <div class="badge-head">
      <span class="badge-name">4. Galaxy Brain <span style="font-weight:500; color:var(--subtle); font-size:9.5pt;">&middot; Accepted Answers in GitHub Discussions</span></span>
      <span class="tag tag-green">Earnable &middot; 4 Tiers</span>
    </div>
    <p style="font-size:9.3pt;">Awarded when replies you write inside Q&amp;A-enabled repository Discussions are marked with <em>Mark as answer</em> by the question author or a maintainer.</p>
    <div class="tier-strip">
      <div class="tier-box">
        <img src="{GB_DEF}" alt="Galaxy Brain Default"/>
        <div class="tier-label">Default (x1)</div>
        <div class="tier-count">2 accepted answers</div>
      </div>
      <div class="tier-box">
        <img src="{GB_BRZ}" alt="Galaxy Brain Bronze"/>
        <div class="tier-label">Bronze (x2)</div>
        <div class="tier-count">8 accepted answers</div>
      </div>
      <div class="tier-box">
        <img src="{GB_SLV}" alt="Galaxy Brain Silver"/>
        <div class="tier-label">Silver (x3)</div>
        <div class="tier-count">16 accepted answers</div>
      </div>
      <div class="tier-box">
        <img src="{GB_GLD}" alt="Galaxy Brain Gold"/>
        <div class="tier-label">Gold (x4)</div>
        <div class="tier-count">32 accepted answers</div>
      </div>
    </div>
    <ul style="font-size:9pt; margin-bottom:0;">
      <li><strong>Category format requirement:</strong> Only Discussions inside a <strong>Q&amp;A category</strong> have an answer checkmark; general Announcement or Idea threads cannot be marked as accepted answers.</li>
      <li><strong>Self-answer exclusion:</strong> Marking your own reply as the answer to your own question generally does not count toward Galaxy Brain progression.</li>
    </ul>
  </div>

  <div class="note">
    <strong>Where to Help in Discussions:</strong> Active open-source frameworks receive dozens of setup and configuration questions daily in their Discussions tab (filter by <code>is:unanswered</code> under Q&amp;A). Answering with a minimal runnable reproduction helps users and builds maintainer familiarity before you send PRs.
  </div>

  <div class="foot-bar">
    <span>GitHub Achievements and Profile Badges Guide</span>
    <span>Page 4</span>
  </div>
</div>

<!-- ==================== PAGE 5: SINGLE-TIER BADGES ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 04</span> &nbsp; Active Single-Tier Achievements</span>
    <span>No Bronze / Silver / Gold</span>
  </div>

  <h2 class="title">Quickdraw, YOLO, and Public Sponsor</h2>
  <p class="lead">
    Unlike the four multi-tier achievements, these three badges are awarded once per account upon completing a specific action and have no Bronze, Silver, or Gold progression levels.
  </p>

  <div class="single-card">
    <img src="{QD_DEF}" alt="Quickdraw badge"/>
    <div style="flex:1;">
      <div class="badge-head" style="margin-bottom:4px; padding-bottom:3px;">
        <span class="badge-name">5. Quickdraw</span>
        <span class="tag tag-blue">Single Tier &middot; Skin-Tone Enabled</span>
      </div>
      <p style="font-size:9.4pt; margin-bottom:4px;"><strong>Criteria:</strong> Close an issue or pull request within <strong>5 minutes</strong> of opening it.</p>
      <p style="font-size:9.1pt; color:var(--muted); margin-bottom:4px;">Commonly triggered in practice when an issue author notices they filed an invalid bug report or duplicate and closes it immediately, or when you push a quick hotfix PR and close/merge within the 5-minute window.</p>
      <p style="font-size:8.9pt; margin-bottom:0;"><strong>Note:</strong> Works on public repositories (and private repositories if private achievements are enabled). Uses your Appearance skin-tone setting.</p>
    </div>
  </div>

  <div class="single-card">
    <img src="{YOLO_DEF}" alt="YOLO badge"/>
    <div style="flex:1;">
      <div class="badge-head" style="margin-bottom:4px; padding-bottom:3px;">
        <span class="badge-name">6. YOLO</span>
        <span class="tag tag-blue">Single Tier</span>
      </div>
      <p style="font-size:9.4pt; margin-bottom:4px;"><strong>Criteria:</strong> Merge a pull request without code review.</p>
      <p style="font-size:9.1pt; color:var(--muted); margin-bottom:4px;">In solo projects or early prototypes without branch protection rules, merging your own PR cleanly (or merging before a requested reviewer submits an approval) triggers YOLO.</p>
      <p style="font-size:8.9pt; margin-bottom:0;"><strong>Production Caution:</strong> For shared production repositories, branch protection intentionally blocks unreviewed merges via <em>Require a pull request before merging &rarr; Require approvals</em>.</p>
    </div>
  </div>

  <div class="single-card">
    <img src="{SPON_DEF}" alt="Public Sponsor badge"/>
    <div style="flex:1;">
      <div class="badge-head" style="margin-bottom:4px; padding-bottom:3px;">
        <span class="badge-name">7. Public Sponsor</span>
        <span class="tag tag-blue">Single Tier &middot; GitHub Sponsors</span>
      </div>
      <p style="font-size:9.4pt; margin-bottom:4px;"><strong>Criteria:</strong> Sponsor at least one open-source maintainer or organization through <strong>GitHub Sponsors</strong> with public visibility enabled.</p>
      <p style="font-size:9.1pt; color:var(--muted); margin-bottom:4px;">Visit <a href="https://github.com/sponsors/explore">github.com/sponsors/explore</a>, choose a project or maintainer, and select <em>Public</em> under visibility during checkout (even a $1/month or one-time tier qualifies when shown publicly).</p>
      <p style="font-size:8.9pt; margin-bottom:0;"><strong>Visibility toggle:</strong> Switching a sponsorship to <em>Private</em> hides your support from profiles and removes public badge display.</p>
    </div>
  </div>

  <h3 class="sub">Quick Reference Matrix Across All 7 Active Achievements</h3>
  <table>
    <thead>
      <tr>
        <th style="width:22%;">Achievement</th>
        <th style="width:32%;">Core Trigger</th>
        <th style="width:26%;">Tier Thresholds</th>
        <th style="width:20%;">Works Alone?</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Pull Shark</strong></td>
        <td>Merged pull requests</td>
        <td>2 / 16 / 128 / 1,024</td>
        <td>Yes (PR to own or OSS)</td>
      </tr>
      <tr>
        <td><strong>Pair Extraordinaire</strong></td>
        <td>Co-authored commit in merged PR</td>
        <td>1 / 10 / 24 / 48</td>
        <td>No (needs 2nd GitHub email)</td>
      </tr>
      <tr>
        <td><strong>Starstruck</strong></td>
        <td>Public repository stars</td>
        <td>16 / 128 / 512 / 4,096</td>
        <td>No (requires external stars)</td>
      </tr>
      <tr>
        <td><strong>Galaxy Brain</strong></td>
        <td>Accepted Q&amp;A Discussion answers</td>
        <td>2 / 8 / 16 / 32</td>
        <td>No (author/maintainer accepts)</td>
      </tr>
      <tr>
        <td><strong>Quickdraw</strong></td>
        <td>Issue/PR closed &le; 5 minutes</td>
        <td>1 event</td>
        <td>Yes</td>
      </tr>
      <tr>
        <td><strong>YOLO</strong></td>
        <td>PR merged without review</td>
        <td>1 event</td>
        <td>Yes</td>
      </tr>
      <tr>
        <td><strong>Public Sponsor</strong></td>
        <td>Active public GitHub Sponsorship</td>
        <td>1+ sponsorship</td>
        <td>Supports OSS creators</td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>GitHub Achievements and Profile Badges Guide</span>
    <span>Page 5</span>
  </div>
</div>

<!-- ==================== PAGE 6: RETIRED & UNRELEASED ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 05</span> &nbsp; Historical, Retired &amp; Unreleased Badges</span>
    <span>Archive &amp; Status</span>
  </div>

  <h2 class="title">Retired Milestones and Unreleased Concepts</h2>
  <p class="lead">
    Many online lists mix historical event badges and unreleased experiments together with active achievements. This page separates permanent archive records from inactive tests so you do not chase unearnable badges.
  </p>

  <h3 class="sub" style="margin-top:4px;">Retired Archive &amp; Mission Badges (No Longer Earnable)</h3>

  <div class="single-card">
    <img src="{ACV_DEF}" alt="Arctic Code Vault Contributor badge"/>
    <div style="flex:1;">
      <div class="badge-head" style="margin-bottom:4px; padding-bottom:3px;">
        <span class="badge-name">Arctic Code Vault Contributor</span>
        <span class="tag tag-gray">Retired &middot; Feb 2, 2020 Snapshot</span>
      </div>
      <p style="font-size:9.3pt; margin-bottom:3px;">Awarded to developers who authored code in any active public GitHub repository included in the <strong>02/02/2020 GitHub Archive Program snapshot</strong> stored long-term inside the Arctic World Archive vault in Svalbard, Norway.</p>
      <p style="font-size:8.9pt; color:var(--muted); margin-bottom:0;">Permanent historical record for qualifying pre-snapshot contributors; future commits cannot grant this badge. Reference: <a href="https://archiveprogram.github.com/">archiveprogram.github.com</a>.</p>
    </div>
  </div>

  <div class="single-card">
    <img src="{MARS_DEF}" alt="Mars 2020 Contributor badge"/>
    <div style="flex:1;">
      <div class="badge-head" style="margin-bottom:4px; padding-bottom:3px;">
        <span class="badge-name">Mars 2020 Contributor</span>
        <span class="tag tag-gray">Retired &middot; JPL Ingenuity Snapshot</span>
      </div>
      <p style="font-size:9.3pt; margin-bottom:3px;">Awarded in partnership with NASA Jet Propulsion Laboratory (JPL) to developers who contributed code to open-source repositories, runtimes, and frameworks (such as F Prime, Linux kernel libraries, and build tools) used by the <strong>Mars 2020 Ingenuity Helicopter</strong> mission.</p>
      <p style="font-size:8.9pt; color:var(--muted); margin-bottom:0;">Fixed to the historical mission dependency snapshot; cannot be earned retroactively.</p>
    </div>
  </div>

  <h3 class="sub">Unreleased / Inactive Achievement Concepts</h3>

  <div class="cols-2">
    <div class="badge-card">
      <div style="display:flex; gap:10px; align-items:center; margin-bottom:6px;">
        <img src="{HOYS_DEF}" alt="Heart On Your Sleeve icon" style="width:20mm; height:20mm; object-fit:contain;"/>
        <div>
          <div style="font-weight:800; font-size:10.5pt; color:var(--ink);">Heart On Your Sleeve</div>
          <span class="tag tag-amber">Unreleased / Inactive</span>
        </div>
      </div>
      <p style="font-size:9pt; margin-bottom:0;">Tracked reacting to GitHub content with a heart emoji during internal testing. Never rolled out publicly; briefly appeared on a handful of test accounts and remains inactive.</p>
    </div>

    <div class="badge-card">
      <div style="display:flex; gap:10px; align-items:center; margin-bottom:6px;">
        <img src="{OS_DEF}" alt="Open Sourcerer icon" style="width:20mm; height:20mm; object-fit:contain;"/>
        <div>
          <div style="font-weight:800; font-size:10.5pt; color:var(--ink);">Open Sourcerer</div>
          <span class="tag tag-amber">Unreleased / Inactive</span>
        </div>
      </div>
      <p style="font-size:9pt; margin-bottom:0;">Designed around having pull requests merged across multiple external public repositories. Remained experimental and is not enabled for earning on general accounts.</p>
    </div>
  </div>

  <div class="note-amber">
    <strong>Verification Warning:</strong> Third-party "achievement generator" repositories that encourage spamming empty commits, self-stars, or dummy PRs risk account suspension under GitHub Acceptable Use Policies and hurt engineering credibility when recruiters open your contribution graph.
  </div>

  <div class="foot-bar">
    <span>GitHub Achievements and Profile Badges Guide</span>
    <span>Page 6</span>
  </div>
</div>

<!-- ==================== PAGE 7: PROFILE HIGHLIGHTS & ETHICS ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 06</span> &nbsp; Profile Highlights &amp; Program Badges</span>
    <span>Account Roles</span>
  </div>

  <h2 class="title">GitHub Profile Highlights (Plans, Programs &amp; Roles)</h2>
  <p class="lead">
    Alongside Achievements in the right-hand column, GitHub displays <strong>Highlights</strong> badges just below your bio to verify active memberships, student leadership credentials, or security disclosures.
  </p>

  <table>
    <thead>
      <tr>
        <th style="width:24%;">Highlight Badge</th>
        <th style="width:36%;">How to Qualify</th>
        <th style="width:40%;">Direct Link &amp; Notes</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>{p_cell("GitHub Pro", [(logo_src("extra_icon_github.png"), 16), (logo_src("partner_github.png"), 38)], h=11)}</td>
        <td>Active paid GitHub Pro plan OR verified <strong>GitHub Student Developer Pack</strong> (free for enrolled students).</td>
        <td><a href="https://education.github.com/pack">education.github.com/pack</a><br/>Can be hidden or shown via account billing/profile preferences.</td>
      </tr>
      <tr>
        <td>{p_cell("Developer Program Member", [(logo_src("extra_github_avatar.png"), 15), (logo_src("extra_github_actions.png"), 15)], h=12)}</td>
        <td>Free registration for developers building OAuth Apps, GitHub Apps, or API integrations on GitHub.</td>
        <td><a href="https://docs.github.com/en/integrations/concepts/github-developer-program">docs.github.com/en/integrations/concepts/github-developer-program</a><br/>Register with an existing GitHub account and a valid OAuth/GitHub App.</td>
      </tr>
      <tr>
        <td>{p_cell("GitHub Campus Expert", [(logo_src("partner_github_campus_experts.png"), 42)], h=13)}</td>
        <td>Apply as a university student aged 18+ with &gt;1 year left before graduation and 6+ months on GitHub; complete the 6-week leadership training.</td>
        <td><a href="https://github.com/education/students/campus-expert">github.com/education/students/campus-expert</a><br/>Permanent recognition for accepted student community leaders.</td>
      </tr>
      <tr>
        <td>{p_cell("Security Bug Bounty Hunter", [(logo_src("extra_icon_github.png"), 16)], h=12)}</td>
        <td>Responsibly report a valid, in-scope security vulnerability accepted by GitHub Security through the official bounty program.</td>
        <td><a href="https://bounty.github.com/">bounty.github.com</a><br/>Requires triaged, confirmed severity acceptance.</td>
      </tr>
      <tr>
        <td>{p_cell("GitHub Sponsors", [(SPON_DEF, 20)], h=15)}</td>
        <td>Enabled upon joining GitHub Sponsors as a maintainer/creator receiving sponsorships or visibly sponsoring others.</td>
        <td><a href="https://github.com/sponsors/explore">github.com/sponsors/explore</a><br/>Displays creator or sponsor recognition under Highlights.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub" style="margin-top:6px;">Organic Achievement Growth Workflow (Recruiter-Ready)</h3>
  <p style="font-size:9.1pt; margin-bottom:5px;">Hiring maintainers inspect the repositories linked inside a badge modal by clicking the medallion. Building real work ensures every click shows substantial code rather than disposable sandbox repos:</p>
  <div class="cols-2">
    <div class="badge-card" style="margin-bottom:0; padding:8px 10px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
        <span style="font-weight:700; color:var(--ink);">1. Pull Shark + Pair Extraordinaire</span>
        <span style="display:inline-flex; gap:4px;"><img src="{PS_DEF}" style="height:17px; width:17px;" alt="Pull Shark"/><img src="{PE_DEF}" style="height:17px; width:17px;" alt="Pair Extraordinaire"/></span>
      </div>
      <ul style="font-size:8.7pt; margin-bottom:0;">
        <li>Work on feature branches and merge via PRs even on solo capstone repos to practice CI and clean squash history.</li>
        <li>Contribute bugfixes and test coverage to active open-source libraries via <code>good first issue</code> tickets.</li>
        <li>Pair with teammates on hackathons and course projects using <code>Co-authored-by:</code> trailers.</li>
      </ul>
    </div>
    <div class="badge-card" style="margin-bottom:0; padding:8px 10px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
        <span style="font-weight:700; color:var(--ink);">2. Galaxy Brain + Starstruck</span>
        <span style="display:inline-flex; gap:4px;"><img src="{GB_DEF}" style="height:17px; width:17px;" alt="Galaxy Brain"/><img src="{SS_DEF}" style="height:17px; width:17px;" alt="Starstruck"/></span>
      </div>
      <ul style="font-size:8.7pt; margin-bottom:0;">
        <li>Answer installation or error threads inside Q&amp;A Discussions on tools you already use in class or side projects.</li>
        <li>Publish useful starter templates, CLI utilities, or clean study notes with crisp documentation and screenshots to grow Starstruck naturally.</li>
      </ul>
    </div>
  </div>

  <div class="note" style="margin-top:8px;">
    <strong>Profile Signal Tip:</strong> Pin your top 4 to 6 real engineering repositories directly above your contribution graph, write a concise <code>username/username</code> profile README, and let Achievements serve as secondary verification of sustained collaboration.
  </div>

  <div class="foot-bar">
    <span>GitHub Achievements and Profile Badges Guide</span>
    <span>Page 7</span>
  </div>
</div>

<!-- ==================== PAGE 8: CLI AUDITS & LINKS ==================== -->
<div class="page">
  <div class="top-bar">
    <span><span class="sec-num">Section 07</span> &nbsp; Terminal Audits, Troubleshooting &amp; Official Links</span>
    <span>Verification &amp; Links</span>
  </div>

  <div style="display:flex; justify-content:space-between; align-items:center;">
    <h2 class="title" style="margin-bottom:3px;">Checking Progress via Git &amp; <code>gh</code> CLI</h2>
    <div style="display:inline-flex; gap:6px; align-items:center;">
      <img src="{logo_src("extra_git_brand.png")}" alt="Git" style="height:16px; width:auto;" />
      <img src="{logo_src("extra_github_cli.png")}" alt="GitHub CLI" style="height:16px; width:auto;" />
      <img src="{logo_src("extra_icon_github.png")}" alt="GitHub" style="height:16px; width:auto;" />
    </div>
  </div>
  <p class="lead">
    Because GitHub does not expose a dedicated public REST endpoint for achievement tiers, you can measure exact progress toward each threshold locally using Git and GitHub CLI.
  </p>

  <pre class="code"><span class="c-cm"># 1. Count all public merged PRs you authored (Pull Shark check)</span>
<span class="c-cmd">gh search prs</span> <span class="c-arg">--author=@me --merged --limit=100 --json url</span> | jq length

<span class="c-cm"># 2. Inspect your highest-starred owned public repositories (Starstruck check)</span>
<span class="c-cmd">gh repo list</span> <span class="c-arg">--source --visibility=public --limit=50 --json name,stargazerCount</span>

<span class="c-cm"># 3. Inspect co-authored commits inside a repository branch (Pair Extraordinaire check)</span>
<span class="c-cmd">git log</span> <span class="c-arg">--grep="Co-authored-by:" --oneline</span>

<span class="c-cm"># 4. Verify the commit email configured matches github.com/settings/emails</span>
<span class="c-cmd">git config</span> user.email</pre>

  <h3 class="sub">Troubleshooting Missing Badges</h3>
  <table>
    <thead>
      <tr>
        <th style="width:28%;">Symptom</th>
        <th style="width:34%;">Likely Cause</th>
        <th style="width:38%;">Resolution</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Merged PR did not trigger Pull Shark</td>
        <td>Commit author or PR account mismatch, or PR was closed without merging</td>
        <td>Verify PR shows purple <em>Merged</em> badge and email matches <code>github.com/settings/emails</code>.</td>
      </tr>
      <tr>
        <td>Pair Extraordinaire did not trigger</td>
        <td>Committed directly to <code>main</code> instead of via merged PR, or unverified co-author email</td>
        <td>Merge through a pull request and check both collaborators appear in the commit header avatars.</td>
      </tr>
      <tr>
        <td>Accepted answer ignored for Galaxy Brain</td>
        <td>Posted in General/Ideas category instead of Q&amp;A, or answered own thread</td>
        <td>Ensure category has Q&amp;A answers enabled and another user marks your reply as the answer.</td>
      </tr>
      <tr>
        <td>Private work missing from counts</td>
        <td>Private contributions &amp; achievements toggle disabled</td>
        <td>Enable <em>Include private contributions on my profile</em> / private achievements in profile settings.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="sub">Official Documentation &amp; Verification URLs (All Printable &amp; Clickable)</h3>
  <table style="font-size:8.7pt;">
    <thead>
      <tr>
        <th style="width:34%;">Resource</th>
        <th style="width:66%;">Official URL</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Personal Profile Concepts</strong></td>
        <td><a href="https://docs.github.com/en/account-and-profile/concepts/personal-profile">https://docs.github.com/en/account-and-profile/concepts/personal-profile</a></td>
      </tr>
      <tr>
        <td><strong>Private Contributions &amp; Achievements</strong></td>
        <td><a href="https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/manage-visibility-settings-for-private-contributions-and-achievements">https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/manage-visibility-settings-for-private-contributions-and-achievements</a></td>
      </tr>
      <tr>
        <td><strong>Co-Authored Commit Syntax</strong></td>
        <td><a href="https://docs.github.com/en/pull-requests/how-tos/commit-changes/creating-a-commit-with-multiple-authors">https://docs.github.com/en/pull-requests/how-tos/commit-changes/creating-a-commit-with-multiple-authors</a></td>
      </tr>
      <tr>
        <td><strong>GitHub Developer Program</strong></td>
        <td><a href="https://docs.github.com/en/integrations/concepts/github-developer-program">https://docs.github.com/en/integrations/concepts/github-developer-program</a></td>
      </tr>
      <tr>
        <td><strong>GitHub Sponsors Directory</strong></td>
        <td><a href="https://github.com/sponsors/explore">https://github.com/sponsors/explore</a></td>
      </tr>
      <tr>
        <td><strong>GitHub Security Bug Bounty</strong></td>
        <td><a href="https://bounty.github.com/">https://bounty.github.com/</a></td>
      </tr>
      <tr>
        <td><strong>GitHub Archive Program (Arctic Vault)</strong></td>
        <td><a href="https://archiveprogram.github.com/">https://archiveprogram.github.com/</a></td>
      </tr>
    </tbody>
  </table>

  <div class="foot-bar">
    <span>GitHub Achievements and Profile Badges Guide &middot; Print Reference</span>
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

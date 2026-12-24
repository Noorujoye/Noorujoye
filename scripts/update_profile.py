from collections import Counter
from datetime import datetime, timedelta, timezone
import html
import json
import math
import os
from pathlib import Path
import re
import urllib.request

GITHUB_USER = "Noorujoye"
LEETCODE_USER = "Noorain_Warsi"
README_PATH = Path("README.md")
ASSETS_DIR = Path("assets")
IST = timezone(timedelta(hours=5, minutes=30))

COORDS_LABEL = "22.7196° N · 75.8577° E · INDORE"

LANG_COLORS = {
    "Java": "#F89820",
    "JavaScript": "#F59E0B",
    "TypeScript": "#3B82F6",
    "Python": "#38BDF8",
    "HTML": "#F97316",
}

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "card": "#161B22",
        "tile": "#0D1117",
        "border": "#30363D",
        "grid": "#8B949E",
        "grid_opacity": "0.14",
        "text": "#F0F6FC",
        "muted": "#8B949E",
        "subtle": "#6E7681",
        "pill_bg": "#161B22",
        "track": "#21262D",
        "sky": "#38BDF8",
        "indigo": "#818CF8",
        "green": "#3FB950",
        "amber": "#F59E0B",
        "rose": "#F43F5E",
        "glow_opacity": "0.16",
    },
    "light": {
        "bg": "#FFFFFF",
        "card": "#F8FAFC",
        "tile": "#FFFFFF",
        "border": "#E2E8F0",
        "grid": "#94A3B8",
        "grid_opacity": "0.22",
        "text": "#0F172A",
        "muted": "#475569",
        "subtle": "#64748B",
        "pill_bg": "#F1F5F9",
        "track": "#E2E8F0",
        "sky": "#0284C7",
        "indigo": "#4F46E5",
        "green": "#16A34A",
        "amber": "#D97706",
        "rose": "#E11D48",
        "glow_opacity": "0.11",
    },
}


def esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def truncate(text: str, max_len: int) -> str:
    clean = " ".join(text.split())
    return clean if len(clean) <= max_len else clean[: max_len - 1].rstrip() + "…"


def http_json(url: str, data: dict | None = None, headers: dict | None = None) -> dict | list:
    req_headers = {"User-Agent": "Noorujoye-Profile-Updater/2.0"}
    if headers:
        req_headers.update(headers)
    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=body, headers=req_headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_leetcode() -> dict:
    query = """
    query getProfile($username: String!) {
      matchedUser(username: $username) {
        submitStats: submitStatsGlobal {
          acSubmissionNum { difficulty count }
        }
      }
      recentAcSubmissionList(username: $username, limit: 8) {
        title
        titleSlug
        timestamp
      }
    }
    """
    payload = http_json(
        "https://leetcode.com/graphql",
        data={"query": query, "variables": {"username": LEETCODE_USER}},
        headers={
            "Referer": "https://leetcode.com",
            "User-Agent": "Mozilla/5.0",
        },
    )
    data = payload["data"]
    counts = {item["difficulty"]: item["count"] for item in data["matchedUser"]["submitStats"]["acSubmissionNum"]}

    deduped = []
    seen_slugs = set()
    for sub in data.get("recentAcSubmissionList") or []:
        slug = sub["titleSlug"]
        if slug in seen_slugs:
            continue
        seen_slugs.add(slug)
        deduped.append(sub)
        if len(deduped) == 5:
            break

    return {
        "all": counts.get("All", 0),
        "easy": counts.get("Easy", 0),
        "medium": counts.get("Medium", 0),
        "hard": counts.get("Hard", 0),
        "recent": deduped,
    }


def fetch_github() -> dict:
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    user = http_json(f"https://api.github.com/users/{GITHUB_USER}", headers=headers)
    repos = http_json(f"https://api.github.com/users/{GITHUB_USER}/repos?sort=pushed&per_page=100", headers=headers)
    own_repos = [r for r in repos if not r.get("fork") and r.get("name") != GITHUB_USER]

    lang_counts = Counter(r["language"] for r in own_repos if r.get("language"))
    top_lang = lang_counts.most_common(1)[0][0] if lang_counts else "Java"

    latest_push = "Today"
    if repos:
        latest_dt = datetime.fromisoformat(repos[0]["pushed_at"].replace("Z", "+00:00")).astimezone(IST)
        latest_push = latest_dt.strftime("%d %b")

    return {
        "public_repos": user.get("public_repos", len(repos)),
        "top_lang": top_lang,
        "latest_push": latest_push,
        "recent_repos": own_repos[:4],
    }


def render_hero_svg(mode: str, lc: dict, gh: dict) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 220" width="860" height="220" role="img" aria-label="Noorain Warsi Backend Engineering Banner">
  <defs>
    <pattern id="dotGrid-{mode}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['grid']}" opacity="{t['grid_opacity']}" />
    </pattern>
    <radialGradient id="ambient-{mode}" cx="86%" cy="22%" r="55%">
      <stop offset="0%" stop-color="{t['sky']}" stop-opacity="{t['glow_opacity']}" />
      <stop offset="55%" stop-color="{t['indigo']}" stop-opacity="{t['glow_opacity']}" />
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="accentBar-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['sky']}" />
      <stop offset="100%" stop-color="{t['indigo']}" />
    </linearGradient>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      @keyframes pulseDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      .pulse {{ animation: pulseDot 2.4s ease-in-out infinite; }}
    </style>
  </defs>

  <rect x="1" y="1" width="858" height="218" rx="16" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2" />
  <rect x="1" y="1" width="858" height="218" rx="16" fill="url(#dotGrid-{mode})" />
  <rect x="1" y="1" width="858" height="218" rx="16" fill="url(#ambient-{mode})" />

  <!-- Window chrome & coordinates telemetry pill -->
  <circle cx="28" cy="28" r="4.8" fill="#FF5F56" />
  <circle cx="44" cy="28" r="4.8" fill="#FFBD2E" />
  <circle cx="60" cy="28" r="4.8" fill="#27C93F" />
  <text x="78" y="32" class="mono" font-size="11.5" fill="{t['subtle']}">~/noorain-warsi/backend-systems</text>

  <rect x="572" y="15" width="264" height="26" rx="13" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="1" />
  <circle cx="588" cy="28" r="4" fill="{t['green']}" class="pulse" />
  <text x="600" y="32" class="mono" font-size="10.8" font-weight="600" fill="{t['muted']}">{esc(COORDS_LABEL)}</text>

  <!-- Subtle backend architecture node motif on right -->
  <g opacity="0.72">
    <rect x="652" y="64" width="184" height="96" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1" />
    <text x="668" y="84" class="mono" font-size="10" font-weight="700" fill="{t['subtle']}">SYSTEM PIPELINE</text>
    <rect x="668" y="96" width="44" height="22" rx="6" fill="{t['tile']}" stroke="{t['sky']}" stroke-width="1" />
    <text x="690" y="110" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['sky']}">API</text>
    <line x1="712" y1="107" x2="726" y2="107" stroke="{t['subtle']}" stroke-width="1.2" />
    <rect x="726" y="96" width="44" height="22" rx="6" fill="{t['tile']}" stroke="{t['indigo']}" stroke-width="1" />
    <text x="748" y="110" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['indigo']}">BATCH</text>
    <line x1="770" y1="107" x2="784" y2="107" stroke="{t['subtle']}" stroke-width="1.2" />
    <rect x="784" y="96" width="36" height="22" rx="6" fill="{t['tile']}" stroke="{t['green']}" stroke-width="1" />
    <text x="802" y="110" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['green']}">DB</text>
    <text x="668" y="142" class="mono" font-size="10" fill="{t['muted']}">Spring · Redis · Postgres</text>
  </g>

  <!-- Main identity & role -->
  <text x="28" y="94" class="sans" font-size="36" font-weight="800" letter-spacing="-0.8" fill="{t['text']}">Noorain Warsi</text>
  <rect x="28" y="106" width="56" height="3.5" rx="1.75" fill="url(#accentBar-{mode})" />
  <text x="28" y="134" class="sans" font-size="15.5" font-weight="600" fill="{t['sky']}">Java Backend Engineer <tspan fill="{t['muted']}" font-weight="400">· Distributed Systems &amp; Cloud APIs</tspan></text>
  <text x="28" y="158" class="sans" font-size="12.5" fill="{t['muted']}">B.Tech CSE '27 · Java 21 · Spring Boot 4 · PostgreSQL · Redis · Docker · Azure</text>

  <!-- Bottom telemetry bar -->
  <line x1="28" y1="176" x2="832" y2="176" stroke="{t['border']}" stroke-width="1" />

  <circle cx="34" cy="197" r="3.8" fill="{t['amber']}" />
  <text x="45" y="201" class="mono" font-size="11.5" fill="{t['muted']}">LEETCODE <tspan font-weight="700" fill="{t['text']}">{lc['all']} SOLVED</tspan></text>

  <circle cx="242" cy="197" r="3.8" fill="{t['sky']}" />
  <text x="253" y="201" class="mono" font-size="11.5" fill="{t['muted']}">REPOS <tspan font-weight="700" fill="{t['text']}">{gh['public_repos']} PUBLIC</tspan></text>

  <circle cx="430" cy="197" r="3.8" fill="{t['indigo']}" />
  <text x="441" y="201" class="mono" font-size="11.5" fill="{t['muted']}">ZONE <tspan font-weight="700" fill="{t['text']}">IST UTC+5:30</tspan></text>

  <circle cx="622" cy="197" r="3.8" fill="{t['green']}" />
  <text x="633" y="201" class="mono" font-size="11.5" fill="{t['muted']}">STATUS <tspan font-weight="700" fill="{t['green']}">OPEN TO ROLES</tspan></text>
</svg>
"""


def render_stats_svg(mode: str, lc: dict, gh: dict, now_ist: datetime) -> str:
    t = THEMES[mode]
    total = max(lc["all"], 1)
    r = 44
    circ = 2 * math.pi * r

    easy_len = circ * (lc["easy"] / total)
    med_len = circ * (lc["medium"] / total)
    hard_len = max(circ - easy_len - med_len, 0.0) if lc["hard"] > 0 else 0.0

    def bar_w(val: int) -> float:
        return round(max(6.0, 236.0 * (val / total)) if val > 0 else 0.0, 1)

    latest_lc = "No recent accepted submissions"
    if lc["recent"]:
        sub = lc["recent"][0]
        dt = datetime.fromtimestamp(int(sub["timestamp"]), tz=IST).strftime("%d %b")
        latest_lc = f"{truncate(sub['title'], 34)} ({dt})"

    repo_rows = []
    y_positions = [146, 176, 206]
    for idx, repo in enumerate(gh["recent_repos"][:3]):
        y = y_positions[idx]
        lang = repo.get("language") or "Code"
        lang_color = LANG_COLORS.get(lang, t["sky"])
        pushed = datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00")).astimezone(IST).strftime("%d %b")
        name = truncate(repo["name"], 36)
        repo_rows.append(
            f'  <circle cx="468" cy="{y - 4}" r="4" fill="{lang_color}" />\n'
            f'  <text x="480" y="{y}" class="sans" font-size="12" font-weight="600" fill="{t["text"]}">{esc(name)}</text>\n'
            f'  <text x="834" y="{y}" text-anchor="end" class="mono" font-size="11" fill="{t["muted"]}">{esc(lang)} · {esc(pushed)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 256" width="860" height="256" role="img" aria-label="LeetCode and GitHub Live Dashboard">
  <defs>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>

  <!-- Left Card: LeetCode Analytics -->
  <rect x="1" y="1" width="420" height="254" rx="16" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2" />
  <text x="24" y="30" class="mono" font-size="11" font-weight="700" letter-spacing="0.8" fill="{t['subtle']}">LEETCODE ANALYTICS</text>
  <text x="396" y="30" text-anchor="end" class="mono" font-size="11.5" font-weight="600" fill="{t['amber']}">@{esc(LEETCODE_USER)}</text>

  <!-- Donut Chart -->
  <circle cx="84" cy="116" r="{r}" fill="none" stroke="{t['track']}" stroke-width="9.5" />
  <g transform="rotate(-90 84 116)">
    <circle cx="84" cy="116" r="{r}" fill="none" stroke="{t['green']}" stroke-width="9.5"
            stroke-dasharray="{easy_len:.2f} {circ:.2f}" stroke-dashoffset="0" />
    <circle cx="84" cy="116" r="{r}" fill="none" stroke="{t['amber']}" stroke-width="9.5"
            stroke-dasharray="{med_len:.2f} {circ:.2f}" stroke-dashoffset="{-easy_len:.2f}" />
    <circle cx="84" cy="116" r="{r}" fill="none" stroke="{t['rose']}" stroke-width="9.5"
            stroke-dasharray="{hard_len:.2f} {circ:.2f}" stroke-dashoffset="{-(easy_len + med_len):.2f}" />
  </g>
  <text x="84" y="119" text-anchor="middle" class="sans" font-size="25" font-weight="800" fill="{t['text']}">{lc['all']}</text>
  <text x="84" y="135" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{t['muted']}">SOLVED</text>

  <!-- Difficulty Progress Bars -->
  <text x="160" y="84" class="sans" font-size="12" font-weight="600" fill="{t['muted']}">Easy</text>
  <text x="396" y="84" text-anchor="end" class="mono" font-size="12" font-weight="700" fill="{t['green']}">{lc['easy']}</text>
  <rect x="160" y="91" width="236" height="6.5" rx="3.25" fill="{t['track']}" />
  <rect x="160" y="91" width="{bar_w(lc['easy'])}" height="6.5" rx="3.25" fill="{t['green']}" />

  <text x="160" y="120" class="sans" font-size="12" font-weight="600" fill="{t['muted']}">Medium</text>
  <text x="396" y="120" text-anchor="end" class="mono" font-size="12" font-weight="700" fill="{t['amber']}">{lc['medium']}</text>
  <rect x="160" y="127" width="236" height="6.5" rx="3.25" fill="{t['track']}" />
  <rect x="160" y="127" width="{bar_w(lc['medium'])}" height="6.5" rx="3.25" fill="{t['amber']}" />

  <text x="160" y="156" class="sans" font-size="12" font-weight="600" fill="{t['muted']}">Hard</text>
  <text x="396" y="156" text-anchor="end" class="mono" font-size="12" font-weight="700" fill="{t['rose']}">{lc['hard']}</text>
  <rect x="160" y="163" width="236" height="6.5" rx="3.25" fill="{t['track']}" />
  <rect x="160" y="163" width="{bar_w(lc['hard'])}" height="6.5" rx="3.25" fill="{t['rose']}" />

  <!-- Latest Problem Footer -->
  <line x1="24" y1="190" x2="396" y2="190" stroke="{t['border']}" stroke-width="1" />
  <text x="24" y="211" class="mono" font-size="10" font-weight="700" letter-spacing="0.8" fill="{t['subtle']}">LATEST ACCEPTED SUBMISSION</text>
  <text x="24" y="232" class="sans" font-size="12.5" font-weight="600" fill="{t['text']}">{esc(latest_lc)}</text>

  <!-- Right Card: GitHub Telemetry -->
  <rect x="439" y="1" width="420" height="254" rx="16" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2" />
  <text x="462" y="30" class="mono" font-size="11" font-weight="700" letter-spacing="0.8" fill="{t['subtle']}">GITHUB PULSE</text>
  <text x="834" y="30" text-anchor="end" class="mono" font-size="11" fill="{t['muted']}">Sync: {esc(now_ist.strftime('%d %b %H:%M IST'))}</text>

  <!-- 3 KPI Mini Tiles -->
  <rect x="462" y="46" width="116" height="54" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1" />
  <text x="474" y="65" class="mono" font-size="9.5" font-weight="700" fill="{t['subtle']}">PUBLIC REPOS</text>
  <text x="474" y="88" class="sans" font-size="20" font-weight="800" fill="{t['text']}">{gh['public_repos']}</text>

  <rect x="590" y="46" width="116" height="54" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1" />
  <text x="602" y="65" class="mono" font-size="9.5" font-weight="700" fill="{t['subtle']}">TOP LANGUAGE</text>
  <text x="602" y="88" class="sans" font-size="20" font-weight="800" fill="{t['sky']}">{esc(gh['top_lang'])}</text>

  <rect x="718" y="46" width="116" height="54" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1" />
  <text x="730" y="65" class="mono" font-size="9.5" font-weight="700" fill="{t['subtle']}">LAST PUSH</text>
  <text x="730" y="88" class="sans" font-size="19" font-weight="800" fill="{t['green']}">{esc(gh['latest_push'])}</text>

  <line x1="462" y1="116" x2="834" y2="116" stroke="{t['border']}" stroke-width="1" />
{chr(10).join(repo_rows)}
  <text x="462" y="236" class="mono" font-size="10" fill="{t['subtle']}">Auto-updated on push &amp; 6h cron via GitHub Actions</text>
</svg>
"""


def replace_block(content: str, tag: str, new_body: str) -> str:
    pattern = re.compile(rf"(<!-- {tag}:START -->)(.*?)(<!-- {tag}:END -->)", re.DOTALL)
    if not pattern.search(content):
        raise RuntimeError(f"Missing marker pair <!-- {tag}:START --> / <!-- {tag}:END --> in {README_PATH}")
    return pattern.sub(rf"\1\n{new_body.strip()}\n\3", content, count=1)


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    lc = fetch_leetcode()
    gh = fetch_github()
    now_ist = datetime.now(IST)

    for mode in ("dark", "light"):
        (ASSETS_DIR / f"hero-{mode}.svg").write_text(render_hero_svg(mode, lc, gh), encoding="utf-8")
        (ASSETS_DIR / f"stats-{mode}.svg").write_text(render_stats_svg(mode, lc, gh, now_ist), encoding="utf-8")

    if not README_PATH.exists():
        return

    readme = README_PATH.read_text(encoding="utf-8")
    now_str = now_ist.strftime("%d %b %Y, %I:%M %p IST")

    lc_lines = []
    for sub in lc["recent"]:
        dt = datetime.fromtimestamp(int(sub["timestamp"]), tz=IST).strftime("%d %b %Y")
        lc_lines.append(f'- [{sub["title"]}](https://leetcode.com/problems/{sub["titleSlug"]}/) · `{dt}`')

    lc_block = (
        f'**LeetCode (`@{LEETCODE_USER}`)** — **{lc["all"]}** solved '
        f'(`Easy {lc["easy"]}` · `Medium {lc["medium"]}` · `Hard {lc["hard"]}`) · Updated `{now_str}`\n\n'
        + ("\n".join(lc_lines) if lc_lines else "- No recent submissions fetched")
    )

    repo_lines = []
    for r in gh["recent_repos"]:
        lang = r.get("language") or "Code"
        desc = (r.get("description") or "").strip()
        pushed = datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00")).astimezone(IST).strftime("%d %b %Y")
        suffix = f" — {desc}" if desc else ""
        repo_lines.append(f'- [{r["name"]}]({r["html_url"]}) (`{lang}` · `{pushed}`){suffix}')

    gh_block = "**Recently Active GitHub Repositories**\n\n" + "\n".join(repo_lines)

    updated = replace_block(readme, "LEETCODE", lc_block)
    updated = replace_block(updated, "GITHUB", gh_block)

    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()

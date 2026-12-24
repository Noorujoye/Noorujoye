from datetime import datetime, timedelta, timezone
import json
import os
import re
import urllib.request

GITHUB_USER = "Noorujoye"
LEETCODE_USER = "Noorain_Warsi"
README_PATH = "README.md"
IST = timezone(timedelta(hours=5, minutes=30))


def http_json(url: str, data: dict | None = None, headers: dict | None = None) -> dict | list:
    req_headers = {"User-Agent": "Noorujoye-Profile-Updater/1.0"}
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
      recentAcSubmissionList(username: $username, limit: 5) {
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
    recent = data.get("recentAcSubmissionList") or []
    return {
        "all": counts.get("All", 0),
        "easy": counts.get("Easy", 0),
        "medium": counts.get("Medium", 0),
        "hard": counts.get("Hard", 0),
        "recent": recent,
    }


def fetch_github() -> dict:
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    user = http_json(f"https://api.github.com/users/{GITHUB_USER}", headers=headers)
    repos = http_json(f"https://api.github.com/users/{GITHUB_USER}/repos?sort=pushed&per_page=100", headers=headers)
    own_repos = [r for r in repos if not r.get("fork") and r.get("name") != GITHUB_USER]
    recent_repos = own_repos[:4]
    return {
        "public_repos": user.get("public_repos", len(repos)),
        "recent_repos": recent_repos,
    }


def replace_block(content: str, tag: str, new_body: str) -> str:
    pattern = re.compile(rf"(<!-- {tag}:START -->)(.*?)(<!-- {tag}:END -->)", re.DOTALL)
    if not pattern.search(content):
        raise RuntimeError(f"Missing marker pair <!-- {tag}:START --> / <!-- {tag}:END --> in {README_PATH}")
    return pattern.sub(rf"\1\n{new_body.strip()}\n\3", content, count=1)


def main() -> None:
    with open(README_PATH, "r", encoding="utf-8") as f:
        readme = f.read()

    lc = fetch_leetcode()
    gh = fetch_github()
    now_ist = datetime.now(IST).strftime("%d %b %Y, %I:%M %p IST")

    lc_badge = (
        f'<a href="https://leetcode.com/{LEETCODE_USER}">'
        f'<img src="https://img.shields.io/badge/LeetCode-{lc["all"]}%20Solved-FFA116?style=flat-square&logo=leetcode&logoColor=black" alt="LeetCode Solved" />'
        f"</a>"
    )
    repos_badge = (
        f'<img src="https://img.shields.io/badge/Public%20Repos-{gh["public_repos"]}-2563EB?style=flat-square&logo=github&logoColor=white" alt="Public Repositories" />'
    )

    recent_lines = []
    seen_slugs = set()
    for sub in lc["recent"]:
        slug = sub["titleSlug"]
        if slug in seen_slugs:
            continue
        seen_slugs.add(slug)
        solved_on = datetime.fromtimestamp(int(sub["timestamp"]), tz=IST).strftime("%d %b %Y")
        recent_lines.append(f'- [{sub["title"]}](https://leetcode.com/problems/{slug}/) *({solved_on})*')

    lc_block = (
        f"| Metric | Value | Breakdown |\n"
        f"| :--- | :--- | :--- |\n"
        f'| **Total Solved** | **{lc["all"]}** | `Easy: {lc["easy"]}` · `Medium: {lc["medium"]}` · `Hard: {lc["hard"]}` |\n'
        f"| **Profile** | [@{LEETCODE_USER}](https://leetcode.com/{LEETCODE_USER}) | Solutions Repo: [LeetCode_Solutions](https://github.com/{GITHUB_USER}/LeetCode_Solutions) |\n"
        f"| **Last Updated** | `{now_ist}` | Auto-synced via GitHub Actions |\n\n"
        f"**Recently Accepted on LeetCode:**\n"
        + ("\n".join(recent_lines) if recent_lines else "- No recent submissions fetched")
    )

    repo_lines = []
    for r in gh["recent_repos"]:
        lang = r.get("language") or "Multi-language"
        desc = (r.get("description") or "Engineering repository").strip()
        pushed = datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00")).astimezone(IST).strftime("%d %b %Y")
        repo_lines.append(f'- [{r["name"]}]({r["html_url"]}) (`{lang}` · updated `{pushed}`) — {desc}')

    gh_block = f"**Recently Active Repositories** *(Auto-updated in IST)*:\n" + "\n".join(repo_lines)

    updated = readme
    updated = replace_block(updated, "LEETCODE_BADGE", lc_badge)
    updated = replace_block(updated, "REPOS_BADGE", repos_badge)
    updated = replace_block(updated, "LEETCODE", lc_block)
    updated = replace_block(updated, "GITHUB", gh_block)

    if updated != readme:
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(updated)
        print("README.md updated.")
    else:
        print("No changes detected.")


if __name__ == "__main__":
    main()
import json
import os
import re
import urllib.request

BASE_GH = "https://" + "https://github.com"
BADGE_IMG = "https://" + "awesome.re/badge.svg"
BADGE_URL = "https://" + "awesome.re"

with open("projects.json", "r", encoding="utf-8") as f:
    sections = json.load(f)

os.makedirs("assets", exist_ok=True)
lines = [
    f"# Everything Blood [![Awesome]({BADGE_IMG})]({BADGE_URL})\n",
    f"> A curated directory of apps, libraries, tools, and projects built with the [Blood]({BASE_GH}anomalyco/blood) programming language.\n",
    "## Contents\n",
]

# 自动生成目录导航
for section in sections.keys():
    anchor = re.sub(r"[^a-z0-9\s-]", "", section.lower()).strip().replace(" ", "-")
    lines.append(f"- [{section}](#{anchor})")

lines.append("\n---")

# 渲染分类与项目条目
for section, items in sections.items():
    lines.append(f"\n## {section}\n")
    for item in items:
        repo = item["repo"]
        desc = item["desc"]
        name = repo.split("/")[1]
        url = f"{BASE_GH}{repo}"
        img_path = f"assets/{repo.replace('/', '_')}.png"

        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            html = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", "ignore")
            m = re.search(r'<meta property="og:image" content="([^"]+)"', html)
            if m:
                urllib.request.urlretrieve(m.group(1), img_path)
        except Exception:
            pass

        lines.append(f"- **[{name}]({url})** — {desc}")
        if os.path.exists(img_path):
            lines.append(
                f'  <details><summary>Preview</summary><img src="{img_path}" width="600" alt="{name} preview" /></details>'
            )

lines.append("\n---\n\n## Contributing\n\nPull requests are welcome! Simply add a new entry to `projects.json` and open a PR.\n")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("Successfully generated README.md from projects.json!")

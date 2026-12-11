import json
import re
import urllib.request

API = "https://api.github.com/orgs/eslahchi-lab/repos?per_page=100&type=public"

req = urllib.request.Request(API, headers={"Accept": "application/vnd.github+json", "User-Agent": "mr-eslahchi-profile"})
with urllib.request.urlopen(req) as resp:
    repos = json.load(resp)

lines = []
for repo in sorted(repos, key=lambda r: r["name"].lower()):
    if repo["name"] == ".github":
        continue
    desc = (repo.get("description") or "").strip()
    line = f"- [{repo['name']}]" + f"({repo['html_url']})"
    if desc:
        line += " \u2014 " + desc
    lines.append(line)

block = "<!-- LAB-REPOS:START -->\n" + "\n".join(lines) + "\n<!-- LAB-REPOS:END -->"

with open("README.md", encoding="utf-8") as f:
    content = f.read()

new = re.sub(r"<!-- LAB-REPOS:START -->.*?<!-- LAB-REPOS:END -->", block, content, flags=re.S)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(new)

print(f"Listed {len(lines)} lab repositories.")

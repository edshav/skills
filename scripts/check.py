#!/usr/bin/env python3
"""Repo consistency check: skill folders, marketplace entries, install lines, evals JSON, harness-audit numbering."""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
errors = []
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
readme = (root / "README.md").read_text()
plugin_of = {}  # skill dir -> plugin name
for p in market["plugins"]:
    if f"/plugin install {p['name']} --marketplace edshav/skills" not in readme:
        errors.append(f"README.md: no '/plugin install {p['name']} --marketplace edshav/skills' line")
    # shortcut: skill paths resolve from the repo root, true while every local plugin has source "./"
    for s in p.get("skills", []):
        d = s.removeprefix("./").rstrip("/")
        if not (root / d / "SKILL.md").is_file():
            errors.append(f"marketplace.json: plugin {p['name']} points at {s}, which has no SKILL.md")
        plugin_of[d] = p["name"]

for skill in sorted(root.glob("*/SKILL.md")):
    d = skill.parent.name
    for f in ("README.md", "LICENSE"):
        if not (skill.parent / f).is_file():
            errors.append(f"{d}/: missing {f}")
    parts = skill.read_text().split("---", 2)
    m = len(parts) == 3 and re.search(r"^name:\s*['\"]?([^'\"\s]+)", parts[1], re.M)
    if not m or m.group(1) != d:
        errors.append(f"{d}/SKILL.md: frontmatter name should be {d}")
    if d not in plugin_of:
        errors.append(f"{d}/: no plugin entry in .claude-plugin/marketplace.json")

for ev in sorted(root.glob("*/evals/*.json")):
    try:
        json.loads(ev.read_text())
    except json.JSONDecodeError as e:
        errors.append(f"{ev.relative_to(root)}: invalid JSON: {e}")

text = (root / "harness-audit/ideas.md").read_text()
ideas = [int(n) for n in re.findall(r"^### (\d+)\.", text, re.M)]
if ideas != list(range(1, len(ideas) + 1)):
    errors.append(f"harness-audit/ideas.md: idea headings should run 1..N in order, got {ideas}")
section = text.partition("\n## Questions for a harness audit\n")[2].partition("\n## ")[0]
_, *parts = re.split(r"^(\d+)\. ", section, flags=re.M)  # number, body, number, body, ...
questions = [int(n) for n in parts[::2]]
if not questions or questions != list(range(1, len(questions) + 1)):
    errors.append(f"harness-audit/ideas.md: questions should run 1..N in order, at least one, got {questions}")
for q, body in zip(questions, parts[1::2]):
    cited = re.search(r"\(([\d,\s]+)\)\s*$", body)
    if not cited:
        errors.append(f"harness-audit/ideas.md: question {q} should end with the ideas it cites, like (1, 2)")
        continue
    for n in re.findall(r"\d+", cited.group(1)):
        if int(n) not in ideas:
            errors.append(f"harness-audit/ideas.md: question {q} cites idea {n}, which does not exist")

print("\n".join(errors) or "ok")
sys.exit(1 if errors else 0)

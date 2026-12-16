#!/usr/bin/env python3
"""Check every skill in the pack. Standard library only.

Checks: frontmatter (name, description, allowed keys); no raw source files or pointers to them;
references in sync with shared/; the feedback section; length. When the original source text is
available (it is kept outside the pack), also checks that every quoted rule is word for word and
that each of the 14 rules is carried by at least one skill.

Usage: python3 scripts/check_pack.py [pack-dir] [--source FILE ...]
By default the original source is looked for next to the pack:
  first-principles-rules-raw.md and first-principles-thinking-raw.md
"""
import argparse
import re
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("pack", nargs="?", default=Path(__file__).resolve().parent.parent, type=Path)
ap.add_argument("--source", action="append", type=Path, help="original source text to check quotes against")
args = ap.parse_args()

PACK = args.pack
SHARED = PACK / "shared"
ALLOWED = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
SYNCED = ["facts-in-software.md"]
RAW_NAMES = {"rules-raw.md", "source-text.md"}

sources = args.source or [PACK.parent / "first-principles-rules-raw.md", PACK.parent / "first-principles-thinking-raw.md"]
sources = [s for s in sources if s.exists()]
src_text = "\n".join(s.read_text() for s in sources)
rules = []
for s in sources:
    if "rules" in s.name:
        rules = [r.strip() for r in re.findall(r"RULE\n(.+)", s.read_text())]

problems = 0


def bad(where, msg):
    global problems
    problems += 1
    print(f"  FAIL {where}: {msg}")


# The pack must not carry raw pages or raw copies of the source.
for f in PACK.rglob("*"):
    if f.is_file() and "evals" not in f.parts and "dist" not in f.parts and (f.name in RAW_NAMES or re.fullmatch(r"page-\d+\.md", f.name)):
        bad(str(f.relative_to(PACK)), "raw source file inside the pack")

carried = set()
for skill_md in sorted(PACK.glob("skills/*/SKILL.md")):
    folder = skill_md.parent.name
    text = skill_md.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        bad(folder, "no frontmatter")
        continue
    fm = {}
    for line in m.group(1).splitlines():
        if re.match(r"^[A-Za-z-]+:", line):
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip()
    extra = set(fm) - ALLOWED
    if extra:
        bad(folder, f"unexpected frontmatter keys {sorted(extra)}")
    name, desc = fm.get("name", ""), fm.get("description", "")
    if name != folder:
        bad(folder, f"name '{name}' does not match folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        bad(folder, "name is not kebab-case or is too long")
    if not desc:
        bad(folder, "missing description")
    if len(desc) > 1024:
        bad(folder, f"description is {len(desc)} characters (max 1024)")
    if "<" in desc or ">" in desc:
        bad(folder, "description contains angle brackets")

    # Pointers to the old in-pack raw files. Naming the original files kept outside the pack is fine.
    for hit in re.findall(r"source-text\.md|(?<!first-principles-)rules-raw\.md|Section \d\d", text):
        bad(folder, f"points at the raw source ('{hit}'); carry the content in the skill instead")

    quotes = 0
    sec = re.search(r"## From the source\n(.*?)\n## ", text, re.S)
    if folder != "improve-first-principles-pack":
        if not sec:
            bad(folder, "no '## From the source' section")
        else:
            for line in sec.group(1).splitlines():
                if line.startswith("> "):
                    quotes += 1
                    q = line[2:].strip()
                    if q in rules:
                        carried.add(q)
                    if src_text and q not in src_text:
                        bad(folder, f"quote not word for word: {q[:70]}")

    if "## After you finish: leave feedback on this skill" not in text and folder != "improve-first-principles-pack":
        bad(folder, "feedback section missing")

    refs = skill_md.parent / "references"
    for f in SYNCED:
        r = refs / f
        if not r.exists() or r.read_text() != (SHARED / f).read_text():
            bad(folder, f"references/{f} is out of sync with shared/ (run scripts/sync-references.sh)")

    lines = text.count("\n")
    if lines > 500:
        bad(folder, f"SKILL.md is {lines} lines (keep under 500)")
    print(f"ok   {folder:32} {lines:4} lines, {quotes:2} quoted lines")

# Plugin manifests for each tool must parse and agree on the version.
import json
MANIFESTS = ["plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json",
             ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json", "skills.sh.json"]
versions = {}
for m in MANIFESTS:
    f = PACK / m
    if not f.exists():
        continue
    try:
        data = json.loads(f.read_text())
    except ValueError as e:
        bad(m, f"invalid JSON: {e}")
        continue
    if "version" in data:
        versions[m] = data["version"]
if len(set(versions.values())) > 1:
    bad("manifests", f"versions differ: {versions}")
elif versions:
    print(f"\nmanifests: {len(versions)} agree on version {next(iter(versions.values()))}")

if not sources:
    print("\nnote: original source not found next to the pack, so quotes were not checked word for word (pass --source FILE)")
elif rules:
    missing = [r for r in rules if r not in carried]
    for r in missing:
        bad("pack", f"rule not carried by any skill: {r[:70]}")
    print(f"\nrules carried: {len(rules) - len(missing)}/{len(rules)} (checked against {', '.join(s.name for s in sources)})")

print(f"\n{problems} problem(s)")
sys.exit(1 if problems else 0)

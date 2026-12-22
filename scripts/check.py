"""Validate skills, manifests, and local links."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def broken_links(root):
    """Return local Markdown links that do not resolve, or that leave their skill."""
    problems = []
    files = [root / "README.md", root / "AGENTS.md", *(root / "docs").rglob("*.md"),
             *(root / "skills").rglob("*.md")]
    for file in files:
        parts = file.relative_to(root).parts
        boundary = root.joinpath(*parts[:2]) if parts[0] == "skills" else root
        for link in re.findall(r"\]\(([^)\s]+)", file.read_text()):
            target = link.split("#")[0]
            if not target or re.match(r"[a-z][a-z0-9+.-]*:", target, re.IGNORECASE):
                continue
            path = (file.parent / target).resolve()
            if not path.exists() or not path.is_relative_to(boundary.resolve()):
                problems.append(f"{file.relative_to(root)}: {link}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", type=Path, required=True)
    args = parser.parse_args()
    schema = json.loads(args.schema.read_text())
    Draft202012Validator.check_schema(schema)
    portable = json.loads((ROOT / "plugin.json").read_text())
    Draft202012Validator(schema).validate(portable)
    claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    for field in ("name", "version", "description", "author", "homepage", "repository",
                  "license", "keywords"):
        if portable[field] != claude[field]:
            parser.exit(1, f"Manifest field differs: {field}\n")
    marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    entry = next((item for item in marketplace["plugins"] if item["name"] == portable["name"]), None)
    if entry is None or entry["description"] != portable["description"]:
        parser.exit(1, "Marketplace entry does not match the plugin name and description.\n")
    if problems := broken_links(ROOT):
        parser.exit(1, "Broken local links:\n" + "\n".join(problems) + "\n")
    skills = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    if not skills:
        parser.exit(1, "No skill directories found.\n")
    for skill in skills:
        subprocess.run([sys.executable, "-m", "skills_ref.cli", "validate", str(skill)], check=True)
    subprocess.run(["claude", "plugin", "validate", str(ROOT / ".claude-plugin/plugin.json"),
                    "--strict"], check=True)
    subprocess.run(["claude", "plugin", "validate", str(ROOT / ".claude-plugin/marketplace.json"),
                    "--strict"], check=True)
    print("Skills, manifests, and local links validated.")


if __name__ == "__main__":
    main()

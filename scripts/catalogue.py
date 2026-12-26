"""Generate and check the skill directory without loading or running any skill."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- catalogue:start -->", "<!-- catalogue:end -->"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def table(entries):
    lines = ["| Skill | When to use it | Try it in Codex |", "| --- | --- | --- |"]
    seen = set()
    for entry in sorted(entries, key=lambda row: row["title"].casefold()):
        slug, title, when, example = (entry[key] for key in ("slug", "title", "when", "example"))
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) and len(slug) <= 64,
                f"Invalid skill name: {slug}")
        require(slug not in seen, f"Duplicate skill: {slug}")
        seen.add(slug)
        for field in (title, when, example):
            require(field.strip() and not re.search(r"[\r\n|`]", field), f"Invalid field in {slug}")
        source = ROOT / slug / "SKILL.md"
        require(source.is_file(), f"Missing {source}")
        parts = source.read_text(encoding="utf-8").split("---\n", 2)
        require(len(parts) == 3 and not parts[0] and parts[2].strip(), f"Check frontmatter in {slug}")
        require(f"name: {slug}" in parts[1].splitlines(), f"Check name in {slug}")
        require(re.search(r"^description: +\S", parts[1], re.M), f"Missing description in {slug}")
        require((ROOT / "docs" / (slug + ".md")).is_file(), f"Missing guide for {slug}")
        lines.append(f"| [**{title}**](docs/{slug}.md) | {when} | `${slug} {example}` |")
    found = {f.parent.name for f in ROOT.glob("*/SKILL.md")}
    require(found == seen, f"Unlisted skills: {sorted(found - seen)}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the README table")
    args = parser.parse_args()
    rendered = table(json.loads((ROOT / "catalogue.json").read_text(encoding="utf-8")))
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    require(text.count(START) == text.count(END) == 1 and text.index(START) < text.index(END),
            "Check catalogue markers in README")
    updated = text.split(START)[0] + START + "\n" + rendered + "\n" + END + text.split(END)[1]
    if args.write:
        readme.write_text(updated, encoding="utf-8")
    else:
        require(text == updated, "Refresh the catalogue with python3 scripts/catalogue.py --write")
    for path in [readme, ROOT / "CONTRIBUTING.md", *ROOT.glob("docs/*.md"), *ROOT.glob("*/SKILL.md")]:
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if not url.scheme and url.path:
                target = (path.parent / unquote(url.path)).resolve()
                require(ROOT in target.parents and target.exists(), f"Broken link in {path.name}: {link}")
    print(f"Checked {len(rendered.splitlines()) - 2} skills and local documentation links.")


if __name__ == "__main__":
    main()

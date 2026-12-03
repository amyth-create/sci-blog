#!/usr/bin/env python3
"""Create a new post folder from a template.

Usage:
    python scripts/new_post.py experiment "Short title"
    python scripts/new_post.py thought    "Short title"
    python scripts/new_post.py experiment "Short title" --date 2026-12-10

Creates posts/YYYY-MM-DD-slug/index.qmd (and data/ with a README for
experiments). The post is created with `draft: true`; remove that line to publish.
"""
import argparse
import datetime as dt
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "_templates"
POSTS = ROOT / "posts"


def slugify(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return s[:60] or "post"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("kind", choices=["experiment", "thought"])
    p.add_argument("title")
    p.add_argument("--date", default=dt.date.today().isoformat(), help="ISO date (default: today)")
    p.add_argument("--run-id", default=None, help="Experiment run ID (default: EXP-<date>)")
    a = p.parse_args()

    folder = POSTS / f"{a.date}-{slugify(a.title)}"
    if folder.exists():
        print(f"error: {folder.relative_to(ROOT)} already exists", file=sys.stderr)
        return 1

    tpl = (TEMPLATES / f"{a.kind}.qmd").read_text()
    run_id = a.run_id or f"EXP-{a.date.replace('-', '')}"
    text = (tpl.replace("{{TITLE}}", a.title.replace('"', '\\"'))
               .replace("{{DATE}}", a.date)
               .replace("{{RUN_ID}}", run_id))

    folder.mkdir(parents=True)
    (folder / "index.qmd").write_text(text)
    if a.kind == "experiment":
        (folder / "data").mkdir()
        (folder / "data" / "README.md").write_text((TEMPLATES / "data_README.md").read_text())

    print(f"created {folder.relative_to(ROOT)}/")
    for f in sorted(folder.rglob("*")):
        if f.is_file():
            print(f"  {f.relative_to(folder)}")
    print("\nNext: put your data in data/, edit index.qmd, remove `draft: true`, then `quarto preview`.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

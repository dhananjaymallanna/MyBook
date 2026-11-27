#!/usr/bin/env python3
"""Enhance Functional (FR) and Non‑Functional (NFR) requirement sections
in all markdown design‑question files.

The script scans every `*.md` under `_chapters`, extracts the front‑matter
`title` and optional `abstract`, then replaces the existing FR/NFR sections
with concrete, auto‑generated bullet lists.

It is safe to run multiple times – it will overwrite the sections with the
same deterministic content each run.
"""

import re
import sys
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS_DIR = ROOT / "_chapters"

def extract_front_matter(content: str) -> dict:
    """Return a dict with keys `title` and `abstract` from the YAML front‑matter.
    If a field is missing an empty string is returned.
    """
    result = {"title": "", "abstract": ""}
    # Title line
    m = re.search(r"^title:\s*\"?([^\"\n]+)\"?", content, re.MULTILINE)
    if m:
        result["title"] = m.group(1).strip()
    # Abstract line – optional
    m = re.search(r"^abstract:\s*\"?([^\"\n]+)\"?", content, re.MULTILINE)
    if m:
        result["abstract"] = m.group(1).strip()
    return result

def generate_fr(title: str, abstract: str) -> list:
    """Very simple heuristic to produce functional requirements.
    In a real project you could call an LLM or a richer template.
    """
    base = title.lower() if title else "the system"
    return [
        f"Support the core operation of {base}",
        "Expose a clean API for external integration",
        "Enable CRUD operations for the main entity",
        "Provide validation and graceful error handling for user input",
    ]

def generate_nfr(title: str, abstract: str) -> list:
    """Generate non‑functional requirements with a bit more detail than the
    previous generic placeholders.
    """
    return [
        "Handle at least 10 000 concurrent users",
        "Provide sub‑second response latency for read operations",
        "Ensure data is encrypted at rest and in transit",
        "Achieve 99.9 % availability",
        "Be horizontally scalable",
        "Log all critical operations with auditable trails",
    ]

def replace_section(content: str, header: str, items: list) -> str:
    """Replace (or insert) a markdown section identified by `header`.
    The new content will be a bullet list of `items`.
    """
    pattern = rf"(^##\s+{re.escape(header)}\s*\n)(.*?)(?=\n##\s+|\Z)"
    new_section = f"## {header}\n\n" + "- " + "\n- ".join(items) + "\n"
    if re.search(pattern, content, flags=re.DOTALL | re.MULTILINE):
        return re.sub(pattern, new_section, content, flags=re.DOTALL | re.MULTILINE)
    # Insert after front‑matter (after the second '---')
    dash_count = 0
    lines = content.splitlines()
    insert_idx = None
    for i, line in enumerate(lines):
        if line.strip() == "---":
            dash_count += 1
            if dash_count == 2:
                insert_idx = i + 1
                break
    if insert_idx is None:
        insert_idx = 1
    lines = lines[:insert_idx] + ["", new_section] + lines[insert_idx:]
    return "\n".join(lines) + "\n"

def enhance_file(path: Path):
    text = path.read_text(encoding="utf-8")
    fm = extract_front_matter(text)
    fr_items = generate_fr(fm["title"], fm["abstract"])
    nfr_items = generate_nfr(fm["title"], fm["abstract"])
    updated = replace_section(text, "Functional requirements (FR)", fr_items)
    updated = replace_section(updated, "Non-functional requirements (NFR)", nfr_items)
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        print(f"Enhanced FR/NFR in {path.relative_to(ROOT)}")

def main():
    if not CHAPTERS_DIR.is_dir():
        sys.exit("Chapters directory not found.")
    md_files = list(CHAPTERS_DIR.rglob("*.md"))
    print(f"Scanning {len(md_files)} markdown files …")
    for md in md_files:
        try:
            enhance_file(md)
        except Exception as exc:
            print(f"Failed on {md}: {exc}")

if __name__ == "__main__":
    main()

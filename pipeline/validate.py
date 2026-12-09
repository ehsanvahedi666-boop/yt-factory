"""Validate an episode folder before QA.

Checks:
1. fact_sheet.json matches schemas/fact_sheet.schema.json.
2. Every [Fnnn] reference in script.md exists in the fact sheet.
3. Fact ids are unique.
4. Facts whose source kind is "news" or "other" have a second_source.

Usage: python pipeline/validate.py episodes/001-some-slug
Exit code 0 = OK, 1 = problems found (listed on stdout).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "fact_sheet.schema.json"
FACT_REF = re.compile(r"\[(F\d{3})\]")
WEAK_KINDS = {"news", "other"}


def validate_episode(episode_dir: Path) -> list[str]:
    problems: list[str] = []
    fact_path = episode_dir / "fact_sheet.json"
    script_path = episode_dir / "script.md"

    if not fact_path.exists():
        return [f"missing {fact_path}"]

    try:
        facts_doc = json.loads(fact_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"fact_sheet.json is not valid JSON: {exc}"]

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    for err in sorted(Draft202012Validator(schema).iter_errors(facts_doc), key=lambda e: list(e.path)):
        where = "/".join(str(p) for p in err.path) or "(root)"
        problems.append(f"schema: {where}: {err.message}")

    facts = facts_doc.get("facts", []) if isinstance(facts_doc, dict) else []
    ids = [f.get("id") for f in facts if isinstance(f, dict)]
    seen: set[str] = set()
    for fid in ids:
        if fid in seen:
            problems.append(f"duplicate fact id {fid}")
        seen.add(fid)

    for f in facts:
        if not isinstance(f, dict):
            continue
        kind = (f.get("source") or {}).get("kind")
        if kind in WEAK_KINDS and not f.get("second_source"):
            problems.append(f"{f.get('id')}: source kind '{kind}' needs a second_source")

    if script_path.exists():
        refs = FACT_REF.findall(script_path.read_text(encoding="utf-8"))
        for ref in sorted(set(refs)):
            if ref not in seen:
                problems.append(f"script.md cites {ref}, which is not in fact_sheet.json")
    else:
        problems.append(f"missing {script_path}")

    return problems


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    problems = validate_episode(Path(argv[1]))
    if problems:
        print("FAIL")
        for p in problems:
            print(f"- {p}")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

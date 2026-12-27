"""Generate the public catalog from case Markdown. Python 3, stdlib only."""
import argparse
import datetime
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "python", "windows", "powershell", "networking",
    "diagnostic-tools", "software-engineering",
}
STATUSES = {"observed", "reproduced", "verified-fix"}
FIELDS = {"id", "category", "reported", "updated", "status", "keywords"}
SECTIONS = (
    "Problem", "Environment", "Evidence", "Explanation",
    "Response", "Limits", "References",
)


def collect():
    entries = []
    used = set()
    for path in sorted((ROOT / "cases").rglob("*.md")):
        content = path.read_text(encoding="utf-8")
        match = re.match(
            r"\A<!-- orion-meta\n(.*?)\n-->\n# ([^\n]+)\n",
            content, re.S,
        )
        if not match:
            raise ValueError(f"{path.name}: missing metadata or title")
        meta = json.loads(match[1])
        title = match[2].strip()
        if not isinstance(meta, dict) or set(meta) != FIELDS:
            raise ValueError(f"{path.name}: unexpected metadata fields")
        case_id = meta["id"]
        if not isinstance(case_id, str) or not re.fullmatch(r"ORION-KB-\d{4,}", case_id):
            raise ValueError(f"{path.name}: invalid ID")
        if case_id in used:
            raise ValueError(f"{path.name}: duplicate ID")
        category = meta["category"]
        if category not in CATEGORIES or meta["status"] not in STATUSES:
            raise ValueError(f"{path.name}: invalid category or status")
        if path.relative_to(ROOT).as_posix() != f"cases/{category}/{case_id}.md":
            raise ValueError(f"{path.name}: ID/category/path mismatch")
        if not title or any(c in title for c in "[]|"):
            raise ValueError(f"{path.name}: invalid title")
        dates = [datetime.date.fromisoformat(meta[k]) for k in ("reported", "updated")]
        if dates[0] > dates[1]:
            raise ValueError(f"{path.name}: update predates report")
        words = meta["keywords"]
        if not isinstance(words, list) or not words or not all(
            isinstance(word, str) and word.strip() for word in words
        ):
            raise ValueError(f"{path.name}: invalid keywords")
        actual_sections = re.findall(r"^## (.+)$", content, re.M)
        if tuple(actual_sections) != SECTIONS:
            raise ValueError(f"{path.name}: missing or unexpected sections")
        used.add(case_id)
        entries.append({
            **meta, "title": title, "path": path.relative_to(ROOT).as_posix()
        })
    return sorted(entries, key=lambda e: int(e["id"].rsplit("-", 1)[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    entries = collect()
    md = [
        "# Case index",
        "",
        "Generated from the case Markdown files. Do not edit by hand.",
        "",
        "| ID | Finding | Category | Evidence |",
        "| --- | --- | --- | --- |",
    ]
    for e in entries:
        md.append(
            f"| {e['id']} | [{e['title']}]({e['path']}) | "
            f"{e['category']} | {e['status']} |"
        )
    outputs = {
        "INDEX.md": ("\n".join(md) + "\n").encode("utf-8"),
        "index.json": (
            json.dumps({"schema_version": 1, "cases": entries}, indent=2, ensure_ascii=False) + "\n"
        ).encode("utf-8"),
    }
    for name, data in outputs.items():
        path = ROOT / name
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                raise ValueError(f"{name}: index missing or out of date")
        else:
            path.write_bytes(data)
    print(f"{len(entries)} case(s); indexes {'valid' if args.check else 'generated'}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, OSError) as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        sys.exit(1)

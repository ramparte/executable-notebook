"""Build the public index or search a local copy. Python 3.9+."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def entries():
    records = {}
    for folder in sorted((ROOT / "notes").iterdir()):
        if not folder.is_dir():
            continue
        key = folder.name
        base = f"notes/{key}"
        m = json.loads(read(f"{base}/meta.json"))
        if not re.fullmatch(r"[0-9]{3,}", key) or key != m["id"] or key != f"{int(key):03d}":
            raise ValueError(f"Bad ID: {base}")
        if set(m) != {"id", "title", "question", "tags", "related"}:
            raise ValueError(f"Unexpected metadata: {key}")
        for field in ("title", "question"):
            if not m[field].strip() or len(m[field].splitlines()) != 1:
                raise ValueError(f"Bad {field}: {key}")
        for field in ("tags", "related"):
            items = m[field]
            if not isinstance(items, list) or len(items) != len(set(items)):
                raise ValueError(f"Bad {field}: {key}")
        if not m["tags"] or any(not re.fullmatch(r"[a-z0-9-]+", t) for t in m["tags"]):
            raise ValueError(f"Bad tags: {key}")
        m.update(note=f"{base}/README.md", exercise=f"{base}/try.md", backlinks=[])
        if not all(read(m[f]).strip() for f in ("note", "exercise")):
            raise ValueError(f"Empty file: {key}")
        records[key] = m
    for key, m in records.items():
        for other in m["related"]:
            if other not in records or other == key:
                raise ValueError(f"Invalid link: {key} to {other}")
            records[other]["backlinks"].append(key)
    return dict(sorted(records.items(), key=lambda pair: int(pair[0])))


def render(records):
    catalog = {"schema": 1, "notes": list(records.values())}
    lines = ["# What are you trying to do?", ""]
    for key, m in records.items():
        lines.extend([f"## {m['question']}", "",
                      f"[{key} · {m['title']}]({m['note']}) · [Try it]({m['exercise']})", "",
                      "Topics: " + ", ".join(m["tags"]), ""])
        for field, label in (("related", "See also"), ("backlinks", "Linked from")):
            if m[field]:
                links = [f"[{i} · {records[i]['title']}]({records[i]['note']})" for i in m[field]]
                lines.extend([label + ": " + ", ".join(links), ""])
    return {"catalog.json": json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
            "INDEX.md": "\n".join(lines)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    actions = p.add_mutually_exclusive_group()
    actions.add_argument("--build", action="store_true")
    actions.add_argument("--check", action="store_true")
    p.add_argument("--tag")
    p.add_argument("query", nargs="*")
    args = p.parse_args()
    records = entries()
    if args.build or args.check:
        for path, content in render(records).items():
            if args.build:
                (ROOT / path).write_text(content, encoding="utf-8")
            elif not (ROOT / path).exists() or read(path) != content:
                raise SystemExit(f"Stale {path}. Run with --build.")
        return
    words = " ".join(args.query).casefold().split()
    for m in records.values():
        if args.tag and args.tag.casefold() not in m["tags"]:
            continue
        corpus = " ".join([m["title"], m["question"], *m["tags"],
                           read(m["note"]), read(m["exercise"])]).casefold()
        if all(word in corpus for word in words):
            print(f"{m['id']} · {m['title']}\n  {m['question']}\n  {m['note']} | {m['exercise']}")


if __name__ == "__main__":
    main()

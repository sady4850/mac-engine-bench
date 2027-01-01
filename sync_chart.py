"""Add new versions of known short benchmark setups to each chart.json.

Match an existing engine directory prefix, result filename and model. Long
context runs and second starts are attached to their short run where applicable.
Unknown setups remain available in runs/ for explicit description.
"""
import glob
import json
from pathlib import Path
import re


def sync(folder):
    path = folder / "chart.json"
    spec = json.loads(path.read_text())
    original = json.dumps(spec, ensure_ascii=False)
    rows = spec["rows"]
    for row in rows:
        first = (row.get("files") or [row["file"]])[0]
        second = first.removesuffix(".json") + "_run2.json"
        if "file" in row and (folder / second).is_file():
            row.pop("file")
            row["files"] = [first, second]
    used = {f for row in rows for f in row.get("files", [row.get("file")]) if f}
    # Keep diagnostic runs out of the ranked setups, even when filenames match.
    used.update(spec.get("comparison_only", []))
    templates = {}
    for row in rows:
        files = row.get("files") or [row["file"]]
        first = Path(files[0])
        match = re.fullmatch(r"(.+)-([0-9][\w.]*|b[0-9]+)", first.parent.name)
        if not match:
            continue
        source = folder / first
        if not source.exists():
            continue
        data = json.loads(source.read_text())
        model = data.get("meta", {}).get("model") or data.get("model")
        if model:
            templates.setdefault((match[1], first.name, model), []).append((match[2], row))

    for source in sorted((folder / "runs").glob("*/*.json")):
        rel = source.relative_to(folder).as_posix()
        if rel in used or re.search(r"_(?:29k|run\d+)\.json$", source.name):
            continue
        match = re.fullmatch(r"(.+)-([0-9][\w.]*|b[0-9]+)", source.parent.name)
        if not match:
            continue
        data = json.loads(source.read_text())
        model = data.get("meta", {}).get("model") or data.get("model")
        candidates = templates.get((match[1], source.name, model), [])
        # Only compare versions from the same engine, setup and model.
        def version_key(item):
            return tuple(int(n) for n in re.findall(r"\d+", item[0]))
        candidates = [c for c in candidates if version_key(c) < version_key((match[2], None))]
        if not candidates:
            continue
        old_version, template = max(candidates, key=version_key)
        row = {k: v for k, v in template.items() if k not in ("file", "files", "weights_repo", "draft_repo")}
        row["detail"] = row["detail"].replace(old_version, match[2], 1)
        second = source.with_name(source.stem + "_run2.json")
        if second.exists():
            row["files"] = [rel, second.relative_to(folder).as_posix()]
        else:
            row["file"] = rel
        rows.append(row)
        used.add(rel)
        label = f'{row["engine"]} {match[2]}'
        if label not in spec["versions"]:
            spec["versions"] += " · " + label
        print(path, "added", rel)
    serialized = json.dumps(spec, indent=2, ensure_ascii=False) + "\n"
    if json.dumps(spec, ensure_ascii=False) != original:
        path.write_text(serialized)


if __name__ == "__main__":
    for name in sorted(glob.glob("results/*/chart.json")):
        sync(Path(name).parent)

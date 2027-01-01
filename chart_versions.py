"""Select the newest version of each configuration for SVG charts."""
import re
from pathlib import Path


def files(row):
    return row.get("files") or [row["file"]]


def version_folder(row):
    """Remove a RAM cap suffix before parsing the engine version."""
    return re.sub(r"-[0-9]+g$", "", Path(files(row)[0]).parent.name)


def version(row):
    folder = version_folder(row)
    match = re.search(r"-(b?\d+(?:\.\d+)*)(rc\d+)?$", folder)
    if not match:
        return None
    number = tuple(int(n) for n in re.findall(r"\d+", match[1]))
    return number, not bool(match[2]), int(match[2][2:]) if match[2] else 0


def configuration(row):
    detail = row["detail"]
    folder = version_folder(row)
    match = re.search(r"-(b?\d+(?:\.\d+)*(?:rc\d+)?)$", folder)
    if match:
        detail = re.sub(r"^" + re.escape(match[1]) + r",\s*", "", detail)
    return row["engine"], detail, row["draft"]


def latest_rows(rows):
    newest = {}
    for row in rows:
        key = configuration(row)
        current = newest.get(key)
        if current is None or (version(row) is not None and
                               (version(current) is None or version(row) > version(current))):
            newest[key] = row
    return list(newest.values())


def latest_for(row, rows):
    """Resolve a curated card entry to the latest matching chart entry."""
    first = files(row)[0]
    original = next((r for r in rows if first in files(r)), None)
    if original is None:
        return None
    return next(r for r in latest_rows(rows) if configuration(r) == configuration(original))

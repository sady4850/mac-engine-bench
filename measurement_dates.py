"""Build measurement labels from the result files used in each view."""
import json
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from chart_versions import files

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def measurement_label(folder, spec, rows):
    zone = ZoneInfo(spec.get("timezone", "UTC"))
    legacy = spec.get("legacy_dates", {})
    dates = []
    sources = {name for row in rows for name in files(row)}
    for name in sources:
        data = json.loads((Path(folder) / name).read_text())
        stamp = (data.get("meta") or {}).get("utc")
        try:
            if stamp:
                when = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                if when.tzinfo is None:
                    when = when.replace(tzinfo=timezone.utc)
                dates.append(when.astimezone(zone).date())
            elif name in legacy:
                dates.append(date.fromisoformat(legacy[name]))
        except (ValueError, TypeError, AttributeError):
            continue
    if not dates:
        return ""

    first, last = min(dates), max(dates)
    prefix = "Measured " if len(dates) == len(sources) else "Dated runs "
    end = f"{last.day} {MONTHS[last.month - 1]} {last.year}"
    if first == last:
        return prefix + end
    if (first.year, first.month) == (last.year, last.month):
        return prefix + f"{first.day}–{end}"
    return prefix + f"{first.day} {MONTHS[first.month - 1]} {first.year} – {end}"

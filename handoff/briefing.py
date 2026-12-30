"""Markdown handoff briefing. See specs/01-handoff-briefing.md."""
from datetime import datetime


def _parse(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timezone required")
    return parsed


def briefing(start, end, entries):
    try:
        first, last = _parse(start), _parse(end)
    except (AttributeError, TypeError, ValueError):
        return 400, "Invalid time window"
    if first > last:
        return 400, "Invalid time window"
    selected = list(entries)
    selected = [e for e in selected if first <= _parse(e["timestamp"]) <= last]
    selected.sort(key=lambda e: _parse(e["timestamp"]))
    lines = ["# Handoff Briefing", "## Entries"]
    if selected:
        lines.extend("- %s: %s" % (entry["timestamp"], entry["text"]) for entry in selected)
    else:
        lines.append("No entries in this window.")
    return 200, "\n".join(lines) + "\n"

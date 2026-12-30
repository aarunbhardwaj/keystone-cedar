# Handoff briefing

- REQ-HANDOFF-EXPORT-1 Render a Markdown handoff briefing for a time window.

## Acceptance criteria

- AC-HANDOFF-MARKDOWN-1 (REQ-HANDOFF-EXPORT-1): WHEN a non-empty list of entries falls within the requested window THEN briefing() shall return HTTP status 200 and Markdown beginning with the two lines "# Handoff Briefing" and "## Entries", followed by one "- <timestamp>: <text>" line per entry. Pass: the output equals this Markdown exactly. Fail: any heading, entry, or ordering differs.
- AC-HANDOFF-EMPTY-1 (REQ-HANDOFF-EXPORT-1): WHEN no entries fall within a valid requested window THEN briefing() shall return HTTP status 200 and the Markdown "# Handoff Briefing" followed by "## Entries" and "No entries in this window." Pass: status is 200 with exactly those three lines. Fail: any error status or different body.
- AC-HANDOFF-INVALID-1 (REQ-HANDOFF-EXPORT-1): WHEN the window start is later than the window end, or either boundary is not an ISO-8601 timestamp with a timezone, THEN briefing() shall return HTTP status 400 and the body "Invalid time window". Pass: each invalid input returns 400 with that body. Fail: any other response.
- AC-HANDOFF-WINDOW-1 (REQ-HANDOFF-EXPORT-1): WHEN an entry timestamp is earlier than the window start or later than the window end THEN briefing() shall exclude that entry, while including entries exactly equal to either boundary. Pass: only inclusive in-window entries appear. Fail: an outside entry appears or a boundary entry is missing.
- AC-HANDOFF-ORDER-1 (REQ-HANDOFF-EXPORT-1): WHEN selected entries are supplied out of chronological order THEN briefing() shall list them in ascending timestamp order. Pass: output timestamps are nondecreasing. Fail: any later timestamp precedes an earlier one.

## Out of scope

Only specs/01-handoff-briefing.md, handoff/briefing.py, and tests/test_briefing.py are part of this feature.

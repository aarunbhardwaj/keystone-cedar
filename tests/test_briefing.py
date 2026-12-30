import unittest
from handoff.briefing import briefing

START = "2026-01-01T00:00:00Z"
END = "2026-01-02T00:00:00Z"


class BriefingTests(unittest.TestCase):
    def test_markdown(self):
        entries = [{"timestamp": "2026-01-01T10:00:00Z", "text": "Deployed"}]
        self.assertEqual(
            briefing(START, END, entries),
            (200, "# Handoff Briefing\n## Entries\n- 2026-01-01T10:00:00Z: Deployed\n"),
        )

    def test_empty_window(self):
        self.assertEqual(
            briefing(START, END, []),
            (200, "# Handoff Briefing\n## Entries\nNo entries in this window.\n"),
        )

    def test_invalid_window(self):
        for start, end in ((END, START), ("bad", END), ("2026-01-01T00:00:00", END)):
            self.assertEqual(briefing(start, end, []), (400, "Invalid time window"))

    def test_window_boundaries(self):
        entries = [
            {"timestamp": "2025-12-31T23:59:59Z", "text": "Before"},
            {"timestamp": START, "text": "Start"},
            {"timestamp": END, "text": "End"},
            {"timestamp": "2026-01-02T00:00:01Z", "text": "After"},
        ]
        status, body = briefing(START, END, entries)
        self.assertEqual(status, 200)
        self.assertEqual(body, "# Handoff Briefing\n## Entries\n"
                         "- " + START + ": Start\n- " + END + ": End\n")
        self.assertEqual(briefing(START, END, entries[:1])[0], 200)

    def test_chronological_order(self):
        entries = [
            {"timestamp": "2026-01-01T12:00:00Z", "text": "Later"},
            {"timestamp": "2026-01-01T09:00:00Z", "text": "Earlier"},
        ]
        body = briefing(START, END, entries)[1]
        self.assertLess(body.index("Earlier"), body.index("Later"))

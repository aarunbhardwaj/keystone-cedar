from handoff.ext_cedar_1 import normalize_summary


def test_ext_cedar_1_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift ended"

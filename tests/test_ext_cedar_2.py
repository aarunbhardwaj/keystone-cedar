from handoff.ext_cedar_2 import normalize_summary


def test_ext_cedar_2_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift ended"

"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import logscribe


def test_version_is_set() -> None:
    assert logscribe.__version__

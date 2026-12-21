"""Regression tests for the installed package's version."""

import subprocess  # ruff: ignore[suspicious-subprocess-import]
import sys
from pathlib import Path
from zipfile import ZipFile

from hatchling.build import build_wheel


def test_wheel_import_with_hatchling(tmp_path, monkeypatch):
    """A wheel in a consumer environment can report its version with Hatchling installed."""
    monkeypatch.delenv("UTILS_MYSTUFF_HATCH_VCS_RUNTIME_VERSION", raising=False)
    monkeypatch.chdir(Path(__file__).resolve().parents[1])
    wheel = tmp_path / build_wheel(str(tmp_path))
    with ZipFile(wheel) as archive:
        archive.extractall(tmp_path)

    check_version = (
        "from importlib.metadata import version\n"
        "from equities_classifier import __version__\n"
        "assert __version__ == version('equities_classifier')"
    )
    subprocess.run([sys.executable, "-c", check_version], cwd=tmp_path, check=True)  # ruff: ignore[subprocess-without-shell-equals-true]

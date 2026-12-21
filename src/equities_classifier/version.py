"""Read the installed version, with optional VCS lookup for editable installs.

Based on <https://github.com/maresb/hatch-vcs-footgun-example>.
"""


# ruff and mypy per file settings
# others
# ruff: noqa: E303, RUF105

# fmt: off



import os
from contextlib import chdir
from importlib.metadata import version
from pathlib import Path



def _get_hatch_version():
    """Read the checkout's version using Hatch and its configured version source."""

    from hatchling.metadata.core import ProjectMetadata  # ruff: ignore[import-outside-top-level]
    from hatchling.plugin.manager import PluginManager  # ruff: ignore[import-outside-top-level]
    from hatchling.utils.fs import locate_file  # ruff: ignore[import-outside-top-level]

    pyproject_toml = locate_file(__file__, "pyproject.toml")
    if pyproject_toml is None:
        msg = "UTILS_MYSTUFF_HATCH_VCS_RUNTIME_VERSION requires a utils-mystuff source checkout"
        raise RuntimeError(msg)

    # Hatch metadata hooks expect to run from the project root.
    root = Path(pyproject_toml).parent
    with chdir(root):
        metadata = ProjectMetadata(root=str(root), plugin_manager=PluginManager())
        return metadata.core.version or metadata.hatch.version.cached


if os.environ.get("UTILS_MYSTUFF_HATCH_VCS_RUNTIME_VERSION"):
    __version__ = _get_hatch_version()
else:
    __version__ = version("equities_classifier")

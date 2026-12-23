"""Shared fixtures for the qc-database tests."""

import pytest


@pytest.fixture
def symlinks(tmp_path_factory):
    """Skip the test on Windows accounts that aren't allowed to create symlinks."""
    folder = tmp_path_factory.mktemp("symlinks")
    try:
        (folder / "link").symlink_to(folder / "target")
    except OSError as error:
        # ERROR_PRIVILEGE_NOT_HELD: needs Developer Mode or administrator rights
        if getattr(error, "winerror", None) != 1314:
            raise
        pytest.skip("creating symlinks needs Developer Mode or administrator rights")

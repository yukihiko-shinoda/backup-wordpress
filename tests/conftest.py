# SPDX-FileCopyrightText: Copyright (c) 2019 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Pytest configuration and fixtures for backupwordpress tests."""

from dataclasses import dataclass
from datetime import datetime
from datetime import timezone
from pathlib import Path

import pytest
import yaml

from backupwordpress import wordpress_backup_executor


@dataclass
class PathForTest:
    config: Path
    backup: Path
    docker_compose_wordpress_project: Path


@pytest.fixture
def yaml_config_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> PathForTest:
    """Write a YAML config file into tmp_path and point the executor at it."""
    path_for_test = PathForTest(
        tmp_path / "config_for_test.yml",
        tmp_path / "backup",
        tmp_path / "docker_compose_word_press_project",
    )
    path_for_test.config.write_text(
        yaml.safe_dump(
            {
                "backup_root_directory": str(path_for_test.backup),
                "docker_compose_wordpress_project_directory": str(path_for_test.docker_compose_wordpress_project),
            },
        ),
    )
    # Patch the executor's own name: it binds PATH_FILE_CONFIG by `from backupwordpress import PATH_FILE_CONFIG`,
    # so patching `backupwordpress.PATH_FILE_CONFIG` wouldn't change the path it loads.
    monkeypatch.setattr(wordpress_backup_executor, "PATH_FILE_CONFIG", path_for_test.config)
    return path_for_test


@pytest.fixture
def patch_datetime_now(monkeypatch: pytest.MonkeyPatch, request: pytest.FixtureRequest) -> datetime:
    """Mock datetime.now() for predictable timestamps in tests."""
    date_time = getattr(request, "param", datetime(9999, 12, 31, 23, 59, 59, tzinfo=timezone.utc))

    class MockDateTime:
        @classmethod
        # Reason: Mock.
        def now(cls, tz: object = None) -> datetime:  # noqa: ARG003  # pylint: disable=unused-argument
            return date_time

    monkeypatch.setattr(wordpress_backup_executor, "datetime", MockDateTime)
    return date_time

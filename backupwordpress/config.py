# SPDX-FileCopyrightText: Copyright (c) 2019 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Configuration management for WordPress backup."""

from __future__ import annotations

from dataclasses import dataclass

from yamldataclassconfig.config import YamlDataClassConfig

from backupwordpress.pathlib import Path


@dataclass
class Config(YamlDataClassConfig):
    """This class implements configuration wrapping.

    Note on Path handling:
    Fields are declared as str | None rather than Path | None because
    yamldataclassconfig v2.x validates types BEFORE applying any decoder metadata.
    The validator only handles single-non-None unions (Optional[X]); declaring
    str | Path | None (two non-None types) causes it to fall back to the raw
    UnionType, making isinstance checks fail.

    The custom load() method below handles the string-to-Path conversion after
    the parent class has loaded and validated the YAML data.
    """

    backup_root_directory: str | None = None
    docker_compose_wordpress_project_directory: str | None = None

    def load(self, path: Path | str | None = None, *, path_is_absolute: bool = False) -> None:
        """Load config from YAML and convert string paths to Path objects.

        This override is necessary because yamldataclassconfig validates types
        before applying decoders. The validation sequence is:
        1. Load YAML (contains strings)
        2. Validate types (would fail if fields were typed as Path)
        3. Apply decoder metadata (never reached if validation fails)

        Our approach:
        1. Accept strings during validation (Union[str, Path] type)
        2. Load with parent class (stores as strings)
        3. Convert strings to Path objects after loading (this method)

        We use object.__setattr__() to bypass yamldataclassconfig's property
        setters and set the converted Path values directly.
        """
        super().load(path, path_is_absolute=path_is_absolute)

        # Convert string paths to Path objects after loading
        if isinstance(self.backup_root_directory, str):
            object.__setattr__(self, "backup_root_directory", Path(self.backup_root_directory))
        if isinstance(self.docker_compose_wordpress_project_directory, str):
            object.__setattr__(
                self,
                "docker_compose_wordpress_project_directory",
                Path(self.docker_compose_wordpress_project_directory),
            )

    @property
    def path_backup_root_directory(self) -> Path:
        # Reason: This block is not run in general use.
        if not isinstance(self.backup_root_directory, Path):  # pragma: no cover
            msg = "backup_root_directory must be set in config"
            raise TypeError(msg)
        return self.backup_root_directory

    @property
    def path_docker_compose_wordpress_project_directory(self) -> Path:
        # Reason: This block is not run in general use.
        if not isinstance(self.docker_compose_wordpress_project_directory, Path):  # pragma: no cover
            msg = "docker_compose_wordpress_project_directory must be set in config"
            raise TypeError(msg)
        return self.docker_compose_wordpress_project_directory

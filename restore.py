#!/usr/bin/env python
# SPDX-FileCopyrightText: Copyright (c) 2019 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Entry point to restore WordPress from the latest backup."""

from backupwordpress.wordpress_backup_executor import WordpressBackupExecutor


def main() -> None:
    """Restore WordPress from the latest backup."""
    WordpressBackupExecutor.restore()


if __name__ == "__main__":
    main()

#!/usr/bin/env python
# SPDX-FileCopyrightText: Copyright (c) 2019 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Entry point to back up WordPress."""

from backupwordpress.wordpress_backup_executor import WordpressBackupExecutor


def main() -> None:
    """Back up WordPress."""
    WordpressBackupExecutor.back_up()


if __name__ == "__main__":
    main()

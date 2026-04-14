#!/usr/bin/env python
import os
import sys


def _ensure_fake_initial_for_migrate(argv: list[str]) -> list[str]:
    # Allow plain `manage.py migrate` to recover when initial Django tables
    # already exist in MySQL but are missing from django_migrations.
    if len(argv) > 1 and argv[1] == "migrate" and "--fake-initial" not in argv:
        return [*argv, "--fake-initial"]
    return argv


def main() -> None:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line

    execute_from_command_line(_ensure_fake_initial_for_migrate(sys.argv))


if __name__ == "__main__":
    main()

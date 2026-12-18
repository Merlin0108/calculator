"""Проверка кода линтером, форматирования и тестов."""

import subprocess
import sys
from pathlib import Path


def main():
    project_dir = Path(__file__).resolve().parent
    commands = [
        [sys.executable, "-m", "ruff", "check", "."],
        [sys.executable, "-m", "ruff", "format", "--check", "."],
        [sys.executable, "-m", "unittest", "-v"],
    ]
    for command in commands:
        result = subprocess.run(command, cwd=project_dir)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())

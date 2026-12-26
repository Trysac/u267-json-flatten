"""`python -m` must run the command line, not only the installed script."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "json_flatten", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )


def test_module_run_succeeds(tmp_path: Path) -> None:
    (tmp_path / "data.json").write_text('[{"a": 1}]', encoding="utf-8")
    result = _run(tmp_path, *["data.json"])
    assert result.returncode == 0, result.stderr
    assert "# root" in result.stdout


def test_module_run_reports_errors(tmp_path: Path) -> None:
    result = _run(tmp_path, *["missing.json"])
    assert result.returncode == 2
    assert "error:" in result.stderr

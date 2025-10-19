from __future__ import annotations

import subprocess
import sys


def test_true() -> None:
    assert True


def test_cli_help_runs() -> None:
    # 确保模块方式可运行并输出帮助
    result = subprocess.run(
        [sys.executable, "-m", "cli.main", "--help"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert "CISA 学习工程命令行工具" in result.stdout

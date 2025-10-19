from __future__ import annotations

# 尽量使用 Typer 与 Rich；若未安装依赖，则提供最小化回退帮助文本，避免开发环境下报错。
try:
    import typer
    from rich.console import Console
except Exception:  # pragma: no cover - 仅在依赖缺失的极端场景触发
    typer = None  # type: ignore[assignment]
    Console = None  # type: ignore[assignment]


if typer is None:
    def main() -> None:
        print("CISA 学习工程命令行工具")
        print("使用方法：python -m cli.main [命令]")
        print("示例：python -m cli.main --help")

    if __name__ == "__main__":
        main()
else:
    app = typer.Typer(help="CISA 学习工程命令行工具")
    console = Console()

    @app.callback(no_args_is_help=True)
    def main_callback() -> None:
        """CISA 学习工程命令行入口。"""

    @app.command("hello")
    def hello(name: str = typer.Option("CISA", help="向谁打招呼")) -> None:
        """示例命令：打印问候语。"""
        console.print(f"你好，{name}！欢迎使用 CISA CLI。", style="bold green")

    if __name__ == "__main__":
        # 允许 `python -m cli.main --help` 或 `python -m cli.main hello` 等方式运行
        app()

# CISA 学习与研究工程

本仓库用于组织与沉淀 CISA（Certified Information Systems Auditor，注册信息系统审计师）考试相关的学习资料、题库、笔记与自动化脚手架。仓库已从“会计学习”切换为“CISA 考试研究”，原有会计内容已归档至 `archive/accounting/`，仅做只读保留。

- 仓库定位：公开学习工程与自动化脚手架
- 内容范围：五大域知识框架、题目与题解、数据与报告、校验与导出脚本、命令行工具
- 示例题目：均为自编示例，不涉及版权内容

## 目录结构

- `domains/{1..5}`：CISA 五大域的知识要点、结构化卡片与复习清单
- `notes/`：学习笔记与阅读摘录
- `questions/`：题库（JSON/CSV/YAML 等格式，遵循 `schemas/question.schema.json`）
- `decks/`：基于题库生成的记忆卡片（如 Anki 导出物）
- `schemas/`：数据结构与校验 Schema（JSON Schema 等）
- `scripts/`：实用脚本（如题库校验、导出等）
- `cli/`：命令行工具实现（Typer 框架）
- `data/`：原始数据或中间数据
- `reports/`：分析与学习进度报告
- `cli/`：命令行工具实现（Typer 框架）
- `scripts/`：校验与自动化脚本
- `schemas/`：题目与数据结构 Schema
- `.github/workflows/`：CI 工作流（lint、test 等）
- `archive/`：历史内容归档（例如 `archive/accounting/`）

## 快速开始

前置条件：
- Python 3.11+
- 建议使用虚拟环境（venv、conda、uv 任一）

初始化与开发：

```bash
# 安装依赖并安装 pre-commit 钩子
make setup

# 运行命令行工具（两种方式均可）
python -m cli.main --help
# 或
cisa --help

# 代码格式化与检查
make format
make lint

# 运行测试
make test

# 题库校验（占位示例）
make validate
```

## 项目现状

当前处于脚手架搭建阶段：
- 目录结构与工具链（ruff/black/isort/pytest/pre-commit）已初始化
- CLI 与脚本均为占位实现，后续将逐步补充
- CI 已配置基础流程（安装依赖、lint、test）

## 版权与声明

- 本仓库为公开仓库。
- 示例题目均为自编非版权内容，仅用于演示与工具链验证。
- 欢迎以 Issue/PR 的形式反馈问题或建议。

---

归档说明：原有会计相关文件与笔记已迁移至 `archive/accounting/`，并在其中提供归档 README 说明来源与日期。

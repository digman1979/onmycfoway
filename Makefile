# 简易 Makefile：初始化、格式化、检查、测试、校验与导出

PYTHON ?= python3
PIP ?= pip3

.PHONY: setup format lint test validate export-anki report

setup:
	$(PIP) install -U pip
	$(PIP) install -e ".[dev]"
	pre-commit install

format:
	ruff format .
	isort .
	black .

lint:
	ruff check .
	black --check .
	isort --check-only .

test:
	pytest -q

validate:
	$(PYTHON) -m scripts.validate_questions

export-anki:
	@echo "[TODO] 导出 Anki 卡片：后续实现"

report:
	@echo "[TODO] 生成学习报告：后续实现"

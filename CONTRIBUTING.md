# 贡献指南

感谢你愿意为 usepy 贡献代码！本文档说明本地开发、测试和提交改动的流程。

## 环境要求

- Python 3.8 及以上（CI 覆盖 3.8 - 3.12）
- [Poetry](https://python-poetry.org/)：项目使用 Poetry 管理依赖

## 安装依赖

```bash
poetry install --no-root
```

也可以使用 Makefile 中的等价命令：

```bash
make install
```

## 运行测试

```bash
poetry run pytest -v tests
```

或：

```bash
make test
```

## 代码检查

项目使用 [ruff](https://docs.astral.sh/ruff/) 做 lint：

```bash
poetry run ruff check .
```

> 注意：`Makefile` 里的 `make lint` 仍使用旧版写法 `ruff .`，新版 ruff 会报
> `unrecognized subcommand '.'`。请直接使用上面的 `ruff check .`，或等 Makefile 更新后再用。

自动修复可用的 lint 问题：

```bash
poetry run ruff check . --fix
```

## 提交改动

1. Fork 仓库并从 `main` 分支创建你的工作分支。
2. 修改代码，并为新功能或修复补充对应的测试。
3. 在本地运行 `make test` 和 `poetry run ruff check .`，确认测试通过、lint 没有新增问题。
4. 提交 PR 到 `main` 分支，并按 PR 模板填写改动摘要、关联 issue 和验证方式。

## 报告问题

- Bug 请使用 Bug report 模板提交，附上 usepy 版本、Python 版本、操作系统、复现步骤和 traceback。
- 功能建议请使用 Feature request 模板提交。

## 许可证

本项目使用 MIT 许可证，提交的贡献将按同一许可证发布。

# AI Dev Handoff

[English](README.md)

面向单入口双编排 AI 开发工作区（如 Antigravity Orchestrator + Gemini Pro）的零依赖开发规范、跨会话状态跟踪（`NEXT_TASK.md`）、工程护栏与固定仓库 Skill（`caveman` / `ponytail`）新项目脚手架，以 GitHub 作为唯一项目记录准绳。

## 核心定位

同会话内的双编排已取代跨工具人工传话；但跨天新会话、换设备或并行多个项目时，仓库仍需要：

- **跨会话接力**：通过 `NEXT_TASK.md` 六字段记录当前状态、PR/分支、验证结果、未测项、下一步唯一任务与阻塞。
- **工程护栏**：禁止直推 `main`、独立功能分支提 PR、合并/部署/发布/删除需用户明确授权、未运行测试不写通过。
- **开箱即用默认配置**：新项目一键继承 `AGENTS.md`、`PROJECT_CONTEXT.md`、`NEXT_TASK.md` 与固定版本的 `.agents/skills/`（`caveman` / `ponytail`）。

## 核心文件

- [项目规范模板](templates/AGENTS.md) 与 [本仓规范](AGENTS.md)
- [项目上下文模板](templates/PROJECT_CONTEXT.md)
- [任务模板](templates/TASK_TEMPLATE.md)
- [日常状态文件](NEXT_TASK.md)
- [默认 Skill 说明](docs/cloud-skills.md)（`caveman` + `ponytail`）
- [新项目初始化脚本](scripts/init_repo_skills.py)
- [维护与校验](CONTRIBUTING.md) · [安全](SECURITY.md) · [许可证待定](LICENSE_PENDING.md)

## 新项目初始化

对已获准的新 Git 仓库根目录（允许已有初始 `README.md`）运行：

```sh
python3 scripts/init_repo_skills.py <approved-new-project-root>
```

仅当用户明确禁用两份 Skill 时才加 `--disable-skills`。已有项目请手动合并必要规则，不覆盖原有规范或代码。

## 离线校验

```sh
python3 scripts/validate.py
python3 scripts/test_validate.py
python3 scripts/verify_repo_skills.py
python3 scripts/privacy_audit.py
git diff --check
```

## 历史归档与许可

早期双端手工交接的历史归档仅作只读保留在 `docs/handoff/` 与 `docs/tasks/`。项目许可证待所有者确定，见 [LICENSE_PENDING.md](LICENSE_PENDING.md)。

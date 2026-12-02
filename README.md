# AI Dev Handoff

[中文](README.zh-CN.md)

A zero-dependency GitHub-backed ruleset, cross-session state tracker (`NEXT_TASK.md`), engineering guardrails, and vendored Skills (`caveman` / `ponytail`) starter for single-entry AI coding workspaces with dual-model orchestration (such as Antigravity Orchestrator + Gemini Pro).

## Why it exists

In-session orchestration handles planning, execution, and verification without manual copy-paste between tools. Across separate sessions, devices, or projects, repositories still need:

- **Cross-session continuity**: `NEXT_TASK.md` records current status, PR/branch, verified checks, untested items, next single step, and blockers.
- **Hard guardrails**: never push directly to `main`, work on feature branches with PRs, require explicit user approval for merge/deploy/publish/delete, and report only observed test results.
- **Consistent starter defaults**: new projects inherit `AGENTS.md`, `PROJECT_CONTEXT.md`, `NEXT_TASK.md`, and pinned `.agents/skills/` (`caveman` and `ponytail`).

## Core components

- [Agent rules template](templates/AGENTS.md) and [framework rules](AGENTS.md)
- [Project context template](templates/PROJECT_CONTEXT.md)
- [Task template](templates/TASK_TEMPLATE.md)
- [Daily state tracker](NEXT_TASK.md)
- [Vendored Skills guide](docs/cloud-skills.md) (`caveman` + `ponytail`)
- [New-project initializer](scripts/init_repo_skills.py)
- [Maintenance & offline checks](CONTRIBUTING.md) · [Security](SECURITY.md) · [License pending](LICENSE_PENDING.md)

## Quickstart for a new project

From a workspace containing this repository, run the standard-library initializer against an approved empty Git repository (an initial `README.md` is allowed):

```sh
python3 scripts/init_repo_skills.py <approved-new-project-root>
```

Pass `--disable-skills` only if the user explicitly disables `caveman` and `ponytail`. For existing repositories, merge the needed rules into `AGENTS.md` without overwriting existing project rules or code.

## Offline validation

```sh
python3 scripts/validate.py
python3 scripts/test_validate.py
python3 scripts/verify_repo_skills.py
python3 scripts/privacy_audit.py
git diff --check
```

## Archive and license

Historical dual-tool handoff snapshots are preserved read-only under `docs/handoff/` and `docs/tasks/`. License selection is pending; see [LICENSE_PENDING.md](LICENSE_PENDING.md).

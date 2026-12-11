# 贡献与维护

先在 Issue 说明范围和验收，再经用户批准在功能分支提交。文档与脚手架优先，不引入服务端应用或运行时依赖。只提交通用示例，不带私有项目材料。

## 离线校验

在具备 Python 3 的工作区运行：

```sh
python3 scripts/validate.py
python3 scripts/test_validate.py
python3 scripts/verify_repo_skills.py
python3 scripts/privacy_audit.py
git diff --check
```

仅依赖 Python 3 标准库，无需联网或安装第三方包。校验覆盖必需文件、活跃文档相对链接、共享模板字段、固定仓库 Skill 完整性、规范一致性及常见凭据特征；不验证外部链接、平台权限或穷尽秘密。

PR 使用 [PR 模板](.github/pull_request_template.md)，交付 `REVIEW` 并等待用户审阅，未经用户当次明确授权不得合并或发布（经当次明确授权可由 AI 通过 PR 合并）。新项目规则使用 [可复用 AGENTS](templates/AGENTS.md)。许可证待决定，见 [LICENSE_PENDING.md](LICENSE_PENDING.md)。

## CI 检查

`.github/workflows/docs.yml` 在 push 到 `main` 与 PR 事件运行标准库校验及空白符检查，权限仅限只读 `contents`。本地通过仅证明当前静态快照，远端状态以 PR Checks 中的 `documentation` 实际 run 为准。

## 安全与隐私

敏感问题或潜在凭据泄露请遵循 [SECURITY.md](SECURITY.md) 的私密处理原则，不在公开 Issue 或 PR 中附带秘密或私有项目数据。

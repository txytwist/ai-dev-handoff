# caveman / ponytail：默认继承与验证

新项目默认继承两个仓库 Skill；只有用户明确禁用时才跳过并记录。基础安全、测试和授权规范不因 Skill 加载失败而被删除。目录 `.agents/skills/` 只配置两份指令型 Skill，不安装上游 hooks、代理、全局规则、遥测或额外插件。

## 官方来源与许可

2026-11-24 核查上游 README、安装指引及许可文件（不是独立身份认证或安全认证）：

- caveman：https://github.com/JuliusBrussee/caveman ，固定提交 `47c61be2d10a354f0c5cbe2b90959d24c06b16c6`。Apache-2.0（含根 `LICENSE`、`NOTICE` 及 `LICENSE-MIT`）。商标不随代码许可授权，无上游背书声明。
- ponytail：https://github.com/DietrichGebert/ponytail ，固定提交 `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`。MIT，Copyright (c) 2026 DietrichGebert，随副本保留。

这些第三方许可仅适用于标明的第三方文件；不为 AI Dev Handoff 根项目选定许可证，[LICENSE_PENDING.md](../LICENSE_PENDING.md) 不变。

完整性边界：仅保留 `caveman` 的 `SKILL.md`、`README.md` 与 `ponytail` 的 `SKILL.md` 及上述许可声明，两份 `SKILL.md` 逐字节保留。所有上游路径、原始与安装后 SHA256 见 `.agents/skills/manifest.json`。`ultracave`、`megacave`、附加命令及 hooks 状态持久化均不在本包范围。

## 新项目默认初始化

用户批准新项目初始化后，默认生成 `AGENTS.md`、`PROJECT_CONTEXT.md`、`NEXT_TASK.md` 并完整继承 `.agents/skills/`（`manifest.json`、两份 Skill 与许可）：

```sh
python3 scripts/init_repo_skills.py <approved-new-project-root>
```

目标必须是已获准的新 Git 仓库根目录，允许已有初始 `README.md`，拒绝重新初始化或覆盖现有文件。已有项目请手动合并必要规则。

只有用户明确禁用两个 Skill 时才运行：

```sh
python3 scripts/init_repo_skills.py <approved-new-project-root> --disable-skills
```

该标志会把禁用决定记录到 `PROJECT_CONTEXT.md`，仍生成保留全部安全、测试、授权与记录规则的 `AGENTS.md`。会话中只禁用某一个 Skill 时，仅跳过该 Skill 并记录范围。

## 离线验证与使用约束

```sh
python3 scripts/verify_repo_skills.py
```

脚本仅用 Python 3 标准库离线校验 `.agents/skills/` 完整性、`manifest.json` 哈希、新项目继承、防覆盖保护、损坏检测及规范一致性，不调用外部模型或运行上游安装器。

每次新会话须按 `AGENTS.md` 主动读取 `.agents/skills/caveman/SKILL.md` 与 `.agents/skills/ponytail/SKILL.md` 全文并按文件指令执行；文件存在不等于自动激活，加载失败必须报告具体 Skill、路径与原因。

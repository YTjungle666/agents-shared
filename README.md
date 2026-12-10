# agents-shared

本机四个 agent（Claude Code / Codex / Pi / Hermes）共享的 skills 与 MCP 定义。
设计定稿见 `~/桌面/AGENTS-V1-IMPLEMENTATION-评审.md`，约束如下。

## 目录

```
skills/<name>/SKILL.md     共享技能（canonical）
mcp/<name>.toml            一个 MCP server 一个文件
bin/agents-shared          promote / check / apply / rollback / doctor
reports/                   只读漂移报告
generated/<sha>/           快照（派生，不进 git）
current -> generated/<sha> 原子切换点（不进 git）
```

## 原则

- 单一 canonical 源、单一写入者；agent 不直接写别人的配置。
- skill 先写自己 bot home 的 `skills/` 本地生效；值得共享才 `promote`。
- 准入：frontmatter、gitleaks、危险命令/绝对路径/密钥扫描、`used_by>=2`、总数上限 30。
- 分发：canonical → 各 Orca bot home 的 `skills/`（Orca 再链到该 bot 的 `.claude/.agents`）；
  Hermes 用 `skills.external_dirs` 指 `current`。
- 不写 owner 级 `~/.claude/skills`、`~/.codex/skills`、`~/.agents/skills`。
- MCP 写面：`orca bot tools add --bot`、Hermes `config.yaml` 受管段、Codex TOML、Pi JSON；
  owner 级配置只 check 不写。密钥放仓外 `~/.config/agents-secrets/`。
- 无守护进程：apply 并进 `promote`，每周 drift automation 兜底。
- Hermes 的 158 个本地技能不纳入共享；只共享多 agent 都要用的那一小撮。

## 当前阶段

v1 只做只读 `check`：汇总各 bot/各配置的 MCP 与 skills 实际状态，与 `mcp/*.toml` 对比出漂移。
canary 通过前不 `apply`。

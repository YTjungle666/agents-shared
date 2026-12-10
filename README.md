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
- 分发不是单一写面：canonical 只写一处（各 bot home 的 `skills/`），但四家 agent
  的原生发现入口不同，必须分别确认（2026-12-10 用各家 CLI 在 bot home 实测）：

  | agent | 原生入口 | bot home 能否发现 | 本机状态 |
  |---|---|---|---|
  | Claude Code | `<bot home>/.claude/skills`（项目级） | 能 | Orca 自动建链，已验 |
  | Codex | `<bot home>/.agents/skills`（项目级） | 能 | Orca 自动建链，已验 |
  | Pi | 项目级 `.agents/skills`，但需项目受信任 | 信任后能 | `~/.pi/agent/trust.json` 信任父目录 `~/.orca/bots`，已验 |
  | Hermes | 只认 `~/.hermes/skills` 与 `skills.external_dirs`，不看 bot home | 需配 `external_dirs` | 目前 `[]`，未生效 |

- Pi 的 `.agents/skills` 只在项目级发现、遇 repo root 停；bot home 不是 git 仓，
  所以必须靠信任文件放行。信任父目录 `~/.orca/bots` 一次覆盖现有与未来所有 bot，
  比逐 bot 写 `settings.json` 的 skills 绝对路径更稳，也让普通仓库仍需逐项信任。
  代价：bot home 下的 `.pi/settings.json`、`.pi/extensions` 也会一并受信。
- Hermes 的 `find_project_root` 要求 `.git`，bot home 不是仓库，`skills trust` 不解决问题；
  唯一入口是 `skills.external_dirs: ["<bot home>/skills"]`（实测指向该目录即能读到）。
- 不写 owner 级 `~/.claude/skills`、`~/.codex/skills`、`~/.agents/skills`。
- MCP 写面：`orca bot tools add --bot`、Hermes `config.yaml` 受管段、Codex TOML、Pi JSON；
  owner 级配置只 check 不写。密钥放仓外 `~/.config/agents-secrets/`。
- 无守护进程：apply 并进 `promote`，每周 drift automation 兜底。
- Hermes 的 158 个本地技能不纳入共享；只共享多 agent 都要用的那一小撮。

## 当前阶段

v1 只做只读 `check`：汇总各 bot/各配置的 MCP 实际状态，与 `mcp/*.toml` 对比出漂移。
canary 通过前不 `apply`。

## 用法

### `agents-shared check`

只读检查：汇总本机每个 Orca bot 的 MCP 与 skills 实际状态，与 `mcp/*.toml` 注册表和
canonical `skills/` 对比，报告漂移。
**不写入** `~/.codex/config.toml`、`~/.pi/agent/mcp.json`、`~/.hermes/config.yaml`、`~/.claude.json`
或任何 bot 配置，不建软链，不联网。

```sh
bin/agents-shared check           # 人类可读表格 + 结论
bin/agents-shared check --json    # 机器可读 JSON（summary / findings / observed / registry / skills）
```

可选参数：

| 参数 | 说明 |
|---|---|
| `--repo <dir>` | 仓库根目录（默认：脚本所在仓库） |
| `--home <dir>` | 用户 home（默认：`$HOME`；测试时指向 fixture） |
| `--orca <path>` | `orca` 可执行文件（默认：`$ORCA_CLI_COMMAND` 或 `orca`） |
| `--timeout <秒>` | 单次 `orca bot tools` 超时（默认 30） |

退出码：**0** 无漂移，**1** 有漂移，**2** 有数据源读取失败或注册表本身非法
（同名映射到多个 endpoint、name+endpoint 完全重复的条目都会让注册表判定为非法）。

#### 数据源

- `orca bot list --json` 的 `result.bots[].id`（判 stale 的权威来源）；
- 对每个 bot 运行 `orca bot tools --bot "<name>" --json`，读 `result.own` / `result.inherited` / `result.problems`；
- `~/.orca/bots/*/.orca/bot-tools.json`；
- `~/.codex/config.toml` 的 `[mcp_servers]`；
- `~/.pi/agent/mcp.json` 的 `mcpServers`；
- `~/.hermes/config.yaml` 的 `mcp_servers` 与 `skills.external_dirs`；
- skills：每个 bot home 的 `skills/`、`.claude/skills/`、`.agents/skills/`，`~/.hermes/skills`，
  `~/.pi/agent/settings.json` 的 `skills`，`~/.pi/agent/trust.json`，`~/.codex/skills`。

bot 列表来自 `~/.orca/bots/*/bot.json`。缺失的配置文件只记为警告，不升级为读取失败。

**stale bot home 判定**（定稿：按 id 集合差，不靠报错文本）：

1. 先调 `orca bot list --json`，取 `result.bots[].id`（也兼容裸 `{bots: [...]}`）；
2. 与 `~/.orca/bots/*/bot.json` 的 `id` 做集合差；差集里的 bot home 记为
   **stale bot home**，警告里带 `id`，跳过该 bot（不读它的配置、不算它的部署），
   用其余 bot 继续出结论；
3. 单个 bot 仍以 `orca bot tools` 的 `No bot named` 报错作兜底（Orca 版本差异），
   但结论以 id 差集为准。

以下情况判定为 **exit 2**（结论不完整，避免假绿）：

- `orca bot list` 调用或解析失败 → `bot list failed`；
- `bot list` 成功但返回 0 个 bot，而 `~/.orca/bots` 下仍有 `bot.json`
  → `bot list returned 0 bots`。否则全部 bot 被当 stale 跳过、什么都没检查却给绿灯。

#### 漂移类型

报告按 endpoint 指纹（`sha256`，URL 或 `command+args`，**不看名字**）归并，并区分：

| 类型 | 含义 |
|---|---|
| 未登记 `unregistered` | 实际部署了，但注册表里没有这个 endpoint |
| 已落地未登记 `deployed_unregistered` | 名字已登记，但实际 endpoint 指纹与注册表不一致 |
| 只登记未落地 `registered_not_deployed` | 注册表有，实际没有任何 bot 部署 |
| endpoint 重复 `duplicate_endpoint` | 同一 endpoint 指纹出现在多个名字下（注册表内或实际配置内） |
| scope 不符 `scope_mismatch` | 注册表 `agents` 与实际部署的 agent 集合不一致 |
| endpoint 哈希不符 `endpoint_hash_mismatch` | 实际指纹与注册表 `expect_sha256` 不一致 |
| endpoint 冲突 `endpoint_conflict` | 同一名字在不同配置源里指向不同 endpoint |
| 健康问题 `health_problem` | `orca bot tools` 的 `result.problems` 非空 |
| 技能分发失败 `skill_not_distributed` | canonical 里有，但没有任何 agent 通过发现路径读到 |
| 未登记技能 `skill_unregistered` | 通过共享路径能读到，但 canonical `skills/` 里没有 |
| 技能链缺失 `skill_chain_missing` | 技能落在 bot home 的 `skills/`，但没链进该 agent 的发现目录 |

#### skills 可见性

输出 `skills.matrix`：技能名 → 每个 agent 的可见条目，条目带来源
（`bot-home` 落地区、`bot-home-chain` 链、`external_dirs`、`pi-settings`、`owner` 用户级）、
`chain`（`present` / `broken`）、`scope`（`shared` / `owner`）与 `stale`。

- `bot-home` 只是落地区，**不算可见**；必须经 `.claude/skills`、`.agents/skills`（Pi 还需 bot home 受信）、
  `external_dirs` 等发现路径才算可见。
- owner 级技能（Hermes 自有库、Codex `.system`）按 README 不纳入共享，只在 `skills.owner_only`
  列出数量，不计入漂移。
- **会话可见性无法离线判定**：技能是启动时快照，文件落盘、链已建 ≠ 已运行的会话能加载。
  报告里只区分「链/配置层在」和「会话能看到」，后者一律标 `session=unknown`，不假装能测。

#### 注册表格式

`mcp/<name>.toml`，一个 server 一个文件：

```toml
name = "yt-dev"
transport = "stdio"            # stdio | http | sse | ws | streamable-http
command = "/home/user/.hermes/bin/yt-dev-mcp"   # 或 url = "https://..."
args = []                      # 可选
agents = ["claude", "codex", "pi", "hermes"]    # 或 ["all"]
enabled_tools = []
version = "1.2.3"
# expect_sha256 = "<64 位 hex>"  # 可选，钉死 endpoint 指纹
risk = "low"
# health = { ... }               # 可选，透传到 JSON 报告
```

空注册表（`mcp/` 为空）是合法状态，此时所有实际部署都会被报成「未登记」。

同名异 endpoint、name+fingerprint 完全重复的条目会让注册表判定为非法，报 error 并退出 2，
而不是降级成 warning / 漂移项。

### 已知限制（v1）

- `expect_sha256` 钉的是 **endpoint 指纹**（URL，或 `command+args` 的 sha256），
  **不是 MCP 二进制文件本身的哈希**；它用于发现 endpoint 漂移，不能验证可执行文件内容。
- `orca bot tools` 的 inherited 条目只有名字，endpoint 是从其 `detail` 推断的；
  `command` 的 `args` 无法可靠恢复，推断失败时会回退到按名称匹配（报告中标记 `unknown`）。
  新增 bot 或出现同名不同 endpoint 时，应以显式注册项为准，不要依赖推断。
- `health` 字段当前只解析并透传到 JSON，**不会**主动启动 MCP 做 `tools/list` 探活
  （只读、不联网、不拉起进程）；健康信息只来自 `orca bot tools` 的 `result.problems`。

### 测试

```sh
python3 -m unittest discover -s tests
```

覆盖空注册表、endpoint 重复、scope 不符、配置读取失败、注册表冲突/重复（exit 2）、
skills 可见性矩阵（链、external_dirs、Pi 信任、owner 级、分发失败/未登记/链缺失）、
stale bot home（部分 stale 带 id 且继续检查；全 stale / bot list 失败 / 空列表 → exit 2），
以及只读性（跑前后文件字节不变）。
测试全部在临时目录里构造 fixture，不联网、不读真实 home。

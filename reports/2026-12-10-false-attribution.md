# 假归属审计（只读，未删除任何记忆）

日期：2026-12-10

判定：群聊/local 会话里文本带「YT 明确/要求/给出/说/决定」，且**主题属于本轮 AGENTS-V1 评审**的，视为高置信假归属——这些内容来自 agent 的评审发言，不是 YT 的原话。

## 高置信（9 条唯一 id，建议定向 invalidate）

候选 17 条，按记忆 id 去重后 9 条；其余是同一条事实在不同 chat 标签下的重复。

- `7a7f6336-af07-4fcd-8619-87df3cd083ac` ['source:hermes'] · `f7edfba80bea`
  `/home/ytjungle/Plan/agents-v1-review/REVIEW-hermes.md` 的“要 YT 拍的”部分列出待 YT 拍板事项：共享仓放 home（+GitHub）还是切 `/srv`（文档建议 home）、moderator 谁当（写有“上一轮 YT 说分工由 Codex 定”）、要不要“审核员/记忆管理员”两个 bot。 | Where: /home/ytjungle/Plan/agents-v1-review/REVIEW-hermes.md | Involving: YT（待
- `f7a1545a-5186-46d7-95e6-b5844a6eca11` ['source:hermes'] · `f7edfba80bea`
  YT 明确不建议照搬 302/国内镜像/hf-mirror 相关做法。 | Involving: YT | 这些做法不适合作为该方案的基础。
- `1ce814da-5829-4a5f-8c7a-c90327885247` ['source:hermes'] · `f7edfba80bea`
  YT 给出的落地顺序是：先建空仓 + 只读 `verify` 跑出现有 drift 清单，把 `yt-dev-routing`、`dependency-upgrade` 收进去验证分发，MCP 先只读 verify 再单 bot 试点，最后自动 apply + drift 告警。 | Involving: YT | 用于分阶段落地并控制风险。
- `ef3ab4ad-76ea-4304-a095-cfe3bf1b1018` ['source:hermes'] · `f7edfba80bea`
  YT 要求配置分发防污染：apply 只读仓、不接受任意路径；每次 apply 写 `last-applied.json` 并留快照可 rollback；Hermes 对共享技能设只读。 | Where: apply 流程与 Hermes 共享技能 | Involving: YT、Hermes | 防止 apply 写入任意路径或污染配置，并保留回滚能力。
- `bb73507c-6f06-47b1-812f-2164da061304` ['source:hermes'] · `f7edfba80bea`
  YT 要求 MCP 配置按一个 server 一个 `mcp/<name>.toml` 文件保存，认为比单个 registry.toml 更好 diff、并发不冲突。 | Where: `~/agents-shared/mcp/` | Involving: YT | 便于 diff 和并发修改。
- `cf344e4a-8689-4843-a841-39ed44c78bc0` ['source:hermes'] · `f7edfba80bea`
  YT 要求配置分发在 apply 之外配套 verify 和定时 drift 巡检，并每周 drift 报告。 | When: 每周 | Involving: YT | 用于持续发现 agent 配置漂移。
- `b17fbb43-c082-44e7-95c9-4ab6b240ce5a` ['source:hermes'] · `f7edfba80bea`
  YT 要求 MCP registry 补字段：按 endpoint 指纹去重（不按名字）、scope（all / 指定 bot）、secret 引用而非明文、版本 pin（npx 必须 pin）、`tools/list` 健康检查、`managed` 标记（只动自己的块，冲突整体拒绝）。 | Where: MCP registry | Involving: YT | 避免同名碰撞、明文密钥和不可复现的 MCP 依赖。
- `e9d53da3-2112-4da7-830d-59aef896b723` ['source:hermes'] · `f7edfba80bea`
  YT 要求 MCP 配置只写两个面：Orca bot 用 `orca bot tools add ... --bot <name>`，Hermes 写 `config.yaml`；写入面从 4 处降到 1～2 处以抗重写。 | Where: Orca bot 与 Hermes | Involving: YT、Orca、Hermes | Orca 会重写 agent 配置，集中写入面可以降低被覆盖风险。
- `143bd5cf-2acc-4159-b439-60bac7de5ac9` ['source:hermes'] · `f7edfba80bea`
  YT 明确 GitHub 发版不能删 `dev_publish`，发版只走 `dev_publish`（带保护规则、可审计），禁止 agent 手搓 `gh release create`。 | Where: GitHub | Involving: YT | 硬删 `dev_publish` 只是不需要发版的局部决定，不能照搬；发版需要保护规则和可审计性。

## 待人工判断（344 条，多数是 YT 真实表态，不要动）

这些带「YT 说/要求」但主题不属于本轮评审，初步看是真实表态（模型配置、密钥处理、运维约定等），保留。

## 已剔除的误报

- `a33a27f4…`「PVE 宿主 10.10.10.100 禁止触碰」：命中了「快照」关键词，但这是 YT 的真实约束，保留。

## 建议

只对「高置信」清单做 `invalidate_memory`，逐条执行并记录；「待人工判断」不动。清单里若有你确实说过的话，跳过即可。

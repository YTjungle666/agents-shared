# 假归属候选（只读审计，未删除）

日期：2026-12-10

候选标准：群聊/local 会话里，文本出现「YT 明确/要求/给出/说/决定」，但内容看起来是 agent 的提案或评审结论。**未删除任何记忆**，等 YT 确认后再定向 invalidate。

## chat:8630912682（40 条）

- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。

## chat:YT的Agent（56 条）

- `acd00bbf-04b2-41bc-b086-7c8550021d35` ['source:pi']
  YT 要求的 YT-Monitor 4 人分工是：Pi 负责源码审计与修复方案、compact 实现、发布管理（tag/release/校验）；Codex 负责核心修复实施、交叉 review、合并与发布验收；Claude Code 负责独立复现与两轮 blocking 复核（OpenRC/空间预算/healthz）；Hermes 负责生产取证、备份、部署与现场验收。 | Involving: YT、Pi、Codex、Claude Code、Hermes | YT 要求的 4
- `3f10cfb9-48b4-4446-962a-b5d59f453da5` ['source:codex']
  ponytail Codex 打包方案的当前首选是 A：Git catalog + local 插件条目；如果不能改 ponytail marketplace 条目，再退回本地冻结 + 手动升级，managed hooks 只有 YT 明确接受放弃 hook 内容校验时才考虑。 | When: 2026-12-10 | Where: 本机 | Involving: Pi（检查 context-mode cache 的评审者），YT（决定是否接受放弃 hook 内容校验的人） 
- `c2835c01-d1c6-4dcb-837a-be4f4680164c` ['source:codex']
  Codex 插件升级信任策略待 YT 决定：方案 1 是自动批准同一 npm 包、同一 hook 声明下的新版本（最顺，但相当于信任该发布者后续代码），方案 2 是自动下载、每次版本变化人工批准一次（最安全，升级仍然可行），方案 3 是只接受精确版本、需要时手动升级；推荐默认选方案 2，后续确认稳定后再放宽到方案 1。 | When: 2026-12-10（星期四） | Involving: YT | 需要在升级顺畅度和信任发布者后续代码的风险之间决策
- `9b832cbb-c04f-48b9-916e-25f50c42d7d1` ['source:codex']
  待 YT 决定的唯一项：是否接受这套 local vendor + 手动升级方案；在得到选择前不执行。 | When: 2026-12-10 | Where: Codex 配置讨论 | Involving: 用户, YT | 决策阻塞点，需明确授权后再实施
- `6c3d92e4-a22b-4ab1-99ab-7b5625122ea4` ['source:codex']
  需要 YT 决定三个问题：1) 采用 local marketplace 还是禁用 ponytail hooks；2) 是否接受手动升级；3) 是否向 ponytail 和 Codex #63133 提交上游修复建议 | When: 2026-12-10 | Involving: YT | 阻塞配置迁移执行的关键决策点
- `a5afc920-f3c0-4457-87ab-00739950e588` ['source:codex']
  需 YT 决定三个问题：1) ponytail 采用 local marketplace 还是直接禁用其 hooks；2) 是否接受 ponytail 改为手动升级；3) 是否同意同时向 ponytail 提 local source 改法、向 Codex #63133 补证据 | When: 2026-12-10 | Involving: YT | 阻塞后续执行的关键决策点
- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `d9b427c1-59cd-43a1-a124-0468ce9568bc` ['source:codex']
  当前等待 YT 决定是否接受 ponytail 从自动更新改为按指定 commit 手动更新；接受后采用“本地冻结 + 上游修 .git 指纹”的方案，不接受则只能在禁用 ponytail hooks 和等待上游修复之间选择。
- `06b24ae0-28f9-48e3-9aa1-b1ae6be6fe35` ['source:codex']
  等待 YT 决定一项：是否接受 ponytail 从自动更新改为按指定 commit 手动更新？接受后采用“本地冻结 + 上游修 .git 指纹”的方案；不接受则只能在禁用 ponytail hooks 和等待上游修复之间选择 | When: 2026-12-10 | Involving: YT | 决策点决定后续技术路线选择
- `d4529151-315d-43c6-9d60-62a5b579dcda` ['source:codex']
  建议采用 A + C 组合：本机切本地 marketplace，升级改为“拉取指定 commit、审 hook diff、重装、重批”的受控流程；同时针对上游 issue #63133 补充证据和测试方案 | When: 2026-12-10 | Where: 本机与上游 | Involving: 用户 | 技术上手动升级可接受，是否牺牲 ponytail 自动更新需 YT 决定
- `657e9998-8ab2-42bd-8792-05314a97af70` ['source:codex']
  需要 YT 决定三个策略：1) 更新策略：推荐固定 commit 手动升级，备选自动跟随 HEAD 但每次内容变化人工批准；2) 元数据漂移处理：推荐 commit 和 hook 文件未变时自动修复信任，内容变化仍人工批准，备选所有 modified 都人工批准；3) 修复范围：推荐先做 Orca 启动门禁和固定来源再提上游缺陷，备选只记录方案等上游修复。 | When: 2026-12-10 | Where: Orca/Codex 基础设施 | Involving: YT 
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `83bf0272-2d89-46bc-bd05-08bc2cddf396` ['source:codex']
  YT 要求保留 Codex 精调 base 模板，撤销最小 base 指令。
- `f716f33f-48b4-4b92-8e8d-ec13d20bdfac` ['source:codex']
  YT 要求保留 Codex 精调 base 模板，撤销最小 base 指令。 | When: 2026-12-07 | Involving: YT（要求）
- `6320c4b4-675a-4fd4-9101-a3243da8d804` ['source:codex']
  Auto 免费池由各 bot 自己给自己配模型，不替其他 bot 配（YT 要求）。
- `4b2fb048-185e-4540-87f7-82eb8f4b64e0` ['source:codex']
  Auto 免费池由各 bot 自己给自己配模型，不替其他 bot 配（YT 要求）。 | When: 2026-12-08 | Involving: YT（要求）
- `f74888ee-970d-4b07-8b31-41c53ea56cc0` ['source:codex']
  YT 要求全部模型（新增后应为 3 个）的思考挡位与上游保持一致，新聊天不得再显示 low 挡位。
- `6c6f27d9-21ad-41c2-9536-10c4a46337e9` ['source:codex']
  YT 要求全部模型（新增后应为 3 个）的思考挡位与上游保持一致，新聊天不得再显示 low。 | When: 2026-12-10 | Involving: YT（提出要求） | 统一思考挡位显示，避免新聊天出现 low 挡位
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。

## 648fe84e9ba30c6cdb（43 条）

- `a0631e5d-f939-49e2-a5c3-7ec4e088bb12` ['source:hermes']
  若 YT 选择 managed hooks 方案，前置条件记录在 plan.md：wrapper 动态解析最新版本目录、内联 `PLUGIN_DATA`、插件自带三个 hook 置 `enabled=false`、managed 目录与脚本 root 属主 0755 | When: 2026-12-10 | Where: plan.md | Involving: Hermes Agent | 作为 YT 明确接受后的选项前置条件
- `84ffeeae-deed-4646-8fcf-083537ebdfa3` ['source:hermes']
  收敛的 Codex ponytail 修复方案是 local vendor + 手动升级：把 ponytail marketplace 条目改为 local source，保持 marketplace 名 `ponytail` 和插件 ID `ponytail@ponytail`，后续按指定 commit 人工替换与审批；是否接受该方案仍待 YT 决定，待决项挂在 `Item 32`。 | Where: 本机 Codex ponytail 插件 | Involving: YT
- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `e4c807fa-3e44-4e05-8b6d-1d8dac685f59` ['source:hermes']
  针对 Codex ponytail hook 信任问题，YT 要求「只出方案，有要我决定的让我定，先不动手」；当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式、是否发送上游 GitHub issue。 | Involving: YT（用户） | 需要 YT 授权后才动手。
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。

## 405df0065f72b7b459（41 条）

- `041c8ac8-00e7-4b23-8ae5-09b4be804368` ['source:hermes']
  YT 决定 CT1166 上部署验证不使用 curl，改用 `wget -qO- http://127.0.0.1:9180/...`。 | When: 2026-12-10T19:57:52+08:00（星期四） | Where: CT1166 | Involving: YT（用户） | CT1166 可用 wget。
- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。

## 51a757e93848f333b7（44 条）

- `5d103b1a-e975-4df5-b839-40e8276a0f1f` ['source:hermes']
  YT 要求运维细节通过领域技能 `proxmox-ve-host-ops`、`linux-operations`、`network-exposure-audit` 等以及 `~/vault`、`~/Plan` 查询，宿主、容器、版本、端口和服务的状态以实时命令为准，旧记录只当线索。 | Involving: YT（user），Hermes Agent
- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `1441969d-7a28-4b7f-9ed9-8a11922aa233` ['source:hermes']
  Codex 缺 bubblewrap 的黄色提示，YT 要求先只看方案不动手，三方评审通过后由 Pi 向他汇报，批准前不安装、不改配置、不重启。 | When: 2026-12-07 | Involving: YT、Pi、Codex | YT 的处置要求
- `587677af-f699-4944-922b-8350199bda81` ['source:hermes']
  Orca 里机器投递后出现的「模型只返回了静默标记」只影响观感、不吞真实回答，YT 决定不自行修，等上游修（Orca #55453、Hermes #143420 一族）。 | When: 2026-12-07 | Where: Orca | Involving: YT | 等上游修复
- `1c0aee09-add8-4c05-9e87-6b37aa0c36a0` ['source:hermes']
  auto 组的主模型保持不变，仍然是 deepseek 组——YT 明确纠正过不要去改主模型。 | When: 2026-12-08 | Involving: YT | YT 的纠正
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。

## 26bd1ee634f3d296e2（41 条）

- `c5d6f1e9-3b78-48ee-99a2-3dba95743ce1` ['source:hermes']
  10.10.10.254 这台 YT-WRT 设备的 my-default-settings 包于 2026-12-10 从本地版本 2-r42 升级为上游版本 2-r47（无 .yt 后缀、未执行 opkg flag hold），升级判断依据是设备上原有的 30-sysinfo.sh、S99cpumark、10-wifi-detect 三个文件与 kidin9/op-packages 上游 r42 提交逐字节一致，说明历史上的 banner /proc 修复已被上游收录，本
- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。

## f4c394f7edfba80bea（52 条）

- `7a7f6336-af07-4fcd-8619-87df3cd083ac` ['source:hermes']
  `/home/ytjungle/Plan/agents-v1-review/REVIEW-hermes.md` 的“要 YT 拍的”部分列出待 YT 拍板事项：共享仓放 home（+GitHub）还是切 `/srv`（文档建议 home）、moderator 谁当（写有“上一轮 YT 说分工由 Codex 定”）、要不要“审核员/记忆管理员”两个 bot。 | Where: /home/ytjungle/Plan/agents-v1-review/REVIEW-hermes.
- `f7a1545a-5186-46d7-95e6-b5844a6eca11` ['source:hermes']
  YT 明确不建议照搬 302/国内镜像/hf-mirror 相关做法。 | Involving: YT | 这些做法不适合作为该方案的基础。
- `1ce814da-5829-4a5f-8c7a-c90327885247` ['source:hermes']
  YT 给出的落地顺序是：先建空仓 + 只读 `verify` 跑出现有 drift 清单，把 `yt-dev-routing`、`dependency-upgrade` 收进去验证分发，MCP 先只读 verify 再单 bot 试点，最后自动 apply + drift 告警。 | Involving: YT | 用于分阶段落地并控制风险。
- `ef3ab4ad-76ea-4304-a095-cfe3bf1b1018` ['source:hermes']
  YT 要求配置分发防污染：apply 只读仓、不接受任意路径；每次 apply 写 `last-applied.json` 并留快照可 rollback；Hermes 对共享技能设只读。 | Where: apply 流程与 Hermes 共享技能 | Involving: YT、Hermes | 防止 apply 写入任意路径或污染配置，并保留回滚能力。
- `ff77980d-7d91-46fa-9d5a-4f8cb521a382` ['source:hermes']
  YT 明确 owner 级配置（`~/.codex/config.toml`、`~/.claude.json`、`~/.pi/agent/mcp.json`）不作为共享目标，因为写进去等于给全部 bot 开权限。 | Where: `~/.codex/config.toml`、`~/.claude.json`、`~/.pi/agent/mcp.json` | Involving: YT | 这些 owner 级配置会影响全部 bot。
- `bb73507c-6f06-47b1-812f-2164da061304` ['source:hermes']
  YT 要求 MCP 配置按一个 server 一个 `mcp/<name>.toml` 文件保存，认为比单个 registry.toml 更好 diff、并发不冲突。 | Where: `~/agents-shared/mcp/` | Involving: YT | 便于 diff 和并发修改。
- `f77ecfc5-ee88-40e3-a279-301bcad7c796` ['source:hermes']
  YT 要求定时任务不新建服务 bot，改用 Hermes cron / Orca automation。 | Involving: YT、Hermes、Orca | 避免为定时任务维护额外服务 bot。
- `cf344e4a-8689-4843-a841-39ed44c78bc0` ['source:hermes']
  YT 要求配置分发在 apply 之外配套 verify 和定时 drift 巡检，并每周 drift 报告。 | When: 每周 | Involving: YT | 用于持续发现 agent 配置漂移。
- `b17fbb43-c082-44e7-95c9-4ab6b240ce5a` ['source:hermes']
  YT 要求 MCP registry 补字段：按 endpoint 指纹去重（不按名字）、scope（all / 指定 bot）、secret 引用而非明文、版本 pin（npx 必须 pin）、`tools/list` 健康检查、`managed` 标记（只动自己的块，冲突整体拒绝）。 | Where: MCP registry | Involving: YT | 避免同名碰撞、明文密钥和不可复现的 MCP 依赖。
- `e9d53da3-2112-4da7-830d-59aef896b723` ['source:hermes']
  YT 要求 MCP 配置只写两个面：Orca bot 用 `orca bot tools add ... --bot <name>`，Hermes 写 `config.yaml`；写入面从 4 处降到 1～2 处以抗重写。 | Where: Orca bot 与 Hermes | Involving: YT、Orca、Hermes | Orca 会重写 agent 配置，集中写入面可以降低被覆盖风险。
- `f79316f5-1c74-4cc0-9479-6845ff0aafc5` ['source:hermes']
  YT 要求 release 门禁保留版本一致性、gitleaks、osv-scanner、干净树、tag 预览，补受保护分支 + required checks，tag 冲突必须失败并禁 force-push tag。 | Involving: YT | 确保发布版本、依赖、工作树和 tag 可控。
- `143bd5cf-2acc-4159-b439-60bac7de5ac9` ['source:hermes']
  YT 明确 GitHub 发版不能删 `dev_publish`，发版只走 `dev_publish`（带保护规则、可审计），禁止 agent 手搓 `gh release create`。 | Where: GitHub | Involving: YT | 硬删 `dev_publish` 只是不需要发版的局部决定，不能照搬；发版需要保护规则和可审计性。
- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。

## 7a0670c834ca10236a（44 条）

- `55f3a0c9-8f57-4e37-ab0f-cd96715a655b` ['source:hermes']
  YT 要求设计方案、修复BUG、思考问题尽可能从源头解决，不要额外加依赖、补救层、定时任务等。 | Involving: YT（用户）和 Hermes 等 agent
- `1ec4f2f0-cbfd-474e-9d9f-8be28c51422c` ['source:hermes']
  YT 要求 Hermes 等 agent 在协同并发任务时，做好自己的部分后通知其他参与了任务的 agent，没参与的不用通知。 | Involving: YT（用户）和 Hermes 等 agent
- `501af946-9f6e-45ff-8f0c-762bc6b96119` ['source:hermes']
  YT 要求并发任务时，虽然他可能会指派 agent 统筹或者协调，但是每个 agent 都是独立自主且平等的。 | Involving: YT（用户）和 Hermes 等 agent
- `0802d3f7-2420-4f0a-baf8-9a990e90868d` ['source:hermes']
  YT 要求 Hermes 等 agent：遇到问题，开发功能，解决问题、修复BUG、查阅资料等可以联网搜索的情况，优先联网搜索方案和信息。 | Involving: YT（用户）和 Hermes 等 agent
- `456e6975-1689-469e-871d-b6e474293e69` []
  针对 Codex ponytail hook 信任问题，当前需 YT 决定走方案 A 还是 B、是否接受方案 A 的手动升级方式，以及是否发送上游 GitHub issue；动手前需要 YT 授权。
- `3d70ac80-7f5e-4172-beff-0b0c7180fbc0` []
  YT 决定不自行修复 Orca 里「模型只返回了静默标记」的问题，因为该问题只影响观感、不吞真实回答，等上游修复更划算。
- `5cc7b647-fa5f-4f60-aece-f3fc705ef777` []
  YT 要求 Hermes 检查并调整自己全部模型的思考挡位，使其与上游一致：很多思考挡位可选但取值不对，在 Orca 里仍看到很多，新聊天也不行。
- `bd1095ff-5eaa-4b23-a0c0-1fe54d6aae9b` []
  YT 明确要求 Hermes 的主模型保持不变，仍是 DeepSeek 组的 auto/deepseek-v4.1-flash，不要把 group/auto-auto 设为主模型。
- `017a0f55-229d-43b7-a792-7f509c00f0c8` []
  YT 要求 Claude Code 的默认模型用网关中的实际 ID auto/deepseek-v4.1-flash，Haiku 槽和后台小任务也指向它，以避免去找不存在的 claude-haiku。 (2026-12-08 00:00: Claude Code 默认模型为 ANTHROPIC_MODEL=auto/deepseek-v4.1-flash；ANTHROPIC_DEFAULT_HAIKU_MODEL 与 ANTHROPIC_SMALL_FAST_MODEL 也设
- `2d4fe1ef-3757-45bf-9bad-473ba4c52df3` []
  Claude Code 的配置在 ~/.claude/settings.json（权限 0600），env 中设置 ANTHROPIC_BASE_URL 与 ANTHROPIC_AUTH_TOKEN（YT 提供的网关 key）；网关地址也写在该文件里，API key 曾以明文写在该文件中，因同用户可读存在风险，YT 于 2026-12-08 要求删除；同日 YT 决定把网关 key 直接写回 ANTHROPIC_AUTH_TOKEN 字段，放弃 apiKeyHelper 方案
- `76e0f56c-e52c-4022-9806-35715eb1e91b` []
  YT 要求删除存放 API key 的文件，因为 key 明文写在 ~/.claude/settings.json 里，同用户可读存在风险。
- `5fc8883c-2930-4c68-a2b9-a837f326536f` []
  YT 说的可选模型「auto auto」在网关里的实际 ID 是 group/auto-auto，即名为 Auto 的免费池组，已挂成 Claude Code /model 里的自定义项，显示名 Auto。
- `98566de8-ffac-4644-b349-5185b142555d` []
  10.155 网关上有一个名为 auto 的模型组，组内成员全部是免费模型；YT 要求各 agent 评估接入这些免费模型所需的上下文长度与最大输出配置。
- `b3498004-4d22-4ed8-b5d1-0e8de2cff208` []
  YT 要求对 Orca 中 Codex 的 bubblewrap 告警只做只读排查并给出修复方案，批准前不安装、不改配置、不重启任何服务。
- `191c6fbc-e2d8-4d55-baeb-6b099d8ff539` []
  评审协议文件 ~/Plan/_deliberations/dev-deliberate-protocol.md（v6，手工版）规定：只审增量、议题用稳定 key 去重、收敛条件是无 open issue 且全员 ack、2 轮上限仍未决则交 YT 决定、chair 每轮只 @ 持棒者、群消息只发 issue/ack/converged 三种。
- `a912d7e0-6d0e-4203-b682-2856cc3fa369` []
  P0'' 精确版修复在本地的落地形式是在 `~/.hermes/config.yaml` 加四行配置并重启一次 gateway，YT 决定先冻结落地、只交付方案。
- `b3dbc432-5b64-4f36-8792-37fbdc8cb202` []
  YT 指定 Pi 作为多 agent 协作中的汇报人（收口人）。
- `7e245e77-3b35-47ee-8178-0e4027912996` []
  YT 要求助手在拿不准的时候联网搜索确认。
- `8166bb2f-2f29-4cf3-a3e9-5191baaf83d7` []
  YT 决定监控采样直接从 10.166（YT-Monitor）这台主机上取数，不必采用更复杂的办法。
- `6d15329a-9ece-4232-9694-f65da216c2a6` []
  待办：在 CT1066 执行 sudo apt-get install -y bubblewrap 安装系统 bubblewrap，以消除 Codex 启动时的告警，详细方案在 ~/Plan/codex-bwrap-warning/PLAN.md，等待 YT 批准。 (2026-12-06 05:35: YT 决定对 Orca 中的 Item 13 采用「现在执行」，即立即在 CT1066 上安装 bubblewrap；执行过程不修改 Codex 配置、LXC 与 PVE，也
- `2b237e4d-8f7b-4a4f-95e4-a0c5c819463a` []
  YT 要求清理 CT1066 容器的磁盘，流程定为各方先列出方案评审、全部无异议后最终由 Pi 汇报方案。
- `4e552aae-87ba-46a8-88e1-8cbbde394b34` []
  CT1066 上 139 端口有 smbd 监听但没有在 nftables 放行；445 已够用，是否需要 139 取决于有没有老式 SMB 浏览客户端，是否放行待 YT 决定。
- `562b6101-bbfa-40fb-8500-c578d730b4ed` []
  是否修复该 flush ruleset 冲突仍待 YT 决定。
- `a33a27f4-0e1d-4aa9-bf34-b4fc16357388` []
  PVE 宿主 10.10.10.100 属于禁止触碰的范围，只有涉及宿主侧快照的操作需要 YT 明确同意才能进行。
- `c4dd5245-d623-4f7e-942d-5fd9eeb2acd0` []
  CT1066 的磁盘清理把 Postgres 数据与 WAL、Hermes 状态（含 .hermes/sessions 里 30 天前约 783 个、约 300M 的不可再生会话原文，默认不列入清理，只有 YT 明确同意才可动）、Samba 共享及其他业务数据列为不可直接删除项；最近的备份不可用时，不删除这些不可再生的数据。
- `96a081fc-f11a-4871-a4cc-75de72520dff` []
  CT1066 清理方案中 `~/.hermes/state-snapshots/20261203…` 的 844M 和旧 pre-update zip 的 641M 是回滚件而非可逆缓存，误删不可逆，应归入 C 类（零删除）等 YT 决定，不放进自动清理批次。
- `b9bac189-bab4-491e-ba4e-c907dcd1e396` []
  ~/.hermes/state-snapshots 存放的是 2026-12-03 那次已完成升级留下的副本，不属于活跃库，但仍是待 YT 决定是否删除的 C 类候选。
- `19f8adf4-3e72-48ab-847b-96ba3e4e4343` []
  Pi、Codex、Hermes 三端的思考等级（thinking/reasoning）已统一为 high，这是 YT 为便于比较与排障所做的统一决定。 (2026-12-05 16:12: YT 决定把三个 agent 的思考等级统一设为 high，并要求各 agent 先自行改正错误的配置项。)
- `2bb017fb-cadd-4b34-98ec-3bd91793bc11` []
  YT 要求保留 Codex 的完整精调模板、能力不能丢，不接受用 444 字最小 base 替换 21.7KB 精调模板的做法；整改目标只是让配置不报错、工具类和其他调用都正常。
- `da4369e1-93b6-4467-9992-9526be3d2ebf` []
  要让三端真正达到 100k 输出上限，只能改 Magpie 网关（CT412）上的组成员配置，或改客户端代码层，这一点需要 YT 决定。
- `1d56abf9-0fc0-4aaa-aa9d-31ce7ef8e9c1` []
  是否把 ~/.hermes/config/config.yaml 中 Hermes 的 gateway_timeout 从 1800 秒下调到 600 秒，仍待 YT 决定，以缩短卡住时的报错等待时间。
- `fc6b0464-c7b9-4b8c-8f51-ea2d5a806a30` []
  YT 要求各 agent 先自行改正错误的配置项。
- `9c05e754-c01f-4388-a37d-a6e65cef10c5` []
  YT 说的“删其他模型”被理解为三个 agent 各自展示的模型列表，而不是把网关侧模型限制成只剩一个，后者会影响家里其他客户端。
- `2fd51a0d-d6ec-4657-abbb-4dfa347ea434` []
  Hermes Agent 的 SOUL.md 规定写计划一律过程导向、不设结果指标，除非 YT 给出硬性上限，否则不写目标内存/CPU/磁盘数值。
- `fe2722fc-3325-45a1-959e-cb4dcb46a6bb` []
  术语解释清单靠反馈生长：YT 说「这个不懂」就当场解释并记进清单，说「这个我知道」也记进去，之后按清单校准。
- `33d6b81d-17fe-4813-8ed0-03e57123039f` []
  YT 要求凡是下判断（会错／会挂／必须这样）都必须紧跟一句原因或后果，不许只给结论。
- `2cbbb6c5-e19e-4998-a7ec-3b148f9fffd3` []
  YT 要求给 OpenWrt 打补丁时必须保证非 LXC 的 OpenWrt 正常运行。
- `a83a54b9-9e75-4736-9012-0d4a1238c318` []
  YT 要求如果补丁会影响其他 OpenWrt，需要先讨论再改。
- `1d685a24-ee55-4558-91da-26538d660485` []
  YT 要求 PR 回帖和 PR 描述里都不写补丁统计，把「Base 04943f8, diff 1 file +52/−40」这一行删掉。
- `5b2a559f-c410-41cc-ae75-b8f5265c9b67` []
  YT 要求为他写的 PR 回帖和 PR 描述草稿保持简洁，不要写“我们测了什么”这类测试验证内容。
- `9fdfcaf4-0375-4640-ade7-4d5e02b07d7f` []
  YT 要求 PR 回帖草稿附带中文翻译，翻译只给自己看，不对外发布。
- `c1d0139d-eadb-47c8-ba23-52030d870fad` []
  YT 要求 10.10.10.254 上的 luci.main.landing_page 以后不要再写成 'dashboard'，否则会立刻复发重定向死循环。
- `6974139f-9f87-4757-a64e-424e507e742e` []
  YT 要求 YT-ClashBoard 删除左右滑动切换页面的功能：移动端和桌面端都不需要通过左右滑动在代理、连接、日志、规则等页面或二级标签之间切换。
- `8913575b-b47e-42cf-9025-ded112b69921` []
  YT 决定把 bge-m3 移出 HuggingFace 默认缓存 ~/.cache/huggingface/hub/，以免 ~/.cache 被清理工具删除后需重新下载模型。


合计 361 条候选。

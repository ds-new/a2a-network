# 上游同步记录：xai-org/x-algorithm 9081b33 → 716b683 → 706805e → 7e15606

第 1～7 节是 v0.3 时同步到 `716b683` 的记录，v0.4 核对到 `706805e`，见第 8 节；v0.5 核对到 `7e15606`，见第 9 节。

- 旧固定版本：`9081b332f25634db1c3249ebd3d56fba332fd2e6`（2026-11-18）
- 新固定版本：`716b683178296a7b109de7c3b16273d7d2ebb040`（2026-12-16）
- 两个版本之间上游是一次性快照提交，没有逐条提交说明；下面的判断都来自 `git diff 9081b33 716b683`。
- 同期 A2A 规范 `5f931b8` → `bdd9c9e`，结论见最后一节。

## 1. 上游这一个月改了什么（按组件）

### xai-value-model（打分算术）
- 新增 `completion` 头：视频「看完」概率，只对时长超过 `completion_min_video_duration_ms`（30 s）的视频乘到 video_continuation 项上。默认权重 0。
- 新增 `future_time_5m` 项：预测的「接下来 5 分钟在首页停留秒数」，在一次请求的候选之间减去均值后乘权重（`set_future_time_5m_centered_secs`）。vm-ranker 默认权重 0，home-mixer 写死为 0。
- 其余是这两个字段在 proto / inputs 里的透传。

### home-mixer/params/param.rs 与 vm-ranker/params.rs（默认参数）
- `NotInterestedWeight`：home-mixer -53.07 → -61.8；vm-ranker -47.52 → -61.8。
- vm-ranker/params.rs 现在和 home-mixer 同步（文件头新增 "mirrored from config … last sync"）：favorite 0.5→0.708、click 0.3→0.274、share 2.0→2.118、cont_dwell_time 0.004→0.0075 等。这些值本项目原本就取自 home-mixer，所以对我们没有新变化。
- 视频相关：PostVideoWeight 0→25、VideoContinuationWeight 0→0.005、QuoteWeight 5→7、ProfileVisitSecsWeight 0→0.01、PostUnexplored 0.02→0.015 且包含站外。
- vm-ranker 默认开启：ComputeValueModel、UserDebias（alpha 1、clip 1、按 fav/reply/retweet/quote/click/share 等头）、ContentDedup、ExcludeIneligibleEngagementHeads。DppWindowHalfDistance 0→2.5、DppWindowSidLambda 0→0.5，但 DppWindow 仍为 0（滑窗 DPP 实际未启用）。
- 默认关闭的新开关：NegativityDemotion、Critic（权重 0）、EnableRankerVmRank、NonNsfwConsumerSoftNsfwFilter、CrossAccountSeenFilter、视频轮播的一批开关。
- MaxSeqLengthScoring 1024 → 2048；TeacherScoreSideEffect 开启（蒸馏数据落盘）。

### vm-ranker（打分 / 重排服务）
- `scoring/mod.rs`：价值模型之后、DPP 之前新增三步：`negativity_demotion`（默认关）→ `content_dedup`（默认开）→ `critic`（权重 0）。
- `scoring/content_dedup.rs`（新）：按分数从高到低走一遍，若候选与更高分候选共享原帖 id（转帖）、被引用帖 id、媒体 id 或媒体 MD5，就把它的分数置空，不参与排序。
- `scoring/value_model.rs`：带 PROMOTES_REPLIES / PROMOTES_SHARES / PROMOTES_CLICKS 安全标签的帖子，对应的回复 / 分享（含私信、复制链接）/ 点击（含点击停留）预测不计入加权分。标签来自 home-mixer 新增的 `scorers/vm_ranker_engagement_labels.rs`；under-the-hood 的标签说明里也写明了「Predicted replies are not counted」。
- `top_heads` 解释：保证至少列出一个正向头；可请求全部头。
- `scoring/debias.rs`、`user_debias_store.rs`：支持备用 debias 模型及回退。
- `dpp.rs` 本身没有改动。

### candidate-pipeline
- 新增 `spawned_hydrators` / `run_spawned_hydrators`：水合器在 tokio 任务里并行计算 `fetch_output`，再按声明顺序统一 `apply_output`；任务 panic 会向上传播，被取消则只告警。`pipeline_summary.rs` 配合新增 trace 的 fork/merge。默认实现返回 None，仍走原来的 `run_hydrators`。

### home-mixer（流水线阶段、过滤器、打分器）
- 新过滤器：`organic_same_author_ad_filter`（广告与同作者自然帖不相邻，默认开）、`non_nsfw_consumer_soft_nsfw_filter`（默认关）；`new_user_min_engagement_filter` 大幅扩展（仍默认关）；`previously_seen_posts_filter` 可合并跨账号布隆过滤器（默认关）。
- 打分器：`author_cold_start` 只给「观看者能读懂其语言」的新作者帖子做冷启动提升；`phoenix_scorer` 读出 completion、home_future_time_5m 和可配置的连续值头；`vm_ranker` 增加 cached critic 路径、发送互动资格标签与内容去重输入。
- 选择器：`top_k_score_selector` 把只用于视频轮播的候选（热门视频源、MoE 源）排除在主信息流 Top-K 之外。
- 其余主要是视频轮播、广告位、缓存、under-the-hood 设置页等。

### phoenix（模型）
- `recsys_model.py` +1900 行左右，基本都是可选配置：`candidate_set_attention`（候选之间可以互相注意，新文件 `candidate_set_block.py`）、`video_completion_head`、`wallclock_recency`（距上次各类行为的时间）、`zero_continuous_label_when_negative_action_present`、按头的资格掩码（广告像素头、视频完成头）、搜索蒸馏、teacher embedding 等，**默认值全部为 False / 关闭**。
- `loss_recsys.py`：新增 EGMN（指数 + 高斯混合）停留时长损失、请求内相对标签；`value_heads.py`、优化器（新增 `muon_h.py`）、训练与 checkpoint 代码大量改动。
- 动作集合与默认结构（多动作 sigmoid 头、候选隔离、哈希嵌入）没有变化。

### visibility-filtering
- 规则引擎重写（`rules/engine.rs`、`rule_spec/` 大量增删），新增搜索规则集 `rules/search_rules.rs` 和大量 golden corpus / proptest。
- `tweet_rules.rs`：新增 MutedKeyword 规则（支持「排除我关注的人」的静音词），但只挂在通知提及（NOTIFICATIONS_WRITER_V2_MENTION）上；新增若干 FOSNR、受管制商品（赌博）规则；删除 SOFT_NSFW_NEW_USER 规则。
- 通知面「静音且未关注作者才丢弃」改为「静音即丢弃」（`VIEWER_MUTES_AUTHOR_DROP`）。
- 说明：本项目文件对应表里写的 `visibility-filtering/rules/registry.rs` 在新旧两个版本里都不存在，首页规则列表实际在 `rules/levels.rs` 的 `TIMELINE_HOME`。

### 其余目录（只看了 diffstat 和文档）
- abuse-enforcement-service：邀请回复（invited reply）链、动作控制、封禁顺序等执法逻辑。与我们无关。
- safety-label-source、visibility-filtering-client：标签读取、缓存预热、客户端 RPC 重构和大量属性测试。与我们无关。
- grox：视频叠加层 / 特殊视频的安全筛查流程，新增 NEGATIVE_SENTIMENT 标签任务（该标签作为 vm-ranker debias 特征使用）。与我们无关。
- thunder：帖子存储容量上限、超时、Kafka 监听改动。基础设施，无关。
- phoenix-rankall：基于语义 id 的热门视频处理器。无关。
- under-the-hood：新增设置页、时间线 trace 页和标签说明（含 PROMOTES_* 的解释）。只用来核对含义。
- README.md：明确权重同时在 `vm-ranker/params.rs`（生产打分服务）和 `home-mixer/params/param.rs`（本地回退打分）里，VMRanker 负责 debias、价值模型和 DPP。
- user-cred-v2、simclusters：无变化。

## 2. 我们移植了什么

| 改动 | 上游出处 | 我们的文件 | 对行为的影响 |
|---|---|---|---|
| `not_interested` 权重 -53.07 → -61.8 | home-mixer/params/param.rs、vm-ranker/params.rs | agora/ranking/value_model.py | 默认行为改变：「不感兴趣」预测的扣分更重，负分区间的 offset 归一化分母也随之变大 |
| 互动资格：带 `promotes-replies` / `promotes-shares` / `promotes-clicks` 标签的条目，对应的 reply / share / click 头不计入加权分；`ValueModelWeights.exclude_ineligible_engagement_heads` 默认 True | vm-ranker/scoring/value_model.rs（`exclude_ineligible_heads`）、vm-ranker/params.rs（ExcludeIneligibleEngagementHeads）、home-mixer/scorers/vm_ranker_engagement_labels.rs | value_model.py（`ENGAGEMENT_INELIGIBLE_LABELS`、`ineligible_heads()`、`ScoringInputs.ineligible_heads`）、for_you.py（RankingScorer 从订阅的标注方标签里读取） | 只有当订阅的标注方发出这三种标签时才生效；当前仿真里的标注方不发，所以仿真行为不变 |
| 内容去重：按价值分从高到低，和更高分条目共享内容键的条目被剔除。内容键 = offer id、付费信息的 `contentHash`、免费信息正文的 sha256、同一生产者的同一 SKU | vm-ranker/scoring/content_dedup.rs、vm-ranker/scoring/mod.rs（在价值模型之后、DPP 之前） | for_you.py（`content_keys`、`ContentDedupScorer`、`ContentDedupFilter`，DppRerankScorer 跳过重复项）、skills/x_stack.py（x_rank 同样接入） | 同一份付费内容被多个挂单转卖、同一商家重复挂同一 SKU 时只留最高分的一条；x_rank 的结果里不再出现被去重的条目（调用方按 0 分处理）。当前仿真里没有出现重复内容，未触发 |

其他文字修正：
- value_model.py 文档：作者多样性 0.5 / 0.25 和站外折扣 0.75 在 x-algorithm 的 `vm-ranker/params.rs` 里就有（旧版本也有），原注释说「2026 代码从配置读取」不准确，已改为引用该文件，同时保留与 2023 年 twitter/the-algorithm 数值相同的说明。
- visibility.py 文档：把不存在的 `rules/registry.rs` 改为 `rules/levels.rs`（TIMELINE_HOME）。
- scripts/fetch_upstream.sh 的对应表同步更新；ranking/__init__.py 的版本号更新。

几个实现上的取舍：
- 物理商品只按「同一生产者 + 同一 SKU」去重，不跨商家合并同一 SKU：不同商家的同款商品有价格和信誉差别，用户可能想比价。上游的媒体 MD5 去重是跨作者的，我们对付费信息的 `contentHash` 也是跨生产者的（同一份内容被别人转卖）。
- 上游把重复项分数置空；我们的 Scorer 接口只能改分数，所以先把分数压到 -1（价值分恒 ≥ 0），DPP 跳过它，再由选择后的 `ContentDedupFilter` 移除。
- 去重在 VF 之前，和上游顺序一致（vm-ranker 去重在 home-mixer 选择后可见性过滤之前）。

## 3. 没有移植什么，为什么

| 上游变化 | 结论 | 理由 |
|---|---|---|
| completion 头、PostVideo / VideoContinuation / ProfileVisitSecs / Quote 权重、视频轮播一系列改动 | 不适用 | 我们的动作空间没有视频、引用、主页访问 |
| future_time_5m 项 | 不移植 | 默认权重 0（vm-ranker）/ 写死 0（home-mixer），且需要会话级时长预测头，我们没有 |
| UserDebias 默认开启 | 不适用 | 依赖上游离线训练的用户偏置模型制品；我们的 Phoenix-lite 本来就是每个用户本地训练，不存在跨用户共享模型的用户级偏置 |
| NegativityDemotion、Critic、cached critic、RankerVmRank | 不移植 | 默认关闭或权重 0，不改变默认行为 |
| DPP 滑窗参数（half distance、sid lambda） | 不移植 | DppWindow 仍为 0，滑窗不启用；dpp.rs 无改动 |
| candidate-pipeline 的 spawned hydrators | 不移植 | 默认不启用；我们的水合器本来就互不依赖（MatchHydrator 有注释），asyncio 下也按声明顺序执行，没有可观察的行为差别 |
| author_cold_start 的语言可读性门槛 | 不适用 | Offer 没有语言字段 |
| MaxSeqLengthScoring 1024→2048 | 不移植 | 我们的 `HISTORY_LEN = 24` 是按小模型单独选的，且被调用方直接使用，不按比例跟随 |
| 新过滤器（同作者广告、软色情、新用户最低互动、跨账号已看） | 不适用 / 默认关 | 我们没有广告和这些标签；其余默认关闭 |
| phoenix 的 candidate_set_attention、wallclock_recency、EGMN 损失、按头资格掩码等 | 不移植 | 全是默认关闭的可选配置；其中 candidate_set_attention 会打破候选隔离，与我们「分数与批次组成无关」的设计相冲突 |
| visibility-filtering 规则引擎重写、搜索规则、通知面静音规则 | 不适用 | 首页 TIMELINE_HOME 的行为对我们没有新要求；我们对「静音/拉黑作者」本来就是直接丢弃，和上游新的通知面语义一致；静音词在首页由我们的 MutedKeywordFilter 处理 |

## 4. 行为回归（仿真）

命令：`python -m agora.sim.run --transport memory --seeds 3`（种子 7、8、9），改动前后各跑一次。均值（标准差）：

| 指标 | 带 X 技能 前 | 带 X 技能 后 | 只有基础技能 前 | 只有基础技能 后 |
|---|---|---|---|---|
| mean_relevance | 0.5316 (0.021) | 0.5300 (0.017) | 0.5025 (0.022) | 0.5011 (0.039) |
| positive_rate | 0.6496 (0.036) | 0.6675 (0.016) | 0.5936 (0.012) | 0.5970 (0.034) |
| need_fulfilment | 0.896 (0.125) | 0.827 (0.088) | 0.812 (0.033) | 0.830 (0.055) |
| surplus_per_consumer | 40.29 (20.63) | 39.50 (17.46) | 29.10 (8.88) | 29.99 (6.31) |

| 全局指标 | 前 | 后 |
|---|---|---|
| paid_out_to_bad_actors | 0.0 | 0.0 |
| money_conserved_all | True | True |

3 个种子下 need_fulfilment 下降 0.069，几乎全来自种子 7（1.0 → 0.795）。为判断是噪声还是回退，又跑了 10 个种子（7–16），并做了消融（用猴子补丁把各项改动单独关掉，前置版本复现了上面「前」列的逐种子数值，说明仿真是确定性的）：

- 只开内容去重的结果与改动前逐种子完全相同：仿真中没有重复内容，去重从未触发；互动资格标签同样未触发。全部差异来自 `not_interested` 权重。
- 10 个种子的配对比较（后 − 前）：
  - 带 X 的 positive_rate：+0.022（配对 t = 2.66，p = 0.026）
  - 带 X 的 need_fulfilment：−0.011（标准差 0.107，p = 0.76）
  - 基础组 positive_rate：−0.005（p = 0.72）
- 10 个种子均值：带 X 的 positive_rate 0.6346 → 0.6568，need_fulfilment 0.816 → 0.805，mean_relevance 0.5306 → 0.5297，surplus 33.85 → 34.96。

结论：need_fulfilment 的变化在种子间波动之内，判断为噪声；带 X 组的正反馈率有小幅、较一致的上升。基础组的数字也会变，是因为两组在同一个市场里交互，X 组的决策改变会影响整个世界的演化，不代表基础技能本身有变化。

## 5. A2A 规范 5f931b8 → bdd9c9e

`git diff 5f931b8 bdd9c9e -- specification/ docs/specification.md` 为空。32 个改动文件全部是文档站构建（mkdocs、发布流程、脚本）、合作方指南、扩展列表页（`docs/topics/extensions-list.md`）、Rust SDK 文档页。对 `agora/a2a/` 的一致性没有影响。已把 scripts/fetch_upstream.sh 和 NOTICE 里的 A2A 提交号更新为 `bdd9c9edfaeb11c33714fee059bd73c65ddda4d9`。

## 6. 遗留问题

- 以下文件还写着旧提交号，不在本次可改范围内，需要负责人同步：`README.md`（x-algorithm `9081b33`）、`docs/ARCHITECTURE.md` 第 6 节（`9081b33`）、`docs/PROTOCOL.md`（A2A `5f931b8`）、`agora/a2a/__init__.py`（A2A `5f931b8`）。
- `oon_rescore_in_network_reposts`：vm-ranker/params.rs 的默认值是 true（两个版本都是），home-mixer 本地回退打分写死为 false，我们沿用 false。按 README 的说法生产打分在 vm-ranker，严格说生产默认是 true。这不是本月的上游变化，没有改，留给负责人决定。
- 两个新机制在当前仿真里不触发：没有标注方发 `promotes-*` 标签，也没有重复内容。如果想观察它们的效果，需要在仿真里加一个刷互动的商家和一个转卖付费内容的商家。
- 去重在可见性过滤之前：如果最高分的那份副本随后被 VF 丢弃（例如转卖者被标了 scam-risk），较低分的原版已经被去重删掉，用户两份都看不到。上游顺序相同，但在商品市场里抄袭转卖更常见，可以考虑去重时跳过已带 DROP 级标签的条目，或把去重挪到 VF 之后。
- `exclude_ineligible_engagement_heads` 用「标签存在」判断，不看 severity，与上游一致；我们的标签带 severity，是否加阈值可再讨论。

## 7. 负责人对遗留问题的处理

- **旧提交号**：README、`docs/ARCHITECTURE.md`、`docs/PROTOCOL.md`、`agora/a2a/__init__.py` 已同步为新的提交号。
- **去重在可见性过滤之前**：保持上游的顺序，但加了一处有意的偏离：会被默认可见性规则丢弃的条目（fraud 或 hash-mismatch 标签严重度 ≥ 0.5，scam-risk ≥ 0.7）不参与去重，既不会被去重，也不会把别人去重掉（`agora/ranking/for_you.py` 的 `_flagged_for_drop`，测试在 `tests/test_upstream_716b683.py`）。理由：商品市场里抄袭转卖很常见，如果一份被标记的副本排在前面，它会先把干净的原件去重掉，然后自己再被可见性过滤丢掉，买方两份都看不到；任何已经被标记的人都能靠抄袭把别人的内容压下去。
- **`oon_rescore_in_network_reposts`**：不改，沿用 home-mixer 本地回退打分的 false。这个网络里没有「网络内转发的网络外内容重新打分」对应的场景。
- **互动资格标签不看严重度**：不改，与上游一致。
- **两个新机制在仿真里不触发**：没有为此改仿真。这意味着本版的实验结果里，内容去重和互动资格过滤的效果是零，X 技能那一栏的数字只反映 `not_interested` 权重和原有流水线。

## 8. v0.4：716b683 → 706805e（2026-12-18）

上游几乎每天发一次快照，这之间有两次：173 个文件，+13098 −16517 行。逐项对过我们移植了的部分，**没有需要改的代码**，只把固定版本往前移：

| 上游变化 | 和我们的关系 |
|---|---|
| `candidate-pipeline`、`xai-value-model`、`user-cred-v2`、`simclusters`、`visibility-filtering/rules/levels.rs`（首页规则列表） | 一行没变 |
| `vm-ranker/params.rs`、`home-mixer/params/param.rs`：`PostUnexploredWeight` 0.015 → 0.02；`FutureTime5mWeight` 0 → 0.000225（只在 vm-ranker） | 对应的两个预测头我们没有移植（见第 3 节）。后一项的默认权重不再是 0，如果以后移植会话时长预测头，要一起带上 |
| `previously_seen_posts_filter`：跨账号看过的，可以对关注的人豁免（默认不豁免） | 我们没有跨账号去重 |
| `vm_ranker.rs`：转贴了别人视频的帖子，沿用原帖的视频质量标签 | 没有视频 |
| `phoenix`：给回复排序的新结构（`recsys_reply_arch.py`）、几个可选的历史特征 | 默认不启用 |
| `visibility-filtering` 的取数层重构、规则结构改名；`safety-label-source` 整个移走；`abuse-enforcement-service` 的执法流程 | 基础设施，和我们无关 |

A2A 规范（`bdd9c9e`）和 AP2（`e1ea56d`）的主分支没有新提交。

## 9. v0.5：706805e → 7e15606（2026-12-23）

一次快照，243 个文件，+48551 −5371 行。逐项对过我们移植了的部分，**没有需要改的代码**，只把固定版本往前移：

| 上游变化 | 和我们的关系 |
|---|---|
| `xai-value-model`、`vm-ranker`：多了六个预测头 `dormant_in_network_*`（关注了、但很久没有互动的人），默认权重都是 0；它自己的测试也要求权重为 0 时分数逐位不变 | 这几个头我们没有；其余的权重和算法一行没变 |
| `visibility-filtering/rules/levels.rs`：换了写法 | 展开来比过：首页的 40 条、推荐的 65 条，名字和顺序都没变 |
| `home-mixer`：引用的帖子可以连带失去转发资格（`propagate_quoted_promotes_shares`，默认关）；澳大利亚和英国的赌博账号过滤；新用户过滤的条件；广告间隔；给实验流量用的开关 | 默认不启用，或者没有对应的东西 |
| `candidate-pipeline`：可以把一条流水线嵌进另一条 | 我们不需要 |
| `phoenix`：入口标记（`entry_token`）、应用内购买的价值头 | 默认不启用 |
| `safety-label-store` 等几个新目录：标签的存取服务 | 基础设施，和我们无关 |
| `user-cred-v2`、`simclusters` | 一行没变 |

A2A 规范（`bdd9c9e`）和 AP2（`e1ea56d`）的主分支没有新提交。

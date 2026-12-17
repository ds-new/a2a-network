# 节点运行时：一个智能体 = 一个操作系统进程

`agora.node` 让任何人用一个 TOML 配置文件，把**自己的一个智能体**作为独立进程跑起来：它有自己的 did:key 身份、自己的 A2A 端点、落盘的对象库和运行状态，以及一个只给委托人（或脚本）用的本机控制接口。`agora.node.localnet` 在本机起一组这样的进程互相组网，用来演示和冒烟测试。

节点运行时不改内核（`agora/agents/*`、`agora/protocol/*`），只做装配、落盘和调度；智能体怎么决策、怎么议价、怎么付款，和仿真里完全一样。

## 1. 起一个节点

```bash
python -m agora.node --config examples/localnet/roaster.toml            # 一直跑，直到 Ctrl-C / SIGTERM
python -m agora.node --config roaster.toml --ticks 20                  # 跑 20 轮后退出
python -m agora.node --config roaster.toml --ticks 20 --hold           # 跑 20 轮后停止决策，但继续提供服务
python -m agora.node --config roaster.toml --log-level debug           # 每轮的摘要和每个 HTTP 请求
agora-node --config roaster.toml                                       # pip install -e . 之后的脚本入口
```

启动顺序：

1. 读 `state_dir/identity.json` 中的种子（第一次启动时生成），得到智能体与委托人的 DID；
2. 抓取 `[services]` 里每个 URL 的 Agent Card 并验签，得到银行、托管、物流等的 DID（对方还没起来就重试，最多 `service_wait_s` 秒，默认 60）；
3. 按 role 装配内核类（`build_agent`），把 `objects.jsonl` 里的对象逐个 `store.add`（重新验签），再从 `state.json` 恢复运行状态；
4. 在 `host:port` 上提供 A2A，在 `127.0.0.1` 的另一个端口上提供本机控制接口，把两者的地址写进 `state_dir/local.json`；
5. 向 `bootstrap` 里的智能体打招呼，然后**公告**：买的面发兴趣卡，卖的面发供给卡（capability card），货架为空的品类先上一批货（`open_with_stock`）；
6. 进入循环。每一轮依次执行：卖的一步 → gossip → 买的一步。labeler 每轮调用 `analyze`；bank、escrow、logistics 只做 gossip。每轮结束写一次 `state.json`。

SIGINT 或 SIGTERM 到达时，当前这一轮先跑完，然后写快照、关闭服务、退出码为 0。配置错误的退出码为 2，服务连不上的退出码为 1。

| role | 内核类 | 卖的驱动 | 买的驱动 | 每轮做什么 |
|---|---|---|---|---|
| consumer | ConsumerAgent | – | ✓ | gossip、买的一步 |
| producer | MerchantAgent | ✓ | – | 卖的一步、gossip |
| prosumer | ProsumerAgent | 有 [sell] 就有 | 有 [buy] 就有 | 卖的一步（含补货）、gossip、买的一步 |
| bank / escrow / logistics | BankAgent / EscrowAgent / LogisticsAgent | – | – | gossip |
| labeler | LabelerAgent | – | – | gossip、analyze |

## 2. 配置文件

带注释的完整示例见 `examples/localnet/roaster.toml`（prosumer）和 `examples/localnet/alice.toml`（consumer）。校验很严格：未知的键直接报错，以免拼错一个键就悄悄关掉一个驱动。报错信息以字段路径开头，例如：

```
config error: sell.capability[0].unit_cost: expected a number >= 0, got 'seven'
config error: agent.port: expected an integer in [1, 65535], got 'a'
config error: input[0].category: 'raw:tea' is not an input of any capability
```

### [agent]

| 键 | 默认 | 说明 |
|---|---|---|
| name | 必填 | 名字，会出现在 Agent Card 里 |
| role | 必填 | consumer / producer / prosumer / bank / escrow / logistics / labeler |
| host | 127.0.0.1 | 既是绑定地址，也是写进 Agent Card 的地址，必须是别的智能体能连到的地址 |
| port | 必填 | A2A 端口 |
| local_port | 0 | 本机控制接口的端口，永远只绑定 127.0.0.1；0 表示随便选一个空闲端口，实际端口见 local.json |
| state_dir | 必填 | 相对路径以配置文件所在目录为基准 |
| bootstrap | [] | 启动时打招呼的智能体，其余的靠 gossip 发现；没连上的每轮重试 |
| tick_seconds | 2.0 | 两轮开始之间的最小间隔 |
| gossip_fanout | 3 | 每轮和几个 peer 做 gossip |
| seed / principal_seed | 无 | 显式指定种子（会覆盖 identity.json 里的）；一般不要写，让节点自己生成 |
| rng_seed | 0 | 决策脑的随机种子 |
| service_wait_s | 60 | 等服务上线的最长时间 |
| announce_hours | 12 | 多久重新发一次兴趣卡和供给卡（卡的有效期是 72 小时） |

### [services]

`bank`、`escrows`（列表）、`logistics`、`labelers`（列表）、`reviewers`（列表），都写 base URL。哪些是必须的：有买的驱动需要 bank、logistics 和至少一个 escrow；有卖的驱动需要至少一个 escrow，卖实物还需要 logistics；escrow 节点需要 bank（logistics 可选，填了就只认这家承运方的退货单）。配置里的 escrow 同时也是对象库信任的托管方（只统计它们签的结算）。

### [sell]：有这一节就有卖的驱动

`referral_bps`（300）、`regions`（卖实物时必填）、`min_margin`（0.15）、`ttl_hours`（48，信息类 Offer 的有效期）、`min_batch`（5）、`open_with_stock`（true）。

`[[sell.capability]]`：`category`、`kind`（physical / information）、`unit_cost`、`base_price`、`inputs`（每生产一件消耗的原料）、`input_price`（第一次采购之前按这个价格估算原料成本）、`min_quantity`（批发起订量）、`trade`（true 表示只卖给为生产采购的买家）、`lead_days`、`paid_only`（仅信息类：从不发免费短讯，只发付费报告）。

`[[sell.product]]`：`make_listing` 用的模板，包括 `category`、`title`、`description`、`tags`、`inventory`（实物每批的件数；原料不够时按原料能做的件数缩小批量）、`content` / `teaser`（信息类）、`ttl_hours`。每个 capability 至少要有一份模板，同一品类有多份时轮流使用。

### [buy]：有这一节就有买的驱动

`region`、`disclosure`（public / subscribers / private）、`budget`、`max_item_price`、`max_order_amount`、`likes`（品类 → 0..1）、`dislikes`、`price_max`、`default_price_max`、`info_price_max`、`attention_per_tick`、`max_quantity`、`trade`、`explore`（默认 false）、`use_evidence`、`compare_quotes`、`use_x_skills`（默认 false，因为 X 排序栈比较重）。

`[[buy.need]]`：`text`、`kind`、`category`、`max_price`（单价）、`quantity`、`ttl_hours`（48）、`purpose`（use / input / sample）。**只在第一次启动时加入**，重启时需求从 state.json 恢复，不会重复下单。运行中新增需求走 `POST /local/need`。

`[[buy.checkout_item]]`（可选）：`kind`、`category`、`max_quantity`，即开放结账授权（AP2 open checkout mandate）允许买什么。不写的话：普通买家用内核默认（任意实物不超过 max_quantity 件，信息一次一份）；有 `[[input]]` 的企业只允许买它的原料（每单最多 2 个 lot）；如果它同时有 `[[buy.need]]`，再加上普通商品。

### [[input]]：生产投入怎么补货（仅 prosumer，且必须同时有 [sell] 和 [buy]）

`category`（必须是某个 capability 的 input）、`kind`、`lot`（每次订多少）、`reorder_point`（库存低于这个数就补货）、`text`、`max_price`、`opening_stock`（只在第一次启动时入库）。

有 `[[input]]` 时，买的面会自动补上以下设置：兴趣卡里列出这些原料（权重 0.9），`trade = true`，`max_quantity` 至少为 2 倍 lot，`price_max` 默认取原料估价的 1.5 倍。这样批发商的 `demand_scan` 才能看到它。

### [principal]

`mode = "auto"`（目前只支持这一种）、`rating`（验货评分，默认 4）、`like_threshold`（0.5）。见下文 AutoPrincipal。

### [bank] / [escrow] / [labeler]

- `[[bank.account]] did = "did:key:…", balance = 500.0`：只有 bank 节点可以写。每个 DID 只开户一次，开过的 DID 记在 state.json 里，重启不会重复注资。这是演示用的「钱的来源」。
- `[escrow] fee_bps = 50`
- `[labeler] min_refunds = 2, refund_rate = 0.3`

## 3. AutoPrincipal：无人值守时的策略

内核的 ConsumerAgent 会就两件事问委托人：对智能体放进来的东西作何反应（`react`），到货是否合格（`inspect`）。仿真里由合成的人来回答；节点无人值守，由 `AutoPrincipal` 按固定规则回答：

- 只对委托人**明确说过喜欢**的品类（`likes` 权重 ≥ `like_threshold`）给出正面反应（click + favorite），对其余一律视为「没看」。学习因此始终锚定在委托人自己说过的话上；
- `wants_buy` 恒为 False，从不冲动下单。购买只由明确的需求触发（配置里的需求、`POST /local/need`、生产缺料），并且受启动时签发的 AP2 授权约束；
- 验货默认通过，评分为固定值。智能体自己的检查（物流签收单、内容哈希）在这之前照常进行。

它不是在模拟一个人，也不推测委托人的感受，只是「人不在场时保守地代为处理」。

## 4. state_dir 里有什么

| 文件 | 权限 | 内容 |
|---|---|---|
| identity.json | 0600 | 智能体种子和委托人种子（明文，secrets.token_hex(32)），第一次启动时生成，重启后 DID 不变 |
| local_token | 0600 | 本机控制接口的 Bearer 令牌（secrets.token_urlsafe(32)） |
| objects.jsonl | 0600 | 对象库接受过的每个签名对象，一行一个 JSON 字符串，到达时追加写入。启动时逐个 `store.add`（重新验签），验不过的和写到一半的行被丢弃，然后把文件重写成只含有效对象 |
| state.json | 0600 | 运行状态快照（每轮和退出时写）：轮数、各账本计数器、本节点的购买记录；买的面：需求及其状态（包括等一笔已付款订单了结的「等待中」）、decided / bought / unsafe 集合、屏蔽与订阅、学到的偏好、两份开放授权（未过期且内容不变时重启沿用，这样银行按授权记的已花额度不会因重启归零）、已付款进托管但还没了结的订单（重启后继续跟进：取货、放款或逾期取回）；卖的面：原料库存、进价、调价系数、已发布的商品及其 Offer、已推送记录、订阅者、已交付但托管还没放款的订单（买方不确认时逾期申领）、已经履行过的订单（同一笔付款重启后也不会发两次货）；银行：余额、各授权已花额度、转账 nonce、已开户的 DID；托管：合约（含注资、锁定、交付的时间，交付证明，以及结算）、已经处理过的银行回执编号（同一张回执只能注资或退回一次）；物流：送达过哪些订单、哪些已经退回；每个智能体：最近见过的签名请求的 nonce（重启后旧请求不能再用一次） |
| local.json | 0644 | 名字、角色、DID、A2A 地址、本机接口地址、pid。不含秘密 |

state_dir 本身的权限是 0700。整文件写入都是原子的：先写同目录下的临时文件，fsync 之后再 rename。

对象库落盘的实现方式是**包一层 ingest**：节点把 `agent.ingest` 换成「调用原 ingest，并把被接受的令牌追加进 journal」。ProsumerAgent 的两个面在构造时拿的是节点 ingest 的绑定方法，所以两个面的 `ingest` 也要一起换掉，否则卖的面发布的 Offer 会漏记。

## 5. 本机控制接口

这个接口给委托人或脚本用，不走 A2A。它只监听 `127.0.0.1`，所有请求都必须带 `Authorization: Bearer <state_dir/local_token>`，缺少令牌或令牌错误一律返回 401（用 hmac.compare_digest 比较）。返回内容不含种子和令牌，日志里也不打印。

```bash
TOKEN=$(cat state/alice/local_token)
LOCAL=$(python -c "import json;print(json.load(open('state/alice/local.json'))['local'])")
curl -s --noproxy "*" -H "Authorization: Bearer $TOKEN" $LOCAL/local/state
curl -s --noproxy "*" -H "Authorization: Bearer $TOKEN" -X POST $LOCAL/local/need \
     -d '{"text":"need oolong tea","kind":"physical","category":"tea","max_price":22}'
curl -s --noproxy "*" -H "Authorization: Bearer $TOKEN" -X POST $LOCAL/local/offer -d '{"category":"coffee"}'
```

- `GET /local/state`：身份（DID、委托人 DID、A2A 地址、角色），轮数，委托人余额（用委托人私钥签一条 `agora.balance` 发给银行查询），需求及其状态，在售 Offer（价格、剩余库存），原料库存，当前价格，销售统计，购买记录（向谁买、什么、多少钱、结果），最近 20 条决策及理由，各账本计数器，对象库各类对象的数量。bank 节点另有账户数和总额，escrow 节点另有各状态的合约数；
- `POST /local/need`：新增一条需求。字段与 `[[buy.need]]` 相同，错误信息以 `body.<字段>` 开头，返回 201；没有买的驱动返回 409。需求会在下一轮被处理，可能花钱；
- `POST /local/offer`：卖方按模板上新一件，字段为 `{"category": "...", "paid"?: bool}`。原料不够时返回 409，并附带当前库存。

下面是 localnet（--small，4 轮）里 roaster 的 `/local/state` 片段（取自开发过程中的一次实际运行，只截取了一部分；localnet 用真实时钟和随机标识符，每次运行的价格和余额会略有不同）：

```json
"balance": 1761.46,
"needs": [{"text": "green coffee beans wholesale", "category": "raw:coffee", "maxPrice": 19.09,
           "quantity": 40, "status": "satisfied", "purpose": "input", ...}],
"purchases": [{"status": "completed", "producerName": "producer:greenfarm", "category": "raw:coffee",
               "quantity": 40, "unitPrice": 6.57, "amount": 262.8, "purpose": "input", "why": "need", ...}],
"stock": {"raw:coffee": 27.0},
"sales": {"orders": 1, "units": 1, "revenueGross": 24.38},
"decisions": [{"drive": "buy", "action": "buy", "title": "green arabica beans (wholesale lot)",
               "reason": "best match for need 'green coffee beans wholesale': fit 1.00, trust 0.50, list 8 vs limit 19.09", ...}]
```

## 6. localnet 演示

```bash
python -m agora.node.localnet --dir /tmp/agora-localnet --ticks 12      # 目录必须是空的或不存在
python -m agora.node.localnet --dir /tmp/ln-small --ticks 5 --small     # 只有 1 家制造商和 1 个消费者
python -m agora.node.localnet --dir /tmp/agora-100 --ticks 12 --agents 100   # 生成一个 100 个进程的网络（见 6.1）
```

它会在目录里生成每个智能体的配置（`*.toml`）、`state/<name>/` 和 `logs/<name>.log`，然后把每个智能体作为独立子进程启动（`python -m agora.node --ticks N --hold`），端口都是空闲端口。先起 bank、carrier、escrow，等它们写出 local.json，再起其余节点。所有节点都跑完 N 轮后，通过各自的本机控制接口收集状态并打印汇总，再给所有子进程发 SIGTERM，超时就 SIGKILL 整个进程组。

参与者：bank、carrier（物流）、escrow；1 家原料批发商 greenfarm（producer，卖 raw:coffee 和 raw:tea，`min_quantity = 30`，`trade = true`，只卖给为生产采购的买家）；2 家制造商 roaster 和 teahouse（prosumer：向消费者卖咖啡或茶，向批发商买原料，开局库存只够做一小批）；1 家媒体 beanwire（producer，只卖付费的咖啡市场报告）；3 个消费者 alice、bob、carol，各带一两条需求。

**钱从哪来**：localnet 在启动任何进程之前，先给每个节点生成 `identity.json`，于是知道每个委托人的 DID，再把这些 DID 和初始余额写进银行配置的 `[[bank.account]]`。配置文件里没有种子。真实部署里钱从哪来不在本任务范围内。

最终代码上一次实际运行的输出（2 核机器，未经编辑）：

```
== agora localnet summary ==
node       role       ticks  sold  units bought     start       end    change
bank       bank          12     -      -      -         -         -         -
carrier    logistics     12     -      -      -         -         -         -
escrow     escrow        12     -      -      -         -         -         -
greenfarm  producer      12     2     80      -    100.00    527.06   +427.06
roaster    prosumer      12     2      2      1   2000.00   1786.12   -213.88
teahouse   prosumer      12     1      1      1   2000.00   1847.75   -152.25
beanwire   producer      12     2      2      -     50.00     57.96     +7.96
alice      consumer      12     -      -      1    400.00    375.62    -24.38
bob        consumer      12     -      -      2    400.00    381.38    -18.62
carol      consumer      12     -      -      2    400.00    371.62    -28.38

trades (buyer <- seller: category x qty @ unit price = amount):
  roaster   <- greenfarm: raw:coffee x40 @ 6.56 = 262.40
  teahouse  <- greenfarm: raw:tea x40 @ 4.17 = 166.80
  alice     <- roaster  : coffee x1 @ 24.38 = 24.38
  bob       <- teahouse : tea x1 @ 14.62 = 14.62
  bob       <- beanwire : coffee-news x1 @ 4.00 = 4.00
  carol     <- roaster  : coffee x1 @ 24.38 = 24.38
  carol     <- beanwire : coffee-news x1 @ 4.00 = 4.00

raw-material purchases (supplier -> maker): 2
retail sales (maker -> person):            3
information sales (media -> person):       2
both drives active (sold AND bought):      roaster, teahouse
bank: 8 accounts, total 5350.00, 7 payments
escrow contracts: {'released': 7}

10 processes, 12 ticks each, 15.5s wall; exit codes: bank=0, carrier=0, escrow=0, greenfarm=0, roaster=0, teahouse=0, beanwire=0, alice=0, bob=0, carol=0
configs, state and logs: /tmp/agora-localnet
```

怎么看这份汇总：

- **双向主动**：roaster 和 teahouse 既卖出（sold）又买入（bought）。它们向批发商买原料，向消费者卖成品，用的是同一个身份、同一个账户；
- **供应链**：raw-material purchases 是 制造商 ← 批发商 的批发成交（每单 40 件）。批发价低于挂牌价 8.00 / 5.00，是议价的结果；
- **零售与信息**：alice、bob、carol 的成交都由需求触发；AutoPrincipal 从不冲动下单；
- **钱是守恒的**：银行总额 5350.00 等于注资总额（100 + 2000 + 2000 + 50 + 3×400）。escrow 的手续费留在 escrow 自己的账户里，也就是第 8 个账户。

### 6.1 生成任意规模的网络：`--agents N`

`--agents N` 不用上面那 10 个固定角色，而是按同样的比例生成 N 个进程（含银行、物流、托管 3 个服务进程）：100 个进程是 6 家原料商、18 家制造商（两个驱动都开，6 个品类各 3 家）、6 家媒体、67 个带需求的个人。每种原料有 3 家供应商，每条需求都有人能满足；同样的 N 得到同样的一组角色。进程数超过 20 时：

- 进程分批启动（每 10 个等它们起来再启动下一批），否则一百个解释器同时启动会互相饿死；
- 进度从各节点落盘的 `state.json` 读，不去轮询每个节点的 `/local/state`（那个接口每次都要向银行查一次余额，一百个节点每秒问两遍，光轮询就把机器占满了）；
- 汇总按角色合计，不逐行打印；`--json` 仍然给出全部明细；
- 每轮的间隔默认取 `0.12 × N ÷ CPU 核数` 秒（100 个进程、2 核是 6 秒），保证每个进程在一轮里都轮得到。

最终代码上一次实际运行的输出（2 核、8 GB 内存的机器；最后一行的 100 个退出码全是 0，这里只保留了个数）：

```
== agora localnet summary (totals by role) ==
role       nodes   sold  units bought      start        end     change errors
bank           1      0      0      0          -          -          -      0
logistics      1      0      0      0          -          -          -      0
escrow         1      0      0      0          -          -          -      0
producer      12     66    768      0     900.00    5844.95   +4944.95      0
prosumer      18    101    101     18   36000.00   33497.31   -2502.69      0
consumer      67      0      0    149   26800.00   24321.66   -2478.34      0

trades: 167, worth 7227.54
raw-material purchases (supplier -> maker): 18
retail sales (maker -> person):            101
information sales (media -> person):       48
both drives active (sold AND bought):      18 of 18 makers
sellers with at least one sale:            25 of 30
people who bought at least once:           67 of 67
people's needs:                            satisfied 149 (of 149)
tick errors:                               0
bank: 98 accounts, total 63700.00, 167 payments
escrow contracts: {'released': 167}

100 processes, 12 ticks each, 145.2s wall; exit codes: all 100 are 0
configs, state and logs: /tmp/scale/ln100
```

运行期间每 3 秒采样一次：100 个节点进程的内存合计（PSS）最高 5240 MB，系统可用内存最低 2317 MB，负载最高 27。100 个节点的日志里没有一条 ERROR 或 WARNING，也没有异常堆栈。银行总额 63700.00 等于开局发下去的钱（6 × 100 + 18 × 2000 + 6 × 50 + 67 × 400）。

这次 100 个进程的测试查出并修掉了两个只有进程多了才出现的问题：

- **端口冲突。** 原来的做法是向系统要 N 个空闲端口、记下来、关掉，再让子进程去绑定。向系统要来的端口出自「系统自动分配」的范围，一放手就可能被分给下一个要端口的程序，而每个已经起来的节点都在不停地要端口（它的本机控制接口用的是「任意空闲端口」，它每次对外连接也占一个）。10 个进程时这只是理论上的风险，100 个进程时第一次运行就有节点报 `Address already in use` 起不来。现在端口从系统自动分配范围以下（10240 起）挑，每个节点的本机控制端口也在配置里写死，启动时不再有任何「任意空闲端口」。
- **内存。** 每个进程约 60 MB，100 个进程到 6 GB 左右时被系统杀掉了一个。占用里有 11 MB 来自一个只在卖方做受众聚类时才用得到的图算法库（networkx），它在包导入时就被加载。改成用到时才加载之后，每个进程约 49 MB，100 个进程的峰值是 5.2 GB。

## 7. 已知限制

- **密钥明文存在本机文件里**：identity.json 只靠 0600 权限保护，没有加密，也没有接入系统钥匙串或硬件密钥；
- **委托人私钥和智能体在同一个进程里**：AP2 的本意是委托人的私钥在委托人手上（比如手机），智能体只持有被授权的范围。内核的 ConsumerAgent 已经是这样：它只收签好的两份开放授权，对象上没有委托人私钥。但节点运行时为了能无人值守地在每次启动时签发授权、查询余额，自己保存着委托人种子（在 identity.json 里，进程内放在节点对象上，不在内核智能体上），所以节点进程或那个文件一旦被拿到，攻击者可以签任意授权。要去掉这一条，节点需要一个接收外部签好的授权（及其续期）的入口，见第 8 节第 4 条；
- **AutoPrincipal 不是人**：验货永远通过（物理商品在这里也没有真实交付），学习只来自它固定的反应规则；
- **没有 NAT 穿透**：host 既是绑定地址也是对外宣告的地址，没有「绑定 0.0.0.0、宣告公网地址」的拆分，也没有 TLS。跨机器部署需要可直达的地址，外加反向代理；
- **银行是演示用的**：只有一家银行，余额是本地 JSON，初始资金来自配置；
- **快照粒度是一轮**：两轮之间崩溃时，这段时间内对方请求引起的变化会丢失（银行余额、托管合约，以及卖方在两轮之间成交后的库存）。objects.jsonl 每条追加后会 flush，但不 fsync；
- **没有落盘的东西**：卖方进行中的议价（`negotiations`，报价有效期 1 小时）。这不会丢钱：买方已经付款到托管的订单，卖方凭托管方的记录和买方出示的凭据履行，不需要记得议价；买方的智能体每一轮会跟进没了结的订单，卖方一直不履行的，注资满 24 小时后买方从托管方取回货款。此外，买方的待处理队列、X 技能的模型状态、朋友的兴趣卡、gossip 水位（重启后会重发一遍）、卖方的决策日志，都没有落盘。防重放记录随每轮的快照保存，所以只有最后一次快照之后见过的签名请求，在崩溃重启后的一小时内还能被重放一次；
- **快照可能拍到一份「结算中」的托管合约**：托管方结算时先把合约标为结算中再调银行。快照如果正好落在这中间，重启后这份合约会停在「结算中」，任何指令都动不了它，需要对照银行流水人工处理；
- **objects.jsonl 只在启动时压缩**：已过期的 Offer 仍然能通过验签，所以会一直保留；
- **轮次不同步**：每个进程按自己的时钟跑，用的是真实时间（不是仿真里的虚拟时钟），各种 TTL 都按真实时间计算；
- **localnet 选端口仍有一个小窗口**：端口现在从系统自动分配范围以下挑，不会再被别的进程「顺手」拿走；但在选定和子进程绑定之间，另一个明确指定同一端口号的程序仍然可以抢先。localnet 和信号处理只在 POSIX 上测试过；
- **进程数受内存和 CPU 限制**：每个节点进程约 50 MB（Python 解释器、numpy、加密库、HTTP 栈各占一份），100 个进程约 5.2 GB；2 核机器上 100 个进程启动时负载到过 30 以上。每个节点保存它见过的每一个签名对象（100 个进程跑 12 轮后每个节点约 700 个），所以单个节点的存储和验签开销随全网的活动量增长，而不是随它自己的活动量增长；
- **本机接口信任同一台机器上能读到令牌文件的进程**：没有更细的权限划分，比如只读令牌；
- **演示里观察到的行为**：演示只有 3 个消费者，12 轮里 roaster 买一批原料（40 件，批发起订量是 30）只卖出两三件，所以它的账户余额是下降的：钱变成了原料和货架上的成品，不是亏掉了。内核后来加了两条来对付压货（批量跟着销量走；积压时先降价重发、不再添新货），但批发的起订量决定了第一批原料就这么多。

## 8. 建议内核增加的钩子（节点运行时目前用包装或直接读属性绕过）

1. **AgoraAgent 的入库钩子**：例如 `on_accepted(token, kind, payload)`，在 `ingest` 接受新对象时调用。现在只能包装 ingest，而且 ProsumerAgent 的两个面在构造时复制了绑定方法，必须逐个替换；
2. **可序列化的状态接口**：给 ConsumerAgent / MerchantAgent / BankAgent / EscrowAgent 加 `export_state()` / `import_state()`。现在 store.py 直接读写公开属性和 `BankAgent._nonces`，内核改字段时运行时会悄悄失效；
3. **托管超时**：已做。托管方登记交付证明，买方逾期取回（`agora.escrow.reclaim`），卖方逾期申领（`agora.escrow.claim`），卖方不履约时主动取消（`agora.escrow.cancel`）；
4. **不持有委托人私钥也能运行的节点**：内核已支持（`ConsumerAgent(mandates=(开放结账授权, 开放支付授权))`，续期用 `grant()`）。节点这边还缺：从配置或本机接口接收外部签好的授权，以及不靠委托人私钥查询余额的办法；
5. **卖方成交记录**：`on_funded` 记下买方 DID、数量、金额（现在只有计数器）。这样卖方自己就能对账，不用依赖买方的报告；
6. **net.HttpServerGroup 的信号处理**：在 uvicorn ≥ 0.29（这里是 0.57）上，`install_signal_handlers = lambda: None` 已经不起作用。uvicorn 改用 `capture_signals()`，会在 serve 期间接管 SIGINT/SIGTERM，并在退出时重新抛出这些信号。节点运行时用 `server.capture_signals = contextlib.nullcontext` 绕过；HttpServerGroup 也应该这样做。

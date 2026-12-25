# 节点运行时：一个智能体 = 一个操作系统进程

`agora.node` 让任何人用一个 TOML 配置文件，把**自己的一个智能体**作为独立进程跑起来：它有自己的 did:key 身份、自己的 A2A 端点、落盘的账本，以及一个只给委托人的本机网页。`agora.node.localnet` 在本机起一组这样的进程互相组网。

智能体怎么决策、议价、付款，和仿真里是同一份代码；节点只做装配、落盘、调度和守门。

## 1. 起一个节点

| 命令 | 做什么 |
|---|---|
| `python -m agora.node --config examples/localnet/roaster.toml` | 一直跑，直到 Ctrl-C / SIGTERM |
| `python -m agora.node --config roaster.toml --ticks 20` | 跑 20 轮后退出 |
| `python -m agora.node --config roaster.toml --ticks 20 --hold` | 跑 20 轮后停止决策，但继续提供服务 |
| `python -m agora.node --config mei.toml --page` | 打印委托人网页的地址（节点要在运行） |
| `python -m agora.node --config shop.toml --whoami` | 打印智能体和委托人的 DID（银行按后者开户） |
| `agora-node --config roaster.toml` | pip install -e . 之后的脚本入口 |

启动顺序：

1. 占住 `state_dir`：同一个目录同一时间只归一个进程。误启动第二次的那个报错退出，不碰账本；
2. 读 `identity.json` 里的种子（第一次启动时生成），得到智能体与委托人的 DID；
3. 抓取 `[services]` 里每个 URL 的 Agent Card 并验签（对方还没起来就重试，最多 `service_wait_s` 秒）；
4. 装配智能体，读回上次停下来时的样子：先读快照，再把快照之后写下的每一步补上（第 5 节）；
5. 开始提供服务，把地址写进 `local.json`；向 `bootstrap` 里的智能体打招呼，发兴趣卡、供给卡，货架为空的品类先上一批货；
6. 进入循环。每一轮：卖的一步 → gossip → 买的一步；labeler 读结算、发标签；银行、托管、物流把上次没办完的事办完。一轮里某一部分出错，其余照做；已付款的订单无论如何会跟进。

收到 SIGINT 或 SIGTERM，当前这一轮先跑完，写快照，退出码 0。配置错误退出码 2，服务连不上、目录被占退出码 1。

| role | 卖的驱动 | 买的驱动 |
|---|---|---|
| consumer | – | ✓ |
| producer | ✓ | – |
| prosumer | 有 `[sell]` 就有 | 有 `[buy]` 就有 |
| bank / escrow / logistics / labeler | – | – |

## 2. 你自己在里面：委托人的网页

`[principal] mode = "human"` 的节点不替人做决定，它替人守门和跑腿。最快的体验方式是一个有你在里面的本地网络：

```bash
python -m agora.node.localnet --dir /tmp/agora-me --with-me
```

它起 11 个进程：银行、物流、托管、一家批发商、两家制造商、一家媒体、三个别人的智能体，和你的。终端打印一个 `http://127.0.0.1:…/local/ui#…` 的地址，用浏览器打开（`#` 后面是钥匙，不要转发）；Ctrl-C 结束，并给出对账结果。页面有中英文，窄屏可用，上面有：

- **门里**：智能体放进来的东西，每件写明为什么（你的需求、你喜欢的品类、朋友转来的、新鲜的）、卖家的记录，以及它自己拿不准的提醒。你可以买（价格上限自己定）、「多来点」「不要」「转给朋友」「别再让他来」；
- **到货**：钱还在托管方手里，等你看过。「留下」就放款；「退回去」就找承运方退货，这几天卖家领不到钱，承运方收到退件，钱退给你。一直不表态，到页面写明的时间按没问题处理；离线太久、卖家已经可以领款的，页面会直说；
- **门外**：被挡掉的东西和理由，看得出它挡得对不对；
- **找东西**：写一条需求（可以写几天之内要到），智能体去找、议价、下单。能花的额度用完了，这条需求写着「先等着」，有钱了再找（求购自己的期限照走）；还剩一些，就在剩下的范围里接着找，找到了更贵的先留着；正是你要的、只比你说的贵一点的，拿给你看一次，写明卖家最低要多少，买不买由你。有大模型替你读的，读过才买；没有的，它把最像的拿来给你看，由你点头。写的就是品类的名字（品类是 `coffee`，写 `coffee`），哪种都行，它自己买；写的和东西的名字一个字符都不差的，它也自己买；
- **正在为你做**：付了款、还在做的东西，和哪天做好；
- **额度和对方在不在**：智能体还能花多少，用完了的话什么时候又有；哪家银行、托管方或承运方现在联系不上；
- **你在卖的**：订单、库存、给过几次只给某一个人的价；在做的那几件可以按「做好了」提前发，或者「做不了」退钱；开了货架的，还列着要为货架做什么、哪天之前做好，同样两个按钮。下面列着**有人在找、你这里还没有的**：你要是有，按「我有」，写上是什么、多少钱，它马上去告诉那个人；也可以随时上架一样新东西，不用改配置；
- **想认识的人**：见 `[buy.social]`；对方同意了才交换联系方式；
- 买过的（「和说的不一样」可以事后投诉，记进卖家的公开记录）、读物、它眼里你的口味（可以改）。

门里的东西如果是**只给你的价**，页面会写明别人要付多少。

`mode = "auto"` 时由固定规则回答：只对委托人明确说过喜欢的品类给正面反应，从不冲动下单，到货按合格处理。它不是在模拟一个人，只是没人时保守地代为处理。

## 3. 配置文件

带注释的例子：`examples/localnet/roaster.toml`（又买又卖）、`alice.toml`（自动的买家）、`mei.toml`（真人，含交友和大模型），`examples/public/shop.toml`（公网上的店）。未知的键直接报错，以免拼错一个键就悄悄关掉一个功能；报错以字段路径开头：

```
config error: sell.capability[0].unit_cost: expected a number >= 0, got 'seven'
config error: input[0].category: 'raw:tea' is not an input of any capability
```

**[agent]**

| 键 | 默认 | 说明 |
|---|---|---|
| name, role, port, state_dir | 必填 | `state_dir` 的相对路径以配置文件所在目录为基准 |
| host | 127.0.0.1 | 绑定的地址。绑定 `0.0.0.0` 时必须写 `public_url` |
| public_url | 无 | 别人用什么地址找到这个节点：证书上的名字，或者反向代理的地址 |
| allow_plain_http | false | 在别人连得到的地址上不加密地提供服务，要明说 |
| local_port | 0 | 本机网页和接口的端口，只绑定 127.0.0.1；0 是随便选一个 |
| bootstrap | [] | 启动时打招呼的智能体，其余靠 gossip 发现 |
| tick_seconds | 2.0 | 两轮开始之间的最小间隔。真人用 30 秒就够 |
| gossip_fanout | 3 | 每次和几个对端比对手里的东西 |
| gossip_seconds | 0 | 两次比对之间的最小间隔，0 是每轮都比。每次都要用一张筛子互相报一遍手里有什么，每个对象不到两个字符：1000 个智能体的网络里，一个来回约 10 KB（v0.4 约 100 KB）。放到公网上用 300 就够；v0.4 的仿真里最慢的一档是 8 小时一次，也没有测出坏处 |
| announce_hours | 12 | 多久重新发一次兴趣卡和供给卡 |
| seed, principal_seed | 无 | 一般不要写，让节点自己生成 |

**[tls]**：`cert`、`key`（PEM，相对配置文件），`ca`（私有网络自己的 CA）。

**[limits]**：一个来源能要多少，本机除外。`body_kb`（1024）、`response_kb`（16384，别人回答的上限）、`answer_seconds`（60，一个回答整个到齐的期限：一次挤一个字节的，不等）、`requests_per_minute`（600）、`burst`（120）、`concurrent`（200）、`connections_per_address`（24）、`peers_per_host`（4）、`trust_forwarded_for`（在反向代理后面才开）、`private_peers`（见第 6 节）。

**[services]**：`bank`、`escrows`、`logistics`、`labelers`、`reviewers`，都写 URL。买的驱动要 bank、logistics、至少一个 escrow；卖实物要 escrow 和 logistics；escrow 要 bank，要接实物的单还必须写 logistics：它只认写在这里的承运方，没写就只接信息商品。logistics 写上 escrows，就只给钱在这些托管方手里的单发货，并自己去登记交付。

`bank` 和 `logistics` 写一个地址，或者像 `escrows` 那样写一串（v0.8）：一家停了就用下一家，启动时有的不在也能起来：第一次启动，每一种至少要有一家在；以前见过的，全都不在也行。托管方在哪家银行开户、认哪几家承运方，节点启动时问它；没说清楚的，不经过它付钱，每小时再问一次。

```toml
[services]
bank = ["https://bank-a.example", "https://bank-b.example"]
escrows = ["https://escrow-a.example", "https://escrow-b.example"]      # 头一个是你更想用的
logistics = ["https://carrier-a.example", "https://carrier-b.example"]
```

一个托管方只在一家银行开户（它自己会说是哪一家），所以有几家银行就至少要有几个托管方，每家银行背后一个。**额度在几家银行之间均分**：写两家，`budget = 400` 就是每家每 30 天最多付 200，一家停着的时候只剩一半可以花。这样做是因为每家银行只看得见自己付出去的钱，各写 400 就等于总共允许 800。

**[sell]**：`referral_bps`（300）、`regions`、`min_margin`（0.15）、`ttl_hours`（48）、`min_batch`（5）、`open_with_stock`（true）、`ship_days`（3，路上要几天，每份实物报价都写）、`shows`（3）和 `shelf`（false）：见下面的「先摆样子，再接单」。只是偶尔有东西要卖的人（`mode = "human"`）可以只写品类，不写 `[[sell.product]]`：智能体不自己做货，只卖你在网页上自己上架的。`[[sell.capability]]`：`category`、`kind`、`unit_cost`、`base_price`、`inputs`、`input_price`、`min_quantity`、`trade`、`lead_days`（接单之后做几天，默认 3）、`one_off`（单独做一件比成批做多花多少，默认 0，v0.8）、`paid_only`、`advises`。`[[sell.product]]`：上架用的模板：`category`、`title`、`description`、`tags`、`inventory`、`content` / `teaser`、`ttl_hours`。每个 capability 至少一份（或者至少一条下面的 `[[sell.line]]`）。

`[[sell.line]]`（v0.6）：**按需定制**。写清你能做的一类东西和几组选项，每组挑一个就是一件货：

```toml
[[sell.line]]
category = "apparel"
makes = "a winter jacket"                       # 这是什么
choices = [["size M", "size L", "size XL"],     # 一组选项：每组里挑一个
           ["with a hood", "stand-up collar, no hood"],
           ["black", "signal orange"]]
inventory = 6                                   # 一条求购最多报几件（实物；v0.7 起不再是「先做几件」）
```

别人广播的求购，你货架上没有一样是它要的，模型就去读这条求购，从这些选项里说出该做哪一条线、每组选哪一个；有一组说不出来，或者它说「这里做不了」，就不做。然后上门答复那条求购，报价里写明每一个选项和要几天做好。要有 `[model]`（不能是 `looks_on`）；每个品类每天最多 6 条这样的报价，谁来问都算在内。只写 `[[sell.line]]`、不写 `[[sell.product]]` 也可以：货架上什么都不摆，全部接单再做。

**v0.7：先报价，付款之后再做。** v0.6 是模型一读懂就把货做出来——没人下单也做了，原料也花了。独立验收（`docs/reports/v0.6-verification-13a.md`）算出这样一天能被一个陌生人骗出 120 件货。现在：读懂了只是挂出一份报价（件数就是对方要的件数，能力里的 `lead_days` 写进报价，第三方托管就多等这几天再许可退款），**货是在钱进托管之后才做的**（`order_taken`）——所以请求撤了、过期了、或者被别人先买走，你一分钱都没花。被别人先买走时，原来问的那个人会重新得到一份报价。要做的东西在网页的「卖出」里：每一个选项、给谁做的、付没付钱（`mode = "human"` 的话，这就是你要动手做、要寄出去的清单；仿真里由物流智能体代送）。

**v0.8：先摆样子，再接单，付款之后再做。** 只有 `[[sell.line]]` 的店，以前货架上什么都没有，只在名片上说一句「能做」；看不到东西，也就没有人来逛。现在每个品类至少有 `shows` 样东西看得见：架上有几样算几样，不够的用「可以做」的例子补足（先挂最近有人问过的），没人下单就一分钱不花。你亲手挂上去的东西不算在内，也不占位置。`shelf = true` 才备现货，给等不及的人和随便看看的人：架上少于一周里卖得掉的数（最少三件）时补一批，一批 `min_batch` 件，**是同一款，尺码颜色各不相同**，最近被订过的先做，再是有人要得急而来不及做的。求购和询问只影响下一批做什么，不影响做几件：问一句不花钱；一个人订三十件，也不会让它再备三十件；拿走了还能退的先不算卖掉，把架子搬空再全退回来的人最多让你多做一批。原料不够做满一批就不为货架做（缺什么会去订）；想少量也做，把 `min_batch` 调小。

从配置里拿掉一款（或者一个选项），重启之后就不再挂「可以做」；架上已经有的卖完为止，订出去的照做。

**为货架做的，也要你动手。** 智能体决定做什么，写在网页「在卖的」下面的「要为货架做的」清单里，从这时起算 `lead_days` 天。做好了按「做好了，上架」，它才挂出去卖；做不了按「做不了」，原料放回去，这一样一个月内不再拿出来卖；别人已经订了同样东西的，网页会说还有几单，要分别按。到了日子什么都没按，节点当做好了。页面上的「再做一批」是你自己的决定：不管架上有多少，也不管 `shelf` 开没开，照样起一批。

付了款到做好之间，订单在网页的「卖出」里写着「在做」和哪天做好。提前做好了，按「做好了」（`POST /local/ready`），马上发货；发现做不了，按「做不了」（`POST /local/cannot`），托管方马上把钱退给买家，同样的东西（同一条线、同样的选项）一个月内不再摆出来，也不答应别人；永远做不了的，把它从 `[[sell.line]]` 的选项里去掉。日子从买家付款那天算起，不是从节点听说那天：停机太久、剩下的时间不够做，节点直接退钱。**到了日子什么都没按，节点就当做好了去发货**，所以做不完一定要说。

信息类的线（`parts` / `program`，v0.7）：见下。
`[[sell.line]]` 的文字怎么来（v0.7，只对 `kind = "information"`）：两选一。

```toml
[[sell.line]]
category = "travel"
makes = "a travel guide"
choices = [["Kyoto", "Sapporo"], ["for December to February", "for June to August"], ["with children under ten", "bars and night life"]]
parts = [["kyoto.md", "sapporo.md"],            # 每个选项对应你自己的一段文字，按组拼起来
         ["winter.md", "summer.md"],
         ["kids.md", "nightlife.md"]]           # 某个选项不加文字就写 ""
# program = ["python3", "write.py"]             # 或者：你自己的程序来写（二选一，不能都写）
# seconds = 60                                  # 它最多跑多久（默认 60）
# env = ["MY_TABLE"]                            # 它能看见哪几个环境变量（默认一个都没有，API key 也没有）
```

`parts` 的文件每次现读（你改了下一份就是新的；某个文件没了就这一份不做）。`program`：选项以一行 JSON 从标准输入给它（`{"category","makes","choices","picked"}`，**不含**对方写的求购原文），它把成品写到标准输出；超时连同它启动的子进程一起杀掉，退出码不是 0、输出为空、不是 UTF-8、超过 60000 字符都算没做出来，日志里写明原因。文字做好之后和实物一样：挂报价、对方买了才给内容。两个人要的是同一份（同一条线、同一组选项），只写一次，两边都用这一份。

**[buy]**：`region`、`disclosure`（public / subscribers / private）、`budget`（每 30 天的上限）、`max_item_price`、`max_order_amount`、`likes`、`dislikes`、`price_max`、`default_price_max`、`info_price_max`、`attention_per_tick`、`attention_per_day`（真人默认 12）、`exact_words`、`max_quantity`（同一样东西一次最多买几件，默认 2；写在授权里，要得更多的需求当场拒绝）、`max_lead_days`（接单之后才做的东西，你最多愿意等几天，默认 14，最大 30：超过的不看也不买，因为你的钱要在托管方那里多等这些天）、`waiting_costs`（0.02，等一天，东西对你少值百分之几：一样好的两份里挑先到的，不影响你说的上限，v0.8）、`trial_hours`（60，最大 71，v0.8：从没在这家留下过东西的，货到了看着没问题，钱也先在托管方那里留这么久；这期间发现不对，照样退回去、钱照样回来。留下过、也过了这段时间的，以后到货就付，一单（连同刚到手还没过这段时间的）不超过留下的那些总价的两倍；更贵的还是先留着。从 v0.7 升级上来的，按最近九十天的结算记录算。做生意进原料的不留。`mode = "human"` 时本来就等你说收下，用的是 `confirm_within_hours`）、`trade`、`browse`（注意力有空时，自己去找你可能喜欢的；个人默认开，做生意的默认关。个人关掉它，兴趣卡上会写明，卖家就把公开的东西也送上门来，由它挡一道再给你看）、`explore`（偶尔看点你没提过的）、`use_evidence`、`compare_quotes`、`use_x_skills`。`[[buy.need]]`：`text`、`kind`、`category`、`max_price`、`quantity`、`ttl_hours`、`purpose`、`within_days`（实物：几天之内要到，来不及的不买，v0.8），只在第一次启动时加入。`[[buy.checkout_item]]`：授权允许买什么，不写就按上面的设置推出来。

**[buy.social]**：写了才交友，不写就谁也不找、谁也不答。`adult = true`（必须）、`seeking`（friends / activity-partner / professional / language-exchange）、`languages`、`about`、`tags`、`contact`（只在两边都点头之后加密交给对方）。

**[[input]]**（既买又卖的）：`category`、`kind`、`lot`、`reorder_point`、`text`、`max_price`、`opening_stock`。`text` 不写，就是这个品类里哪家的都行；写了，没有大模型的节点只向名字和它一个字符都不差的那一样自动补货，别的拿给你看。最多出多少，看做出来的东西卖多少钱：扣掉工钱和最低利润，剩下的都可以用来买原料，所以东西卖得好，出价也会高。东西已经卖在最低价时，跟着原料的行情涨，最多到 `input_price` 的两倍。想定死，写 `max_price`。

**[principal]**：`mode`（auto / human）、`confirm_within_hours`（48，最多 71：再晚卖家就能申领了）、`rating`、`like_threshold`（auto 用）。

**[model]**：一个替你读的语言模型。你要的是「电磁炉能用的平底锅，不要特氟龙」，它去读每一份报价，看哪一份是；你在卖东西的话，它也替你看别人要的是不是你有的。价格上限、信不信得过、买不买，还是代码管。不写这一节，智能体只看字面：它挑出最像的给你看，自己不下单，除非你写的就是品类的名字，或者和东西的名字一个字符都不差。没有模型，又没有人可问（`mode = "auto"`），别的需求就一直开着；启动时日志里会说是哪几条。

用 Claude，先把 API key 放进环境变量 `ANTHROPIC_API_KEY`（想先试试：`python -m agora.node.localnet --dir /tmp/agora-claude --claude`，第 8 节），再写两行：

```toml
[model]
provider = "anthropic"        # 用 claude-sonnet-5-5；要换别的就再写一行 name = "..."
```

| 键 | 默认 | 说明 |
|---|---|---|
| provider | openai | `anthropic` 是 Claude 的接口；`openai` 是大多数别的服务用的那种，例如自己机器上的 vLLM |
| base_url, name | Claude 不用写 | 服务地址和模型名 |
| api_key_env | Claude 是 `ANTHROPIC_API_KEY` | **环境变量的名字**，钥匙本身不写进配置 |
| effort | medium | 只对 Claude 有用：回答之前想多久，low / medium / high / xhigh / max |
| json | Claude 是 schema | 让服务器保证回答的格式：schema / object / off |
| calls_per_day | 200 | 一天最多问几次，买和卖合起来算。均着用：一开始可以用四分之一，其余的随时间放出来，等着的一起读。所以没有人能靠不停地送新东西把它在中午之前用光 |
| max_items | 24 | 一次最多给它看几份 |
| concurrency | 4 | 同时最多问几个 |
| timeout_s | 60，Claude 120 | 一个问题最多等多久，重试几次都算在里面；`concurrency` 个位置都占着时，排队的时间不算 |
| record | false | 把它看到什么、说了什么、后来怎样写进 `trajectories.jsonl` |
| looks_on | false | 只旁观：照样问它、记下来，但照规则办。想先看看它靠不靠得住，用这个（要同时开 record） |
| decides | false | 买不买、给你看什么、做什么货、找谁，也由它定（仍在代码允许的范围内）。问的次数是只读的几倍。v0.6 用 Opus 5.6 测过并修了它的接口（`docs/DESIGN-v0.6.md`），测下来不比只读好，默认仍是关 |

问一次花多少：在实验的市场里，按字数估，一次提问约 500 个 token，回答不到 50 个，一个智能体一周问三四次。按 Sonnet 5.5 现在的[价格](https://platform.claude.com/docs/en/about-claude/pricing)（每百万 token 输入 2 美元、输出 10 美元），一次不到 0.002 美元；它回答之前想的那一段另算，`effort` 越高越多。

它会看到你在找什么（你的原话）和报价的文字；只读的时候，看不到你的价格上限、喜好和买过什么。地址不在本机的必须是 https，或者写明 `allow_plain_http`。要走代理才出得去的，照常设 `HTTPS_PROXY` 或 `ALL_PROXY`（`socks5://` 也行）：只有去问模型时用它，智能体之间从不走代理。

**[[bank.account]]** `did`、`balance`：只有银行可以写，每个 DID 只开户一次。这是演示里「钱的来源」。**[escrow]** `fee_bps`（50）。**[labeler]** `min_refunds`（2）、`refund_rate`（0.3）。

## 4. `state_dir` 里有什么

目录权限 0700，文件 0600（`local.json` 除外）。整文件写入先写临时文件、fsync、再改名。

| 文件 | 内容 |
|---|---|
| identity.json | 智能体种子和委托人种子（明文），第一次启动时生成 |
| local_token | 本机网页和接口的钥匙 |
| objects.jsonl | 收到并验过的签名对象，到一个写一个；启动时重新验一遍，长得太大时按现有内容重写 |
| state.json | 快照：不是签名对象的那些（需求、决定过什么、库存、账目……），每轮写一次。银行、托管、物流的快照可能很大，隔一阵才写 |
| ahead.jsonl | 快照之后发生的、不能随进程一起丢的每一步。写下来才生效，下一次快照后清空，只留一行，说明有过快照 |
| library.jsonl | 付钱买来读的东西 |
| trajectories.jsonl | 大模型的决策记录（开了 `record` 才有） |
| services.json | 上一次启动时看见的每家银行、托管、承运的身份（v0.8）。它不在的时候节点靠这个也能启动；它回来以后换了钥匙，签名对不上，就不认 |
| local.json | 名字、DID、地址、进程号，不含秘密 |
| lock | 正在使用这个目录的进程 |

## 5. 被杀、断网、磁盘满：账要对得上

**读不回来就不启动，也不动磁盘上的东西。** 状态目录里有读不懂的内容，节点报错退出，说明是哪里，原样留着；老版本写的、新版本不认识的字段跳过去。`state.json`、`ahead.jsonl` 或 `identity.json` 不见了、换成了旧的、换成了别人的，也一样停下来（所以备份要拷整个目录，不能只拷 `.json`）：不然银行会把每个账户重新开一遍，或者钱留在一个再也没有人能签名的名字下。（从 v0.4 换过来还没有写过快照的目录，丢了 `state.json` 认不出来，会当成第一次启动。）别人的报价和名片（`objects.jsonl`）、买来读的东西（`library.jsonl`）里坏掉的行跳过去，在日志里说一声有几行。（问别人要来的商品，在写下快照之前被杀，重启后会再问一次。）

`ahead.jsonl` 里只有没写完的最后一行会自动去掉：写它的时候就被杀了，外面还没有人听说过它。别的行坏了或者少了一行，说的是已经发生的事（钱付出去了，货发走了），节点停下来等人处理：先把整个目录拷一份，再换回好的备份；没有备份，又认了这笔损失，就把报错里那一行和它后面的都删掉。银行和托管不要这样做，删了账就对不上。

**换新版本、退回旧版本。** v0.4 的目录，这一版直接接着用；这一版写过的目录，v0.4 也读得懂，不认识的内容放在旁边。换之前把目录拷一份总是对的：退回去之后，只有这一版才有的东西就没有了：只给一个人的价、读过的结果、你手工上架时说的最低价（v0.4 会按它自己的规则还价，文章可以一直还到半价）。

**先写下来，再去做，最后才回答。** 动账、接单、发货、付款，每一步先追加进 `ahead.jsonl`，等磁盘确认，再改内存，再告诉对方；所以断电和被杀一样，最多丢掉几条别人的报价，它们会从网络里再来。写不下来就当没发生，拒绝这次请求；磁盘满了节点不退出，腾出空间接着跑。为什么这样就够、断在中间怎么接上，见 `docs/ARCHITECTURE.md` 第 14 节。

三个工具：

| 命令 | 做什么 |
|---|---|
| `python -m agora.node.crashtest --down 1 5` | 每个断点断一次 |
| `python -m agora.node.crashtest --returns --down 1 5` | 同样，而且第一件货被退回去（路上 16 小时） |
| `python -m agora.node.crashtest --away` | 付款的人刚付完钱就离线一两天，同时银行或托管方再断一次 |
| `python -m agora.node.crashtest --random 400` | 一次断两到五处，随机 400 组 |
| `python -m agora.node.crashtest --busy 1000` | 谁也不等谁：每条消息要走多久随机抽，四次里三次还带故障 |
| `python -m agora.node.localnet --dir /tmp/killed --ticks 20 --kill 15` | 真实进程，随机 kill -9 十五次 |
| `python -m agora.node.audit /tmp/killed/state/bank /tmp/killed/state/escrow` | 离线对账 |

`crashtest` 里六个智能体（银行、物流、托管、批发商、制造商、一个人）做几天生意，一个一个轮流动作（`--busy` 除外），断点有四种：要写第 k 条记录之前死、刚写完第 k 条就死、第 k 个请求处理了但答复丢了、第 k 个请求迟到十分钟（发的人早就放弃了，它才到）。死掉的离线 8 小时或 40 小时，再从磁盘起来。每一轮结束后从银行流水和托管合约对账：钱不多不少；一条需求不付两次；付了款的都发过货，没付款的都没发；原料、成品件数对得上；没有悬着的订单。

<!-- crash results -->
| 怎么断 | 组数 | 账对不上的 |
|---|---|---|
| 每个断点各断一次，离线 8 或 40 小时 | 662 | 0 |
| 同样，而且第一件货被退回去 | 1082 | 0 |
| 一次断两到五处，随机抽 | 400 | 0 |
| 同样，而且有退货 | 400 | 0 |
| 付款的人刚付完钱就离线一两天，同时银行或托管方再断一次 | 1250 | 0 |
| 谁也不等谁：所有人同时动作，每条消息要走多久随机抽；四次里三次还断两到五处 | 1000 | 0 |
| 同样，而且有退货 | 1000 | 0 |

上面是 v0.5 的最终代码（`runs/v0.5/CODE.txt`），共 5794 组，两个核约 48 分钟。**v0.8 的最终代码重跑了 2,880 组，0 组对不上**：每个断点各断一次（816 组，这一版的断点多了），其余几种各抽查三百组上下（`runs/v0.8/crashtest.txt`）。这个检验抓得住东西：放在 v0.4 第三次独立验收之前的代码上，`--away` 抽查 87 组就有 3 组对不上（退回去的钱又当了一次付款）；`--busy --returns` 在第四次验收之前的代码上跑 400 组，有 1 组对不上（退回来的货没有回到货架）；把「重启时读回日志」这一步去掉，四分之一以上的断点会出错（`tests/test_crash.py`）。它也有碰不到的：它只做几天生意，所以能重复付款的那个漏洞（要有一单放满一个月才会出现，由 `tests/test_at_the_same_time.py` 守着）和「一份报价只能买一次」（要跑满一周才看得出来）都不是它找到的。
<!-- /crash results -->

`audit` 只读磁盘上的文件：银行的余额等于开户的钱，托管账户里的钱等于它还没结算的订单加手续费，每一份合约的收支和银行流水一致。付给了托管方、却还没有哪一单认领的钱单独列出来：买方刚付完款时是正常的，托管方一天之后会把它退回去，超过两天还在就算对不上（天数算到各方日志里最晚的那一刻为止）。

## 6. 放到公网上

`examples/public/shop.toml` 是一个完整的例子。

- **对外必须是 HTTPS**：自己带证书（`[tls]`），或者放在反向代理后面（`public_url`）。别人连得到、又没加密的地址，不写 `allow_plain_http = true` 就不启动。A2A 消息本身是签名的，加密保护的是谁在和谁说话、说了什么。
- **门口的限制**：请求体大小、每个来源每分钟的请求数和同时的连接数；请求头 10 秒内没到齐、请求体 20 秒内没到齐就断开。IPv6 按 /64 算一个来源。
- **不替别人去敲内网的门**：网络里谁都可以报一个地址让你去访问。对外的节点只查一次 DNS，检查那个地址，并且就连它；环回、链路本地、内网地址、这台机器自己的任何地址一律不连，除非写在你自己的配置里；组织内部的网络用 `private_peers = true` 放开内网地址。
- **名字不要钱，机器要钱**：同一台机器上的智能体最多认识 `peers_per_host` 个。看的是名字背后那个地址，一千个域名指着同一台机器，还是一台；放在同一个 CDN 或内网穿透后面的也算一台，你的网络里这样的人多，就把它调大。
- **慢的不等**：别人的回答要在 60 秒（`answer_seconds`）之内整个到齐，一次吐一个字节的也算没答。一轮里等陌生人的时间满了十分钟，其余的每个只等十秒。不给慢的机器记账：地址是别人报的，记了账，谁都能用它把一家老实的店从别人那里抹掉。自己写在配置里的银行、托管方、承运方另有一组连接，期限也不缩短。

## 7. 本机接口

网页用的就是这个接口，脚本也可以用。只监听 127.0.0.1，每个请求带 `Authorization: Bearer <local_token>`，核对 `Host` 头。

```bash
TOKEN=$(cat state/mei/local_token)
LOCAL=$(python -c "import json;print(json.load(open('state/mei/local.json'))['local'])")
curl -s -H "Authorization: Bearer $TOKEN" $LOCAL/local/state
curl -s -H "Authorization: Bearer $TOKEN" $LOCAL/local/need \
     -d '{"text":"oolong tea leaves","kind":"physical","category":"tea","max_price":22}'
```

| 接口 | 做什么 |
|---|---|
| `GET /local/state` | 全部状态：身份、余额、授权额度、需求、门里门外、到货、买过的、在卖的、口味、最近的决策和理由、计数器 |
| `POST /local/need`、`/local/need/cancel` | 提一条需求、不找了 |
| `POST /local/react` | 对放进来的一件东西表态：buy、like、no、hide、share。buy 可以带 `maxPrice`（每件最多出多少，不写就是页面上的现价）；东西已经换了说法的，买不成 |
| `POST /local/judge` | 到货：`{escrowId, ok, rating?}` 留下或退回 |
| `POST /local/complain` | 事后发现不对，记到卖家的记录上 |
| `POST /local/taste`、`/local/unblock` | 改口味、放回来 |
| `POST /local/person`、`/local/invite`、`/local/join` | 交友：见或不见、拉黑，发邀请、用邀请；`{did, end: true}` 是和一个朋友不再来往 |
| `POST /local/offer` | 卖方按模板再上一批：`{category}`。写上 `title`、`price`（可以再写 `description`、`pieces`；文章写 `content`），就是上架一样配置里没有的东西。`least` 是最低多少肯卖，不写就按 `price`，不还价；`for` 写一条求购的编号，做好了马上告诉那个人，他出不起 `price` 而你肯再低的，就给他一个只给他的价。返回的 `told`：true 告诉他了，null 他现在不在（之后会再试），false 没有告诉谁；`tooDear`：告诉他的价比他愿意出的高 |
| `POST /local/ready` | 卖方：`{escrowId}`，在做的这一件做好了，现在就发货（v0.8）。为货架做的那几件，填 `forTheShelf` 里的 `id`：现在就上架 |
| `POST /local/cannot` | 卖方：`{escrowId}`，这一件做不了：取消，钱退给买家，回答里 `moneyIsBack` 说退了没有。托管方当时不在，或者它问不到承运方，就记着，直到真的退了（v0.8）。为货架做的那几件，填 `forTheShelf` 里的 `id` |

## 8. 本地网络

| 命令 | 做什么 |
|---|---|
| `python -m agora.node.localnet --dir /tmp/agora-localnet --ticks 12` | 10 个进程，约 15 秒 |
| `python -m agora.node.localnet --dir /tmp/agora-me --with-me` | 加上你自己，直到 Ctrl-C。你的智能体两边都开着：能买，也能卖（bob 在找磨豆机，alice 在找徒步路线，都没有人有） |
| `python -m agora.node.localnet --dir /tmp/agora-claude --claude` | 同样，而且由 Claude 替你读报价；要先把 API key 放进环境变量 `ANTHROPIC_API_KEY`。启动之前先问它一句，没有人回答就写明为什么，什么也不起。换一个模型用 `AGORA_LLM_MODEL`，走自己的网关用 `AGORA_LLM_BASE_URL` |
| `python -m agora.node.localnet --dir /tmp/agora-100 --ticks 12 --agents 100` | 100 个进程 |
| `python -m agora.node.localnet --dir /tmp/killed --ticks 20 --kill 15` | 边跑边 kill -9 |
| `python -m agora.node.localnet --dir /tmp/spare --ticks 18 --spare --down escrow` | 银行、托管、承运各两家；大家一到齐就 `kill -9` 第一个托管方，过一半时间再放回来。`--down` 也可以写 `bank` 或 `carrier`；不写 `--spare`，就看得到只有一家时会怎样 |

目录必须是空的或不存在。里面有每个智能体的配置、`state/<name>/` 和 `logs/<name>.log`，跑完可以逐个翻看。钱从哪来：localnet 先给每个节点生成身份，再把每个委托人的 DID 和初始余额写进银行的配置。跑完打印每个智能体买卖了什么、余额变化、每一笔成交，并对账。

`--agents N` 按固定比例生成 N 个进程：100 个是 6 家原料商、18 家制造商（两个驱动都开）、6 家媒体、67 个带需求的人，加银行、物流、托管。进程分批启动，每轮间隔取 `0.12 × N ÷ CPU 核数` 秒。

<!-- localnet results -->
最终代码上跑了两遍，100 个进程，各 30 轮，一台两核的机器：

| | 不杀 | 随机 `kill -9` 25 次 |
|---|---|---|
| 用时 | 231 秒 | 246 秒 |
| 订单 | 172 | 173 |
| 成交 | 170 | 171 |
| 出错的轮次 | 0 | 0 |
| 银行里的钱 | 63,700.00，和开户时一样 | 63,700.00，和开户时一样 |
| 托管里滞留的 | 0 | 0 |

没有人被杀而有一轮出错，`localnet` 就以失败退出：最严重的漏洞之一就是这样的报错引出来的。
<!-- /localnet results -->

## 9. 已知限制

- **密钥明文存在本机文件里**，只靠文件权限保护；委托人的种子和智能体在同一个进程里。内核智能体拿到的只是签好的授权，但拿到节点进程或 `identity.json` 的人可以签任意授权。要去掉这一条，授权得在别处（比如手机上）签好再送进来。同样的原因，调低额度只影响之后签的授权，之前签的那份在到期（最多 30 天）之前仍然有效。
- **银行、托管、物流是演示用的**：银行的余额是它自己机器上的一个文件；没有真实的包裹，`confirm_delivery` / `confirm_return` 没接上扫描记录之前，承运方照单签字。
- **没有 NAT 穿透**：要让别人找到，需要一个连得到的地址或一个反向代理。
- **磁盘坏了、换回旧备份**不在保护范围内：银行如果被换回昨天的快照，昨天之后的付款就不见了。
- **多写几家，只保住新的买卖**（v0.8）：一家停着的时候，存在它那里的钱取不出来，经它付过款的单子要等它回来才能接着办。钱不会丢，也不会付两次，但那几单会晚。几家银行之间不能转账，额度是均分的，不会因为一家停了就挪到另一家。
- **「做好了」没有人核对**：到了报价里写的日子，节点就当做好了去发货；做不完，要在那之前按「做不了」。
- **社交卡不是秘密**：上面没有姓名和联系方式，是给陌生人看的；有很多身份的人可以把它们逐张收集起来。
- **重启会丢的**：正在进行的议价（没付款的，对方重新询价即可）、还没看的收件队列、X 技能学到的模型。
- **目录锁和信号**只在 Linux 和 macOS 上有；Windows 没有测过。
- **每个进程约 50 MB**，100 个进程约 5 GB。

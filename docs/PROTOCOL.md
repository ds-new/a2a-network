# Agora 协议参考（v0.8）

这份文档写的是**现在的**协议。每一版改了什么，见 `CHANGELOG.md`；和 v0.4、v0.3 不同的地方集中在第 9 节。

## 1. A2A v1.0 绑定

依据 [a2aproject/A2A](https://github.com/a2aproject/A2A) @ `bdd9c9e` 的 `specification/a2a.proto` 和 `docs/specification.md`。

| 项目 | 实现 |
|---|---|
| Agent Card | `GET /.well-known/agent-card.json`；`supportedInterfaces=[{url, protocolBinding:"JSONRPC", protocolVersion:"1.0"}]`；签名用 detached JWS（EdDSA，`kid`=did:key）加 RFC 8785 |
| 端点 | `POST /a2a`，JSON-RPC 2.0 |
| 方法 | `SendMessage` `SendStreamingMessage`(SSE) `GetTask` `ListTasks` `CancelTask` `SubscribeToTask`(SSE) `GetExtendedAgentCard`(→ -32007) 推送配置四个方法(→ -32003) |
| 服务参数 | 请求头 `A2A-Version: 1.0`（缺省按 0.3 处理，返回 -32009）；`A2A-Extensions` 为逗号分隔的 URI；声明为 required 但请求未带的扩展返回 -32008 |
| 数据模型 | ProtoJSON camelCase；`TASK_STATE_*`、`ROLE_*` 枚举；Part 必须且只能包含 `text`/`raw`/`url`/`data` 之一；`SendMessageResponse` 为 `{"task"}` 或 `{"message"}`；流事件为 `task`/`message`/`statusUpdate`/`artifactUpdate` |
| 错误码 | -32001 TaskNotFound、-32002 TaskNotCancelable、-32003 PushNotificationNotSupported、-32004 UnsupportedOperation、-32005 ContentTypeNotSupported、-32006 InvalidAgentResponse、-32007 ExtendedAgentCardNotConfigured、-32008 ExtensionSupportRequired、-32009 VersionNotSupported |
| 未实现 | gRPC 和 HTTP+JSON 绑定、推送通知、多租户（`tenant`）、`securitySchemes` |

**任务有主人。** 服务端不认证调用方，而一个智能体的任务表里有很多对手方的任务。所以议价任务记着是谁开的（由开任务的那条签名指令决定），此后：

- 发给它的消息必须带主人签名的指令，不通过的按 -32001（任务不存在）处理，任务的状态和历史都不变；
- `GetTask` / `SubscribeToTask` 要带 `Authorization: Bearer <agora.read 指令>`，由主人签名、写明发给哪个智能体、只能用一次；不带或不对，回答同样是 -32001。任务里有议价历史，付费内容也在里面；
- `CancelTask` 返回 -32002，要结束用主人签名的 `agora.walk`；
- `ListTasks` 只在请求给出 `contextId` 时返回该会话里调用方看得到的任务（没有主人的，或带签名证明是自己的），否则返回空表。

扩展 URI（Agent Card 的 `capabilities.extensions`）：

- `urn:agora:ext:market:v1`：Offer、背书、求购、议价、履约。`params = {"did", "roles"}`；`roles` 里同时有 `producer` 和 `consumer` 的就是两个驱动都开的智能体
- `urn:agora:ext:ap2-mandates:v0.2`：AP2 v0.2 授权链，JWS 形式
- `urn:agora:ext:gossip:v1`：对等节点与签名对象交换
- `urn:agora:ext:agent-network:v1`：兴趣卡、提议、签名反馈、查询、朋友转发

每条消息的第一个 `data` part 必须带 `type`，可以再附一个 `text` part 写给人或大模型看。

**传输层不承担身份认证。** 会影响接收方如何评价发送方的请求，以及所有涉及钱的请求，都在请求体里带签名指令（第 4 节），接收方据此确认是谁发的、是不是发给自己的、是不是发过一次了。

## 2. 消息

### 2.1 认识与传播

| type | 发给 | 主要字段 | 返回 |
|---|---|---|---|
| `agora.hello` | 任意 | `from`, `base`, `want{topics, kinds}`：我是谁、关心哪些话题 | `agora.hello.reply {did, want, peers[]}`：对方关心什么，以及几个可能合得来的智能体 |
| `agora.gossip` | 任意 | `want{topics, kinds, since[], shares[]}`；`sieve{salt, bits}`：手里有什么（第 6 节）；`packs: 1`：我看得懂打包的；`peers[]`；`meets: false`：不用再给我介绍人了 | `agora.gossip.reply`：同样的字段，外加 `packed`（对方缺的签名对象，打成一包） |
| `agora.gossip.push` | 刚比对过的对方 | `packed` | `agora.ack` |
| `agora.find` | 任意 | `topics[]`（最多 4 个）；`like?`：要找什么，一句话；`sieve?`：手里已经有的；`packs: 1` | `agora.found {packed, peers[]}`：这些话题上在售的、你还没有的 Offer 和供给卡，最多 20 件，和那句话最像的在前 |
| `agora.feed` | 卖方 | — | `agora.feed {offers[]}` |

### 2.2 上门与反馈

| type | 发给 | 主要字段 | 返回 |
|---|---|---|---|
| `agora.proposal` | 买方 | `offer`；`proposal`：卖方签名的 `{target, offerId, pitch, grounds{type, id}}`；`grounds`：依据本身的令牌；`public`：只给这个人的价，要附上人人都能买的那张 Offer | `agora.proposal.ack {queued}`；当场拒绝时带签名反馈 |
| `agora.proposal.response` | 卖方 | `feedback[]`：签名反馈，按卖方批量回传 | `agora.ack` |
| `agora.interest.share` | 自己订阅的卖方、朋友 | `card`：签名兴趣卡 | `agora.ack`；只接受比已存的更新的 |
| `agora.intent.push` | 自己订阅的卖方 | `intent`：签名求购 | `agora.ack`；能供货的随后发 `agora.proposal` |
| `agora.follow` | 卖方 | `instruction`：签名的 `{target, rpcUrl}`；`card?` | `agora.follow.ok` |

**上门要有依据。** 卖方必须指出接收方自己签过的一件东西，并把它带来：

| `grounds.type` | 依据 | 接收方怎么查 |
|---|---|---|
| `card` | 你的兴趣卡上写了这个品类 | 是自己签的、没过期、品类和类型在卡上；`public` 以外的卡必须是开给这个卖方的（卡上的 `for`），而且自己还订阅着它；价格不超过卡上上限太多 |
| `intent` | 你发过这条求购 | 是自己签的、需求还开着、品类和类型对得上 |
| `follow` | 你订阅了我 | 在自己的订阅名单里 |

对不上的当场以 `unsolicited` 拒绝，不进队列，不占注意力，不进任何统计；同一个卖方拿不出依据达到 3 次，之后的消息不再读。检查只用接收方自己的签名和记录，没有第三方可问，也没有可以被刷的投票。

有依据也有限度：同一个卖方一天最多几条（兴趣卡上写着），对每一条求购另有同样多的几条。名字不要钱，光限制「每个卖方」挡不住一个人用一百个名字来，所以**陌生人合起来也有上限**：没买过、没订阅，信任的托管方也没给它结算过比这次要价更多的钱，就算陌生人；陌生人合起来最多占一半的收件队列、一半的注意力。整个市场都还没有成交记录时不设这个限制，那时谁都是陌生人。

`public` 以外的兴趣卡，给谁就单独给谁开一张，`for` 写着他的 DID。它不经 gossip 转交；收到的卡不是开给自己的，不存也不用；拿着别人的卡上门，和没有依据一样。所以把卡转给第三方，既帮不了他，也害不了他。

**上门要带来对方不知道的东西。** 人人都能买的价，会沿话题自己传开，买方的智能体也会自己去找，再敲一次门带不来什么。所以卖方上门只为两件事：答复一条求购，或者给一个**只给这个人的价**：

- 什么时候给：标价高过对方说过的上限（兴趣卡的 `priceMax`、`infoPriceMax`，或求购的 `maxPrice`），而卖方还能再低；或者货积压了。
- 给多少：卖方的底价和对方的上限取中间，两边都有得赚；积压的便宜一成。底价是成本加最低毛利，多卖一份不花钱的信息是标价的一半。至少要比标价低 5%，否则不值得来。
- 怎么写：另开一张 Offer，`for` 写对方的 DID，`insteadOf` 写人人都能买的那张，48 小时有效，没有转发分成。提议里同时附上那张公开的（`public`）。对方因此总是看得见别人要付多少。
- 收到时：`for` 不是自己的、没附公开的、公开的那张不是同一件货，都不收；不比公开价低的，当「已经知道」退回。
- 之后：别人用不了（询价时按请求的签名人核对）；它不进任何智能体的对象库，也不经 gossip 转交；转发给朋友的是公开的那张。公开价后来降到它以下，就按公开价。

**不自己找的人除外。** 兴趣卡上写着 `looks: false` 的，是说他的智能体不会自己去找：公开的东西对他也是新的，卖方照样拿来，规矩和别的上门一样。没有写就是会自己找。人把 `browse` 关掉，他的卡上就有这一项；企业不逛，但缺什么会自己去买，所以不写。

同一件货一天最多上门一次（对方在求购的除外）。对方说过「太贵」的，一周之内不再拿同样贵的来：降到那个价的 95% 以下，或者对方的新卡把上限提到了这个价以上，才再来（按「实体或信息 + 品类」记）。前 6 次「太贵」不算卖方的过失，再往后就算，贵到进不了门的也一样计数。

### 2.3 查询

| type | 发给 | 主要字段 | 返回 |
|---|---|---|---|
| `agora.query` | 卖方、朋友 | `query`：签名的 `{target, need{id,text,kind,category,maxPrice,attempts,quantity?,onlyProducer?}, region?, want?}` | `agora.query.reply {items[]}`，最多 6 条：卖方回 `{offer, pitch}`（没有现货可以当场做），朋友回 `{endorsement}`，不是朋友得到空表 |
| 同上，`want: "evidence"` | 评测方 | 问的是「这个品类你测过什么、推荐什么」 | `{offer, pitch}`（带 `about` 的评测）和 `{endorsement, pitch}`（对高分卖家在售 Offer 的背书） |

卖方按单生产时按请求里的字挑做什么；同一个提问者同一品类每天试一次，同一品类每天最多做 6 批。

### 2.4 朋友，和交朋友

已经认识的人用邀请；不认识的人由各自的智能体介绍，双方委托人都点头才成立。

| type | 发给 | 主要字段 | 返回 |
|---|---|---|---|
| `agora.friend.join` | 发出邀请的人 | `join`：签名的 `{target, code, rpcUrl}`；`card?`。邀请本身是 `agora.invite+jws`，由人当面或用别的渠道交给对方，只能用一次，默认 7 天有效 | `agora.friend.ok {card?}` |
| `agora.friend.end` | 朋友 | 签名的 `{target}`：结束，不说理由。被拉黑的一方什么都收不到 | `agora.ack` |
| `agora.recommend` | 朋友 | `endorsement`；`recommend`：签名的 `{target, endorsementId, note}`，由背书链最末端的转发者签 | `agora.ack {accepted}`；不是朋友不收 |
| `agora.social.meet` | 也愿意交友的智能体 | `meet`：签名的 `{target, card}`，`card` 是自己的社交卡 | `agora.social.people {cards[]}`：对方自己的卡和它认识的几张。没有出示自己的卡就得到空表，一个智能体一天最多问 4 次。被拉黑的人得到的回答和别人一样，看不出自己被拉黑了 |
| `agora.friend.request` | 想认识的人的智能体 | `request`：签名的 `{target, card, note, key}`，`key` 是一次性 X25519 公钥，`note` 最多 280 字、去掉链接和地址 | 永远是 `agora.friend.received`，不管对方看了、没看、拒绝、超额还是把你拉黑了 |
| `agora.friend.accept` | 提出请求的人 | `accept`：签名的 `{target, request, key, contact}`，`contact` 是用双方一次性密钥加密的联系方式；`card?` | `agora.friend.ok {confirm, card?}`：`confirm` 里是对方的联系方式，同样加密 |

联系方式的密钥由双方的一次性公钥经 X25519 + HKDF 得出，用 ChaCha20-Poly1305 加密，绑定到这一条请求和发送者；传话的人、事后拿到智能体签名密钥的人都解不开。一条请求 14 天没有答复就作废，30 天之内不会再把同一个人推荐一次。

### 2.5 议价与履约

一次议价是一个 A2A 任务，从头到尾每一步都由买方签名（`signed`）。

| type | 主要字段 | 返回与规则 |
|---|---|---|
| `agora.rfq` | `offer`, `endorsement?`, `signed`（`{target, offerId, quantity, region, escrows[], carriers[]?}`） | `INPUT_REQUIRED` + `agora.quote {checkout, unitPrice, round, final, accepted, listPrice}`。买方是谁由签名决定。`offer` 可以是同一件货改价之前的那张，按现价报；过期的、已经换成别的说法（标题、描述、正文等变了，见第 6 节）的，不受理。数量低于起订量、买方就是卖方自己、没货、不发到这个地区、双方没有一家都信的托管方或承运方：`REJECTED`。拿来的 Offer 如果已经不是今天这一张，`agora.error` 里附上今天这一张（`offer`，v0.8）：可能是卖完了，也可能现在要接单再做。同一买方最多同时开 4 个议价，再开就挤掉它自己最早的一个；整张表最多 400 个，满了先挤没有买过东西的陌生人 |
| `agora.counter` | `price`, `signed` | 新的 `agora.quote`；一次议价最多 20 轮，再多就 `REJECTED` |
| `agora.walk` | `signed` | `REJECTED`。价格谈好之后付款没成的买方也用它告诉卖方不必再等 |
| `agora.accept` | `checkoutMandate`, `openCheckoutMandate`, `signed` | `agora.awaiting_funding {escrow, escrowUrl, checkout, amount}`。必须是对最新那张报价单的授权。不占库存，重复发送没有效果 |
| `agora.funded` | `escrowId`, `checkout`, `checkoutMandate`, `openCheckoutMandate`, `signed`；可以发在任务上，也可以单独发（卖方重启过、任务过期了） | 卖方向托管方核实后锁定合约、发货，返回 `COMPLETED` + `agora.fulfilment {kind, delivery 或 content}`；履约不了就让托管方取消并全额退款，返回 `REJECTED`。同一张报价单只履行一次，再问一次得到同一份交付物。**接单之后才做的东西还没做好时，任务停在 `WORKING`，状态消息是 `agora.being_made {escrowId, readyAt}`（v0.8）；单独发来的询问得到同样的回答。做好、发出，任务才 `COMPLETED`** |

**用哪家托管方、哪家承运方，由双方一起定。** `escrows[]`、`carriers[]` 是买方信得过、而且此刻联系得上的几家，按自己的偏好排；卖方取其中第一家自己也用、也联系得上的，写进报价单；写别的，买方不认这张报价单。买方点名的承运方，是它点名的每一家托管方都认的（`agora.escrow.terms` 的 `carriers[]`），不然谈成了托管方也不收。没有 `carriers[]` 的（v0.7 的买方），用卖方自己的第一家，和以前一样。

**没有说清楚账户在哪家银行的托管方，不经过它付钱。** 买方只有一家银行时例外：v0.7 的托管方不认识 `agora.escrow.terms`，那时它和买方在同一家银行，和以前一样。

**最后一件，两个人都拿着报价单。** 报价单不留货。先付款的拿走，后付款的：卖方会按单再做的，也不能拿一张没写 `leadDays` 的报价单去做，这一单算卖完了，取消、退款。

**做的期限从付款算起**，不是从卖方听说付款算起：`agora.escrow.status` 里的 `fundedAt`（v0.8）加上报价单的 `leadDays`。卖方停机太久、剩下的时间不够做，取消、退款。

**做不了，就取消。** 卖方发现接了单的东西做不出来，用 `agora.cancel` 让托管方把钱退回去（`reason` 写明），不必等到取回时间；买方每小时问一次托管方，据此知道这一单没有了，重新去找。

**「还在做」最多说到报价单写明的那一天。** 买方收到 `agora.being_made`，以「付款时间 + 报价单上的 `leadDays`」和 `readyAt` 里较早的一个为准：到那时为止，卖方不算迟，这条需求等着这一单，每小时最多问一次；过了还没有，就和别的没交付的订单一样，到托管方的取回时间把钱拿回来。报价单上没写 `leadDays` 的，说「还在做」等于没交付。在 v0.7 里，接单再做的东西付了款当场就发走，报价上的天数只有托管方当真。

**卖方拿出来的交付物只是一个说法，买方自己验。** 实物：报价单上写明的那家承运方签的、对得上这张报价单的签收回执。信息：正文的哈希等于 Offer 承诺的，谁递过来都行；另一篇正文、但有卖方为这一单签的名，那是卖方作假的证据，拿去争议。除此之外什么都不说明：这一单仍然是「已付款、未交付」，继续跟进，到时间就取回货款。

**只有 `checkout`（卖方签名的报价单）有约束力**，`unitPrice` 等是提示。买方每一轮都验证报价单：按总价除以数量算单价，核对买方、托管方、商品、数量、类型、推广链、币种、发货地区、承运方（`shipping.carrier`，必须是自己也用的几家之一：以后「送到没有」「退回没有」听它的）、几天能到（`days + leadDays` 不能比 Offer 说的长，`leadDays` 单独也不能：托管方的钱按它多留，v0.8）；付费信息还要求报价单里的 `contentHash` 等于 Offer 承诺的那个。报价单一小时有效，必须在有效期内付款（银行回执上的时间说了算，容许 5 分钟误差）。

### 2.6 银行

| type | 主要字段 | 返回与规则 |
|---|---|---|
| `agora.pay` | `openPaymentMandate`, `paymentMandate`, `reference` | `agora.payment.receipt {receipt}`。收款方必须是一个账户（`did:` 开头），`reference` 最多 200 个字符：收款的人要在自己的流水里读到它 |
| `agora.paid` | `openPaymentMandate`（过期的也行）, `instruction`：智能体签名的 `{reference}` | 付过没有？`agora.payment.receipt {receipt}`，或 `agora.payment.none {final}`。`final: true` 是**最终答复**：没付过的，从此不会再付。付款人在这家银行还没有账户时，`final` 是 `false`，并带上银行的时间 `at`：等付款授权（一小时有效）按这个时间过期了，才算定论 |
| `agora.transfer` | `orders[]`：签名的 `agora.transfer-order {to, amount, currency, reference}`，一次最多 200 笔 | `agora.transfer.receipts {receipts[]}`；一批要么全部执行，要么一笔都不动 |
| `agora.balance` | `instruction` | `agora.balance {did, balance}`，只返回签名者自己的 |
| `agora.statement` | `instruction`：账户持有人签名的 `{target, since, skip}` | `agora.statement {receipts[], more, at}`：这个账户从 `since` 起收到的款，每次最多 200 张回执，旧的在前 |

**付款是幂等的。** 银行按「付款人 + 参考号」认得每一笔：同一笔再发一次，得到原来的回执，钱不会再动；同一个参考号换了收款人或金额，拒绝。回执保留 60 天。银行自己停机超过半天，回来之后的 30 天里什么都不忘：先让一直在等答复的人问完。

**「这次不行」不等于「上次没成」。** 付款请求发出去没有回音，之后再发一次被拒绝（预算改了、授权到期、时钟不准），说明不了第一次成没成；而且第一次的请求可能只是迟到，不是丢了。所以买方不靠重发来判断，而是发 `agora.paid`：它只问过去，不看现在的额度和期限；回答「没付过」的同时，银行把这个参考号作废，迟到的那一笔到了也不会执行。

**一份支付授权只在一家银行有效（v0.8）。** 开放支付授权的 `payment_instrument.bank` 写明账户开在哪家银行，别的银行不收。每家银行只数得到在自己这里付出去的钱，一份几家都认的授权，等于额度翻了几倍。没写 `bank` 的（v0.8 以前签的）照收。

**钱以整分计。** 不足一分、不是整分、不为正的金额一律拒绝，自己付给自己也拒绝：四舍五入的半分钱，是可以一次次变出来的钱。

### 2.7 托管

| type | 谁能发 | 规则与返回 |
|---|---|---|
| `agora.escrow.terms` | 任何人 | v0.8。→ `agora.escrow.terms {bank, feeBps, carriers[], reclaimAfterHours, claimAfterHours, returnWithinDays}`：账户开在哪家银行，收多少，认哪几家承运方的话，等谁等多久。在几家银行有账户的买方，靠 `bank` 知道这一单该从哪里付；靠 `carriers[]` 知道和它一起能点名哪几家承运方 |
| `agora.escrow.open` | 买方 | `checkout`, `checkoutMandate`, `openCheckoutMandate`。托管方自己验一遍委托人的结账授权链，记住委托人。一张报价单只有一份合约。将来分不出去的（各级分成加托管费超过总价、收款人是托管方自己、收款账户根本不是一个 DID）、判断不了的（实物，而承运方不是它认识的那几家）当场不接。返回 `agora.escrow.opened {escrowId, payTo, amount, currency}` |
| `agora.escrow.fund` | 任何人 | `escrowId`, `receipt`。回执的金额、币种、付款人、时间都对得上，合约转为 `funded`，返回 `agora.escrow.funded {reclaimableAt}`；否则原路退回，返回 `agora.escrow.fund_refused {reason, returned}`。每张回执只处理一次：要退的先记下来，再让银行退，从记下的那一刻起它不能再给任何订单付款；退回过的再拿来，得到的还是那句「已经退了」 |
| `agora.escrow.status` | 任何人 | `escrowId` → `agora.escrow.status {status, checkoutHash, amount, delivered, fundedAt?, reclaimableAt?, claimableAt?, settlement?}`；`escrowIds[]`（最多 200）→ `agora.escrow.statuses {orders[]}` |
| `agora.escrow.lock` | 卖方 | 发货前调用：买方的取回时间从此刻重新算一次，只算一次。返回 `agora.escrow.locked {deliverBy}` |
| `agora.escrow.delivered` | 任何人 | `escrowId`, `proof`：承运方签名的签收回执，或卖方签名的内容（哈希必须等于报价单承诺的）。返回 `agora.escrow.delivery_noted {claimableAt}`。实物由承运方直接登记，不等卖方 |
| `agora.escrow.collect` | 买方 | 取交付证明（信息商品就是内容本身），或已结算合约的结算。签名请求只能用一次。返回 `agora.escrow.proof {status, proof?, reclaimableAt?, claimableAt?, settlement?}`。买方离线太久、货款已被卖方领走的信息商品，内容再保留 30 天，付过的钱不白付 |
| `agora.escrow.release` | 买方 | 放款：卖方得「总价 − 托管费 − 各级分成」，付到报价单的 `payTo` |
| `agora.escrow.dispute` | 买方 | `evidence`：退货回执，或哈希不符而有卖方签名的内容。成立就全额退款。实物退回来要时间，所以可以先说一声：没有证据的第一次争议返回 `agora.dispute.noted {until}`，卖方领款的时间推迟到 7 天后，其间承运方收到退货就退款；过了 `until` 还没有，返回 `agora.dispute.rejected`，货款归卖方。只能推迟一次：说了退却留着货的人，除了让卖方多等几天什么也得不到 |
| `agora.escrow.reclaim` | 买方 | 注资满 24 小时（锁定过则从锁定算）而没有交付记录，全额取回。卖方锁定过的实物订单，托管方先让承运方撤单（`agora.call-off`）：送到了就登记交付、不退；没送过的以后也不会再送；承运方联系不上，最多再等 7 天。卖方锁定过才记一次退款（`refunded`）；从没锁定过的记作取消（`cancelled`），不进卖方的记录：否则谁都可以付款、不告诉卖方、一天后取回，白白弄脏它的名声 |
| `agora.escrow.claim` | 卖方 | 交付满 72 小时而买方没有确认（说过要退货的，满 7 天而没退回来），按正常放款分账。实物先问承运方包裹是不是回来了：回来了就退款给买方，不管买方在不在线；正在回来的路上，就当买方说过要退货；承运方联系不上，或者答的是一个错误，最多再等 7 天。问完之后时间再核对一次：买方可能就在这时候说了要退货 |
| `agora.escrow.returned` | 承运方 | `escrowId`, `proof`：退货回执；`order?`：买方签名的退货单，写了 `reason` 的才带（v0.8）。包裹回到承运方手里，由它自己来说一声，合约当场退款；原因以买方最后说的那一次为准，不管是直接告诉托管方的，还是写在退货单上的 |
| `agora.escrow.cancel` | 卖方 | 未结算的合约，全额退给付款人，记作取消。**送到了的不能取消**：锁定过的实物订单先问承运方，送到了就登记交付，指令作废（它可能是迟到的）。送到之后仍愿意退钱的，指令里写明 `delivered: true`，那是一次退款，照样进卖方的记录 |
| `agora.escrow.complain` | 买方 | 已放款的订单，60 天内发现货不对版，记进卖方的记录。每单一次；统计的是投诉过的**买家数**。返回 `agora.escrow.complaint_noted` |
| `agora.record` | 任何人 | `sellers[]`（最多 100）→ `agora.records {record}`：这个托管方给这些卖方结算过多少，一份签名文件（第 3 节） |
| `agora.escrow.closed` | 任何人 | `after`：流水号 → `{settlements[], next, more}`，每次最多 200 条。标注方靠它跟进，不必让全网传每一笔结算 |

**结算只发生一次，而且会做完。** 托管方先把「准备怎么分」写进合约（状态 `settling`），再调银行；从这一刻起别的指令都动不了它。银行对第一次请求明确拒绝，合约回到原来的状态；银行没有回音，合约带着方案留在 `settling`，每一轮重发一次，直到银行确认。因为转账是幂等的，重发不会多付。重发被拒绝也不退回：第一次可能已经付出去了。退回一笔用不上的付款也是这样办。两样都只问到第 58 天：再往后银行可能已经不记得，再问就会付第二次。那时写进日志，由经营托管的人对着流水办。

**没有主的钱会自己回去。** 买方付了款，还没来得及出示回执就断了电，钱就停在托管方账上，哪一单都不是。托管方每小时看一次银行流水（`agora.statement`，从上次看到的地方接着看，不管隔了多久），到账满一天而没有人说起过的，原路退回；付款人以后再拿着回执来，得到的是「已经退了」。别的托管方退回来的钱不再退（两家会来回退个没完），留给经营的人处理。托管方离开得比银行的记性还久，有一段时间的流水就读不到了：它记下是哪一段，写进日志；那段时间的回执，谁拿来就退给谁。

**没有人回来的订单也会有个了结。** 付了钱或者送了货之后，再也没有人来（电脑丢了）：某一方本来可以拿走这笔钱而过了 30 天没来拿，托管方就替它办了。没送到的退给买方，送到了的付给卖方，条件和自己来办时一样。

**沉默只在有人听得见的时候才算数。** 上面这些等待期（一天、24 小时、72 小时、7 天），托管方自己至少要在场半天。它停机两天再回来，第一件事不能是把一直在敲门的买家的钱退掉，或者把货款付给先到的那一方。而且，期限要是在谁也找不到它的时候到头的，就从它重新听到有人说话起再留一个小时（v0.8）。它自己没在跑，和它问谁都没人应（半分钟没人来找它，它就向银行、承运方发一声 `agora.hello`），都算找不到，断几次就给几次；只是没人来找它、而它问得到别人的，也给一个小时，但只给一次。所以在小网络里，24 小时能退的钱，可能要 25 小时。几乎不在场的托管方，最多再多等两周。

**一家停了，用另一家（v0.8）。** 托管方、银行、承运方都可以写好几家。每个智能体记着谁上一次没有回音，议价时只提联系得上的；托管方回答「不收」（磁盘满了、不再认这家承运方），同样换一家，一小时内把它排在最后（有的卖方只和它合作，所以不是不用）；开单之前先问一声银行在不在；托管方或银行这时候没有回音，这一单作废，什么都还没付，马上换一家重来。每一轮再去看看停掉的回来没有。一单从头到尾只在一家银行里：托管方的账户开在哪里，这一单就在哪里付、存、放款，银行之间不转账。所以不想依赖一家银行的人，找的是账户开在不同银行的托管方，自己在每家都有账户，每家一份授权，额度加起来等于委托人同意的那个数。已经付了款的订单换不了地方，要等它所在的那一家回来。

### 2.8 物流与标注

| type | 发给 | 规则与返回 |
|---|---|---|
| `agora.ship` | 承运方 | `order`：卖方签名的 `agora.ship-order {checkout, escrowId}` → `agora.delivery {delivery}`。只接报价单上写着自己的单，而且先问托管方：钱在托管里才发货（一家托管方都不认识的承运方只能信卖方的话）。同一张报价单再发一次，得到同一张回执，不会多发一件。承运方自己去托管方登记，登记不上每轮重试 |
| `agora.call-off` | 承运方 | `order`：卖方或托管方签名的 `{checkout, escrowId?}`：这一单不发了。发过的返回 `agora.delivery {delivery}`；没发过的返回 `agora.delivery.none`，从此不会再发，迟到的发货单到了也不执行 |
| `agora.return` | 承运方 | `order`：买方签名的 `agora.return-order {checkout, reason?}`（`reason` 同 `agora.dispute`，v0.8；承运方原样转交给托管方，比报价单长一倍以上的不转交，一个包裹最多换十次）→ 收到退件后 `agora.delivery`（status=returned），还没收到 `agora.return.expected`，过一阵再问。只对自己送过的订单签，每单一次。退件到了，承运方同时告诉托管方 |
| `agora.track` | 承运方 | `checkout` → `agora.delivery {delivery, returned?, expected?, order?}`（`order` 是买方写了原因的退货单；`returned` 是退货回执，包裹回来了才有；`expected` 是买方从什么时候起说要退、而包裹还没到）或 `agora.delivery.none` |
| `agora.labels.query` | 标注方 | `subject` → `agora.labels {labels[]}` |

承运方配置了 `confirm_delivery` / `confirm_return` 时，只有确认包裹真的交接了才签字；没配置的照单签收，只适合演示。

请求无效时（签名错误、越权、库存不足等）：已有任务的转为 `REJECTED`，状态消息里附 `agora.error`；没有任务就直接回复 `agora.error`。JSON-RPC 层面的错误用上表中的标准错误码。

## 3. 签名对象

全部是紧凑 JWS（`alg=EdDSA`，`kid`=签名者 did:key，`typ` 见下表）。`*Id` 等于去掉该字段后 payload 的 `sha256:` + JCS 哈希。

| typ | 签名者字段 | 主要字段 |
|---|---|---|
| `agora.offer+jws` | `producer` | `offerId`, `kind`(physical/information), `title`, `description`, `category`, `tags`, `price{amount,currency}`, `referral{bps,maxDepth}`, `createdAt`, `expiresAt`, `sku?`；实体另有 `inventory`（0：卖完了，取代先前说「有」的那一张，v0.8）, `shipping{regions,days,leadDays?}`（`leadDays`：这东西现在没有，接单之后要几天做出来，最多 30 天；v0.7）；信息另有 `license`，免费带 `content`，付费带 `contentHash` 和 `teaser`。可选：`for`、`insteadOf`（只给一个人的价，见 2.2）、`minQuantity`（起订量）、`trade`（别人生产用的投入，不给最终用户看）、`about{producer, category, score, offerId?, settlement?}`（这是一篇评测，见第 8 节） |
| `agora.capability+jws` | `agent` | `capId`, `agentUrl`, `categories{品类: {kind, priceFrom, leadDays, madeToOrder, minQuantity, advises?, trade?}}`, `regions[]`, `issuedAt`, `expiresAt`（默认 72 小时，最长 7 天），最多 12 个品类。供给卡：我能供应什么 |
| `agora.interest+jws` | `agent` | `cardId`, `agentUrl`, `kinds[]`, `categories{品类: 权重}`, `avoid[]`, `priceMax{品类: 价格}`, `maxPerDay`, `maxQuantity`, `trade`, `region`, `disclosure`, `for?`（开给谁；`public` 的卡没有这一项）, `looks?`（只有不自己找的写，值是 `false`）, `issuedAt`, `expiresAt`（默认 72 小时）。兴趣卡：我愿意收什么 |
| `agora.intent+jws` | `consumer` | `intentId`, `consumerUrl`, `text`, `kind`, `category`, `maxPrice`, `quantity`, `region`, `trade`, `neededBy?`（实物最晚什么时候要到，v0.8：来不及的卖方不必答复）, `expiresAt`（默认 24 小时：找到了的，不会一直有人来答复。还在找的，过期之后重新签一张发出去，`intentId` 是新的；v0.8 以前只发一次） |
| `agora.endorsement+jws` | `endorser` | `endorsementId`, `offerId`, 根节点带 `offer`(令牌)，非根节点带 `parent`(上级背书令牌), `comment?` |
| `agora.feedback+jws` | `from` | `to`, `offerId`, `decision`(accept/reject/purchased), `reasons[]`（第 5 节）, `at`；卖方只计入自己推过或答复过这张 Offer 的智能体发来的，同一智能体对同一张 Offer 的同一种 `decision` 只计一次 |
| `agora.checkout+jws` | `merchant` | `checkoutId`, `buyer`, `lineItems[]`（`offerId`, `sku?`, `title`, `category`, `kind`, `quantity`, `unitPrice`）, `shipping{region, days, fee, carrier, leadDays?}`（信息为空；`leadDays` 抄自报价，托管方据此多等这些天再许可「没收到货」的退款）, `total`, `escrow`, `referral{bps,chain[]}`, `contentHash`, `payTo?`, `round`, `iat`, `exp` |
| `agora.payment-receipt+jws` | `bank` | `transactionId`, `payer`, `payee`, `amount`, `currency`, `reference`, `at` |
| `agora.delivery+jws` | `carrier` | `shipmentId`, `checkoutHash`, `merchant`, `buyer`, `status`(delivered/returned) |
| `agora.content+jws` | `producer` | `offerId`, `buyer`, `content`, `contentHash` |
| `agora.settlement+jws` | `escrow` | `escrowId`, `checkout`(令牌), `checkoutHash`, `merchant`, `buyer`, `offerIds[]`, `kind`, `category`, `amount`, `currency`, `status`(released/refunded/cancelled), `reason`, `said?`（v0.7：退货的人自己说的原因，`not-as-described` 或 `not-wanted`，最多 40 字），`splits[]`, `escrowFee`, `at`。签名人必须就是报价单里 `escrow` 指定的那个托管方 |
| `agora.record+jws` | `escrow` | `sellers{DID: {sales, buyers, refunds, cancelled, complaints, gmv, notWanted?}}`（`notWanted`：退款里有多少是买方自己说「东西没问题，是我不要了」，v0.7：这些不算在卖方头上，也不算进退款率）, `at`。卖方不能隐瞒自己的退款，买方也不用保存全网的结算；可信程度等于签它的托管方，而那是买方本来就托付货款的一方 |
| `agora.review+jws` | `reviewer` | `reviewId`, `settlement`(令牌，且必须以评价者为买家), `subject`, `rating` 1–5 |
| `agora.label+jws` | `labeler` | `labelId`, `subject`, `subjectType`, `label`(fraud/scam-risk/hash-mismatch/…), `severity`, `evidence[]`, `exp` |
| `agora.social+jws` | `agent` | `cardId`, `agentUrl`, `adult: true`, `topics{话题: 0–1}`, `languages[]`, `region`, `seeking[]`（friends / activity-partner / language-exchange / professional）, `about`, `issuedAt`, `expiresAt`（7 天）。不含姓名和联系方式；只给出示了自己社交卡的智能体看，不进 gossip |
| `agora.invite+jws` | `agent` | `agentUrl`, `code`, `at`, `exp` |
| `agora.instruction+jws` | `by` | `type`，`nonce`，`at`，以及各自的字段；见第 4 节 |
| `ap2.mandate+jws` | `iss` | 见第 7 节 |

**数值规则。** 签名说明一个对象是谁写的，不说明里面的数字合理，所以每次验证时都检查数值，不合规则的按验证失败处理：

| 对象 | 规则 |
|---|---|
| 通用 | 金额和价格是有限的数（不是 NaN、无穷大，也不是布尔值），不为负，不超过一万亿；数量是整数 |
| 长度 | 报价单最多 16 000 字符，求购和兴趣卡 16 000，供给卡 32 000，Offer 128 KB，其他签名对象 256 KB，签名指令 64 000；nonce 最多 64 字符；一个任务的历史最多留 60 条、40 万字符，旧的先丢 |
| Offer | 价格带币种；`referral.bps` 在 0 到 5000 之间，`maxDepth` 在 0 到 6 之间（分给最后转发的几级，0 就是谁都不分）；`inventory` 是非负整数；`minQuantity` 是 1 到 100 万之间的整数；`expiresAt` 不早于 `createdAt` |
| 报价单 | 每行 `quantity` 是 1 到 100 万之间的整数、`unitPrice` 不为负；总价为正且带币种，等于各行「单价 × 数量」之和加运费（每行允许半分钱的舍入误差）；`referral.chain` 最多 6 级；`escrow`、`payTo`、`chain` 里的每一个都是 `did:` 开头、不超过 200 字符的名字；有效期大于 0、不超过 7200 秒 |
| 支付授权 | 封闭授权的金额为正；开放授权写了范围或预算的，范围和预算必须是合规的数，金额要落在其中 |
| 银行 | 只转整分的正数金额，不转给自己；只认自己的记账币种（默认 USD）；参考号最多 200 字符 |

## 4. 签名指令

`agora.instruction+jws` 统一承载「某人要求做某事」。

| `type` | 签名者 | 字段 | 接收方检查 |
|---|---|---|---|
| `agora.proposal` | 卖方 | `target`, `offerId`, `pitch`, `grounds` | 签名者 = Offer 的生产者；`target` = 自己；nonce 没用过；依据成立（2.2） |
| `agora.recommend` | 转发者 | `target`, `endorsementId`, `note` | 签名者 = 背书链末端，且是朋友；`target` = 自己；nonce 没用过 |
| `agora.query` | 提问者 | `target`, `need`, `region?`, `want?` | `target` = 自己；nonce 没用过；买的驱动只回答朋友 |
| `agora.follow` | 买方 | `target`, `rpcUrl` | `target` = 自己 |
| `agora.friend.join` / `agora.friend.end` | 人的智能体 | `target`, `code`, `rpcUrl` / `target` | `target` = 自己；nonce 没用过；邀请码没用过、没过期 |
| `agora.social.meet` / `agora.friend.request` / `agora.friend.accept` / `agora.friend.confirm` | 人的智能体 | 见 2.4 | `target` = 自己；nonce 没用过；所带的社交卡是签名者自己的；`accept` 必须对应一条自己发出、还在等的请求 |
| `agora.rfq` | 买方 | `target`, `offerId`, `quantity`, `region`, `escrows[]`, `carriers[]?` | `target` = 自己；nonce 没用过。签名者成为任务的主人 |
| `agora.counter` / `agora.walk` / `agora.accept` / `agora.funded` | 买方 | `target`, `task`, 以及该步骤的字段 | 签名者 = 任务主人；`task` = 这个任务；类型 = 消息类型；nonce 没用过。`agora.funded` 单独发时没有 `task`，改为要求签名者 = 报价单上的买方 |
| `agora.read` | 任务主人 | `target` | 放在 `Authorization` 头里，读自己的任务用；nonce 没用过 |
| `agora.release` / `agora.dispute` / `agora.reclaim` / `agora.complain` | 买方 | `escrowId`, `reason?` | 签名者是该合约的买家 |
| `agora.collect` | 买方 | `target`（托管方）, `escrowId` | 签名者是该合约的买家；nonce 没用过 |
| `agora.lock` / `agora.cancel` / `agora.claim` | 卖方 | `escrowId`, `reason?`；`cancel` 另有 `delivered?` | 签名者是报价单上的商家；合约尚未结算 |
| `agora.ship-order` / `agora.return-order` | 卖方 / 买方 | `checkout`, `escrowId?`；退货单还可以有 `reason` | 签名者是报价单上的商家 / 买家；报价单上的承运方是自己 |
| `agora.call-off` | 卖方或托管方 | `checkout`, `escrowId?` | 签名者是报价单上的商家或托管方 |
| `agora.paid` | 买方智能体 | `reference` | 签名者是所附开放授权委托的那个智能体 |
| `agora.transfer-order` | 付款方 | `to`, `amount`, `currency`, `reference` | 签名者即付款方；金额为正；余额充足；参考号没用过，或者就是同一笔 |
| `agora.balance` | 账户持有人 | — | 只返回签名者自己的余额 |
| `agora.statement` | 账户持有人 | `target`, `since`, `skip` | `target` = 自己；只返回签名者自己收到的款 |

所有指令都带 `at`，超过 3600 秒的一律拒绝，比接收方的时钟晚 300 秒以上的也拒绝；需要防重放的指令由接收方记住用过的 `nonce`，记到它自然过期为止，重启后仍然记得。

智能体之间发消息时带 `configuration.historyLength = 0`：双方都记得自己说过什么，不必每次把整段对话传回来。对方的回答先检查形状（任务或消息，该有的字段都在），不对的按错误处理：主动去问别人的智能体，不能被一个奇怪的回答绊倒。

## 5. 理由码与披露级别

签名反馈里的理由码（`REASONS`）：

| 理由码 | 含义 | 何时给出 |
|---|---|---|
| `need-match` | 符合一个当前需求 | 为需求购买时 |
| `relevant` | 符合用户兴趣 | 放行展示时 |
| `off-topic` | 与用户兴趣不符 | 决策时 |
| `disliked-category` | 用户说过不要这个品类 | 收件或决策时（硬性） |
| `too-expensive` | 别的都合适，只是超过用户的价格上限。上限的 1.25 倍以内允许上门（议价还能降下来），更贵的在门口就被挡住；不管在哪里被挡，同一个卖方前 6 次不进它的命中率，之后都算 | 收件或决策时 |
| `low-trust` | 卖方的已验证记录太差 | 决策时（硬性） |
| `unsafe` | 订阅的标注方或安全规则判为不安全 | 决策时（硬性） |
| `attention-budget` | 相关，但注意力额度已用完。不算卖方的过失：不进它的命中率；卖方据此退避 1、2、4、最多 6 轮 | 收件或决策时 |
| `not-shippable` | 不发货到用户地区 | 收件或决策时（硬性） |
| `duplicate` | 已经决定过 | 收件时 |
| `rate-limit` | 超过兴趣卡上声明的每日上限 | 收件时 |
| `blocked` | 卖方已被屏蔽（一天告诉一次，之后不再读） | 收件时 |
| `unsolicited` | 拿不出依据（2.2） | 收件时 |
| `min-quantity` | 起订量超过对方一次买的量 | 收件或决策时（硬性） |
| `need-closed` | 那条求购已经满足或过期 | 收件时 |

披露级别（`DISCLOSURE`）：

| 级别 | 卡片内容 | 传播 | gossip 时说自己关心什么 |
|---|---|---|---|
| `public` | 前 4 个品类，权重粗化到 0.1 | 发给订阅的卖方和朋友，并经 gossip 扩散 | 如实 |
| `subscribers` | 前 8 个品类，权重保留两位小数 | 只发给订阅的卖方和朋友 | 混入固定的 3 个假品类（每次换反而会暴露哪几个是假的） |
| `private` | 不发卡 | 只经求购表达需求 | 什么都要：不泄露任何东西，代价是存储和流量 |

## 6. gossip：按兴趣传播

对象属于话题：它的品类、`trade/<品类>`（生产投入）、`labels:<标注方>`。每个智能体只携带自己关心的话题：兴趣卡上的品类、正在找的品类、自己卖的品类、自己选的标注方；服务智能体什么都不携带。

一次交换分三步，比对的是双方**现在手里有什么**，不需要记住以前交换过什么：

1. A → B：A 关心的话题，A 手里有什么（包括 A 今天谢绝过的那些：它有更新的，或这个作者的已经够多了），几个 B 可能想认识的智能体；
2. B → A：A 缺的对象，B 关心的话题和手里有什么，几个 A 可能想认识的智能体；
3. A → B：B 缺的，如果有。

**「手里有什么」用一张筛子说（v0.5）。** 每个对象有一个 8 字节的名字，几乎都是对方已经有的，挨个报一遍，网络大了就是主要的流量。筛子（布隆过滤器）每个对象只占 10 个二进制位，折成文字 1.7 个字符，原来是 10.7 个。

- `bits` 是 base64 的位图（大端），长度 `max(128, ⌈10n/8⌉)` 字节；每个名字落在 7 个位上。
- 名字按小端读成 64 位整数 `x`，和 `salt` 异或，乘 `0x9E3779B97F4A7C15`，`x ^= x >> 32`，乘 `0xD6E8FEB86659FD93`，`x ^= x >> 29`（都取低 64 位）；`a` 是低 32 位，`b` 是高 32 位（最低位置 1）；七个位置是 `(a + i·b) mod 位数`，`i` 从 0 到 6。
- 约 120 个里有一个会被错当成「对方有了」，这次不送（一共只有几十个的时候几乎不会）。每次交换另抽一个 `salt`，下一次它就漏不掉了；谁也没法造一个专门挡住别人的对象，因为 `salt` 还没有抽出来。
- 看不懂的筛子当成「什么都没有」；全是 1 的筛子只坑发它的人自己。

**对象打成一包送（v0.5）。** 签名对象是 base64 的 JSON，里面引用的（背书里的 Offer，评价里的结算，结算里的报价单）又是 base64 套 base64。`packed` 把它们拆开，被引用的只送一次，再用 zlib 压缩，约是原来的四分之一；合起来和原来一字不差，签名才对得上。

- `packed` = base64( 对象个数（4 字节大端）+ 每个对象的签名（64 字节）+ zlib( 文字 ) )。
- 文字按行分：第一行是一个 JSON 列表，列出要送的（数字是第几个对象；拆不开的直接写原文）；之后每个对象两行，头和正文。正文里引用的对象写成 `\x01编号\x02`，编号小于它自己。
- 收的一方有上限：包 80 万字节，解开 600 万字节，一个对象 25.6 万字符；一层套一层越滚越大的，算出大小就停。

说了 `packs` 的才给他打包，没说的照旧给 `objects[]`；没给 `sieve` 而给了 `have`（一串名字）的也照样看得懂。

**太热闹的话题，大家分着带（v0.5）。** 一个话题上来的东西多到两天都留不住，就只带一半卖家的（按卖家 DID 的 `blake2b` 前 4 字节，看最低几位和自己的号是否相同），还不够再减半，最少带十六分之一；两天里来得少了再加回来。`want.shares` 里写 `[话题, "sellers" 或 "buyers", k, 号]`，对方就只送那一份。

- 卖家和买家分开算：卖的人太多，不是少听求购的理由。
- 自己打过交道的总是带着；别人亲自送上门的，不管归不归自己带都收。
- 每人带一份，合起来是全的。要找的东西不在自己那一份里，就用 `agora.find` 说出要找什么去问（问的时候，先前只是因为放不下而谢绝过的，不算「手里有」）；**问来的东西留着，最久两天，不管是谁的，也不管架子多满**；卖家改了价，换成新的那张接着留。最多 400 件，超过了就从答得最多的那一家给的里面去掉最早的，所以一家答得再多也挤不掉别人答的。名字不要钱，用几十个名字来答的人还是能慢慢挤掉一些；问来的当轮就拿来比了，被挤掉的只是备用的。
- 自己的号是公开的，别人可以专门造一批落在这个号里的名字来占地方。挡不住它占，但占地方的东西都归自己带时，减半也减不掉什么，所以不减；减到十六分之一为止；它停下来之后几天里恢复原样。

经 gossip 交换的有 Offer、标签、求购、供给卡、`public` 的兴趣卡；背书、结算、评价只在声明需要它们的智能体之间交换（用图计算信誉的 X 技能要用）。收到的逐个验签；不在自己话题上的不收；一次给出 3 个以上无效对象的对端被移出名单。一次装不下时，一半的地方给最新的，另一半给最小的：几个大对象，或者不断冒出来的新对象，都挡不住其余的。

对象会离开：过期、被作者的新卡替换、被同一件货的新 Offer 替换，或到了上限（每个作者、每个话题、每个类型各有上限，见 `agora/protocol/store.py`）。一个话题满了就只留最新的，并把「从哪个时间点起才收」告诉对方，免得对方反复送旧的。

**一件货只有一个价。** 卖方改价就是给同一件货发一张新 Offer，`createdAt` 晚的那张算数，旧的从对象库里走掉，再来也不收，哪怕新的那张已经过期。背书和排队等着的提议说的是这件货，不是那个价：智能体给委托人看的是现价，下单用新 Offer，附上原来的背书，卖方照样付分成。没听说改价的买方拿着旧 Offer 来询价，卖方按现价报。

**什么算同一件货。** 同一个卖方、同一个 `sku`，而且关于货本身的话一字未改：标题、描述、品类、标签、正文或正文的哈希、发货地区等。可以变的只有价格、库存、有效期、分成比例和卖方的地址。`sku` 只是卖方自己的编号，光凭它认货，卖方就能在别人点「购买」之前把编号后面的东西换掉，也能让朋友的推荐落到朋友没见过的东西上。没有 `sku` 的 Offer 各算各的。

临时需要自己没有携带的东西，用 `agora.find` 去问（要找什么写在 `like` 里，问到的几家看得见这句话，求购本来也是公开的）。给卖方打分需要的成交记录，下单前向自己信任的托管方要（`agora.record`）。

## 7. AP2 v0.2 授权链

依据 [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) @ `e1ea56d`，`docs/ap2/specification.md` 和 `code/sdk/schemas/ap2/*.json`。

| 授权 | `vct` | 签名者 | 字段 |
|---|---|---|---|
| 开放结账授权 | `mandate.checkout.open.1` | 用户 | `constraints`: `checkout.line_items{items[{kind?,category?,maxQuantity}]}`、`checkout.allowed_merchants?`；`cnf{kid: 智能体DID}` |
| 开放支付授权 | `mandate.payment.open.1` | 用户 | `constraints`: `payment.amount_range{min,max}`、`payment.budget{max}`、`payment.allowed_payees?`；`cnf`；`payment_instrument{holder, bank?}` |
| 封闭结账授权 | `mandate.checkout.1` | 智能体 | `checkout_jwt`(商家签名的报价单), `checkout_hash` |
| 封闭支付授权 | `mandate.payment.1` | 智能体 | `transaction_id`(=escrowId), `payee{did}`, `payment_amount`, `payment_instrument` |

这里对应 AP2 的「用户不在场（Human Not Present）」模式：校验方拿到的始终是封闭授权，加上用来授权该智能体公钥的开放授权。消费者智能体的开放支付授权只允许付给它信任的托管方。

**智能体拿到的是授权，不是私钥（v0.3 改动）。** 两份开放授权由委托人签好后交给智能体（`ConsumerAgent(mandates=(开放结账授权, 开放支付授权))`，续期用 `grant()`）；`grant` 要求两份授权出自同一个委托人、`cnf` 指向这个智能体。智能体对象上不再有委托人的私钥。

**一份授权管 30 天，额度也是 30 天的。** `payment.budget` 管的是「到此刻为止的这么多天里，这个智能体替这个委托人一共付了多少」，天数等于授权的有效期，由银行按付款记录滚动累计，和付款时用的是哪一份授权无关：改设置、重启、续签都会签出新授权，额度不会因此重新开始。到期前一小时起，委托人的节点按原来的内容续签；节点关掉、委托人不再续签，授权到期自然失效，智能体自己续不了。退回来的钱把额度还回去：托管方退款时参考号里带着原来那一单，银行认得出，还回去的不超过当初付的。智能体自己也记着同一笔账（v0.8）：额度用完了，它不去问价，不发求购，也不让人开工，并告诉委托人什么时候会再有；在此之前它不知道，谈成的单子一张张被银行退回。银行说不行、而自己的账上还够（账户里没钱了），12 小时内只试一半的数目。

**谁来执行（v0.3 改动）。** v0.2 里结账授权（买什么、买几件、向谁买）只由卖方在 `agora.accept` 时检查；卖方如果和被攻破的买方智能体串通，这道检查就没了。v0.3 让托管方在 `agora.escrow.open` 时再独立验一遍同一条授权链，并要求付款人就是签发授权的委托人。被攻破的智能体可以自己给自己签一份开放结账授权（签发人是它自己），但真正出钱的是委托人的账户，付款人和授权签发人对不上，托管方会把钱原路退回。支付授权（单笔上限、累计预算、收款方只能是托管方）仍由银行执行。银行另外要求每笔支付的金额为正：一份不写金额范围的开放支付授权并不等于「什么金额都行」，负数金额等于反方向转账。

**按用途签授权。** 开放结账授权的 `line_items` 可以逐品类列出：仿真里制造商的授权只允许买它声明的原料品类（每单最多 80 件），媒体的授权只允许买它用的数据品类；个人的授权是「任意实体商品最多 2 件、信息 1 件」。

与 AP2 的偏差：

1. 用紧凑 JWS 代替 SD-JWT VC，因此没有选择性披露。
2. `cnf` 用 `{kid: did}` 代替 JWK。
3. AP2 要求开放授权单次使用、被拒才能再出示；这里 `payment.budget` 改为按滚动的累计额度执行，由银行按「委托人 + 智能体」记账。
4. 角色合并：银行同时担任 Credential Provider 和 Merchant Payment Processor；用户的私钥担任 Trusted Surface。
5. 扩展 URI 用 `urn:agora:ext:ap2-mandates:v0.2`，没有使用 AP2 官方 URI，因为第 1–3 点并不完全符合 AP2。

## 8. 评测与证据

评测是一条带 `about` 的免费信息 Offer。买方智能体只采信同时满足下面条件的评测：

1. `about.settlement` 是一条验签通过的托管结算，状态为 `released`（买下并留下了，退货不算：买了再退几乎没有成本，不能拿来抹黑别人），而且买的是实体商品（`kind = physical`；评测目前只针对实体商品）；
2. 结算里的买家就是评测的作者，卖家就是 `about.producer`，品类一致，`about.offerId`（如有）在结算的 `offerIds` 里；
3. 结算由读评测的这个智能体**自己付款会用的托管方**签发，或者由它被明确告知可信的托管方签发。卖家自己找来的托管方可以「结算」根本没发生过的购买，所以不算；同时结算的签名人必须是报价单指定的托管方（第 3 节）；
4. 作者不是被评的生产者本人，也没有被这个买方屏蔽（屏蔽立即生效，不等对象库有新对象）。

满足条件只说明作者真的买过。作者说的分数可不可信是另一回事，由买方自己决定：

- 委托人指定的可信评测方（`reviewers`，和 `labelers` 一样由用户自选）初始权重 0.6，其余任何评测方初始权重 0.1。一次真实购买加一篇评测只要一点托管费，所以陌生评测方几乎不算数。
- 买方自己买到手之后，把每个评测方给这个生产者的分数和自己的评分（换算到 0–1）比较。买过 n 次、平均绝对误差为 e 时，权重 = `初始权重 × 1/(1+n) + max(0.05, min(1, 1 − 2e)) × n/(1+n)`：误差为 0 时逐步升到 1，误差达到 0.475 及以上时逐步降到 0.05，头几次购买只改变一部分。
- **分不清谁是谁的评测方合起来只算一个声音。** 既不是委托人指定的、自己也从没用一次购买校准过的评测方，不管有几个，先把分数取平均，再按一个陌生评测方的权重（0.1）计入。身份不花钱，一次自买自评只花一笔托管费，十个陌生评测方不该比一个多十倍的分量。委托人指定的，或校准过的，各算各的。
- 质量估计 `q̂ = (0.5 + Σ 2w·score) / (1 + Σ 2w)`，求和的每一项是一个单独计权的评测方，或上面说的那一个合并的声音。没人测过的商品按 0.5 计，故意不高于一个平庸的实测分数：这样拒绝被测、换个新身份都不比老老实实被测更划算。
- `q̂` 只进入下单打分：`匹配度 × (0.5 + 0.5×信任) × (1 + 0.7×(q̂ − 0.5)) − 0.15 × 价格/预算`。

评测方的收入来自推广分成：买方通过评测方的背书下单，托管方按 Offer 的 `referral` 规则把分成付给评测方（付到评测方智能体自己的账户）。

## 9. 和以前的版本不同的地方

v0.8 的节点和 v0.7 的能互通：

| 改动 | 和 v0.7 的节点打交道时 |
|---|---|
| `agora.being_made` | v0.7 的买方不认识：当作还没交付，继续跟进，到时间一样收得到；其间会把卖方记作「付了款没发货」，做好收到之后就没有了。v0.7 的卖方付了款就发，v0.8 的买方照收 |
| 求购的 `neededBy` | v0.7 的卖方不看，可能送来来不及的报价；v0.8 的买方自己会剔掉 |
| `inventory: 0` 表示卖完了 | v0.7 的买方会拿它去问一次价，被拒绝 |
| 几天能到不算「另一件货」 | v0.7 的节点把货架上的和接单再做的看成两件，两张都留着；拿旧的那张来问，得到今天的这一张 |
| `carriers[]`、`agora.escrow.terms` | v0.7 的不认识，也不需要：各自只有一家 |
| 支付授权写明银行 | v0.7 的银行不看 `payment_instrument.bank` |
| 退货单上写原因 | v0.7 的承运方不转交，v0.7 的托管方不看：托管方不在的那几分钟里说的「东西没问题、我不要了」，它可能听不到；v0.8 的买方至少自己不会因此写差评 |

v0.5 的节点和 v0.4 的能互通：

| 改动 | 和 v0.4 的节点打交道时 |
|---|---|
| gossip 用 `sieve`、`packed` | v0.4 的节点不认识 `sieve`，会以为对方什么都没有，于是多送；它发来的 `have`、`objects` 照样看得懂。应当两边都升级 |
| 只给一个人的价（`for`、`public`） | v0.4 的买方不认识 `for`：照样能按这个价买，但会把这张 Offer 收进对象库再转交。拿到的人用不了，v0.5 的节点也不再转 |
| 卖方不再拿公开的 Offer 上门，除非对方的卡上写着 `looks: false` | v0.4 的卖方还会来，照旧按依据和注意力处理；v0.4 的卡上没有这一项，当作会自己找；v0.4 的节点读得懂带这一项的卡 |

和 v0.3 不兼容：

| 改动 | 影响 |
|---|---|
| `agora.proposal` 必须带 `grounds` | v0.3 的卖方上门会被以 `unsolicited` 拒绝 |
| `agora.friend` 去掉，改为邀请和请求两条路 | v0.3 的加好友请求得到「不支持」。以前谁来都通过，成了「朋友」就能问到委托人喜欢什么 |
| 读有主人的任务要带签名 | v0.3 的买方读不到自己的议价任务；它仍可以向托管方取货 |
| gossip 的字段换成 `want` / `have` | v0.3 的节点和 v0.4 的节点之间换不到对象，议价和付款不受影响 |
| 新增 `need-closed` | v0.3 的卖方会拒收带它的反馈 |
| 报价单写明承运方（`shipping.carrier`） | 没写的实物报价单，v0.4 的买方不接受，托管方不开合约 |
| `agora.paid`、`agora.call-off` | v0.3 的银行、承运方不认识；重启后问不清上一步的，由托管方的等待时间兜底 |
| 金额必须是整分 | v0.3 按 `amount` 原样转账，不足一分的会被 v0.4 的银行拒绝 |
| 兴趣卡写明开给谁（`for`） | v0.3 的 `subscribers` 卡没有这一项，v0.4 的卖方不用它；`public` 的卡不受影响 |
| 改了说法就是另一件货 | v0.3 的卖方对任何一张还认得的旧 Offer 都报价；v0.4 的卖方对说法已经变了的旧 Offer 不报 |

# Agora 协议参考（v0.3）

## 1. A2A v1.0 绑定

依据 [a2aproject/A2A](https://github.com/a2aproject/A2A) @ `bdd9c9e` 的 `specification/a2a.proto` 和 `docs/specification.md`（这两个文件自 v0.2 固定的 `5f931b8` 以来没有变化，见 `docs/UPSTREAM.md`）。

| 项目 | 实现 |
|---|---|
| Agent Card | `GET /.well-known/agent-card.json`；`supportedInterfaces=[{url, protocolBinding:"JSONRPC", protocolVersion:"1.0"}]`；签名用 detached JWS（EdDSA，`kid`=did:key）加 RFC 8785 |
| 端点 | `POST /a2a`，JSON-RPC 2.0 |
| 方法 | `SendMessage` `SendStreamingMessage`(SSE) `GetTask` `ListTasks` `CancelTask` `SubscribeToTask`(SSE) `GetExtendedAgentCard`(→ -32007) 推送配置四个方法(→ -32003) |
| 服务参数 | 请求头 `A2A-Version: 1.0`（缺省按 0.3 处理，返回 -32009）；`A2A-Extensions` 为逗号分隔的 URI；声明为 required 但请求未带的扩展返回 -32008 |
| 数据模型 | ProtoJSON camelCase；`TASK_STATE_*`、`ROLE_*` 枚举；Part 必须且只能包含 `text`/`raw`/`url`/`data` 之一；`SendMessageResponse` 为 `{"task"}` 或 `{"message"}`；流事件为 `task`/`message`/`statusUpdate`/`artifactUpdate` |
| 错误码 | -32001 TaskNotFound、-32002 TaskNotCancelable、-32003 PushNotificationNotSupported、-32004 UnsupportedOperation、-32005 ContentTypeNotSupported、-32006 InvalidAgentResponse、-32007 ExtendedAgentCardNotConfigured、-32008 ExtensionSupportRequired、-32009 VersionNotSupported |
| 未实现 | gRPC 和 HTTP+JSON 绑定、推送通知、多租户（`tenant`）、`securitySchemes` |
| 与规范的偏离 | 服务端不认证调用方，而一个智能体的任务表里有很多对手方的任务。所以：`ListTasks` 只在请求给出 `contextId` 时返回该会话的任务，否则返回空表；`CancelTask` 对有主人的任务（议价任务）返回 -32002，取消要用主人签名的 `agora.walk`；发给有主人的任务的消息先过主人签名检查，不通过的按 -32001 处理。`GetTask` / `SubscribeToTask` 仍然只凭任务号：任务号是随机数，只有双方知道，但拿到任务号的人能读到议价历史 |

扩展 URI（Agent Card 的 `capabilities.extensions`）：

- `urn:agora:ext:market:v1`：Offer、背书、求购、议价、履约。`params = {"did", "roles"}`；`roles` 里同时有 `producer` 和 `consumer` 的就是两个驱动都开的智能体（v0.3）
- `urn:agora:ext:ap2-mandates:v0.2`：AP2 v0.2 授权链，JWS 形式
- `urn:agora:ext:gossip:v1`：对等节点与签名对象交换
- `urn:agora:ext:agent-network:v1`：兴趣卡、提议、签名反馈、查询、朋友转发（v0.2 新增）

每条消息的第一个 `data` part 必须带 `type`，可以再附一个 `text` part 写给人或大模型看。

**传输层不承担身份认证。** 会影响接收方如何评价发送方的请求（提议、转发、查询、加好友、订阅），以及所有涉及钱的请求，都在请求体里带签名指令（第 4 节），接收方据此确认是谁发的、是不是发给自己的。

## 2. 消息类型

### 2.1 智能体网络（v0.2 新增或改动）

| type | 发给 | 主要字段 | 返回 |
|---|---|---|---|
| `agora.interest.share` | 生产者 / 朋友 | `card`：签名兴趣卡 | `agora.ack {accepted}`；只接受比已存卡片更新的 `issuedAt` |
| `agora.follow` | 生产者 | `instruction`：签名的 `{type:"agora.follow", target, rpcUrl}`；`card?` | `agora.follow.ok` |
| `agora.friend` | 消费者 | `instruction`：签名的 `{type:"agora.friend", target, rpcUrl}` | `agora.friend.ok` |
| `agora.proposal` | 消费者 | `offer`；`proposal`：签名的 `{type:"agora.proposal", target, offerId, pitch, intentId?}`，必须由 Offer 的生产者签名 | `agora.proposal.ack {queued}`；收件即拒时另带 `feedback`（签名反馈）；伪造、发错对象或重放时返回 `agora.error` |
| `agora.proposal.response` | 生产者 | `feedback[]`：签名反馈，按生产者批量回传 | `agora.ack` |
| `agora.query` | 生产者 / 朋友 | `query`：签名的 `{type:"agora.query", target, need{id,text,kind,category,maxPrice,attempts}, region?}` | `agora.query.reply {items[]}`：生产者回 `{offer, pitch}`（可现场生产），朋友回 `{endorsement}`；非朋友得到空列表 |
| `agora.recommend` | 朋友 | `endorsement`；`recommend`：签名的 `{type:"agora.recommend", target, endorsementId, note}`，必须由背书链最末端的转发者签名 | `agora.ack {accepted}` |
| `agora.intent.push` | 订阅的生产者 | `intent`：签名求购 | `agora.ack`；能供货的生产者随后发 `agora.proposal`（带 `intentId`） |

v0.1 的 `agora.offer.push` 和 `agora.endorsement.push`（推给所有关注者）已移除，由定向的 `agora.proposal` 和 `agora.recommend` 取代。

### 2.1a v0.3 的改动

**查询**

| type | 改动 |
|---|---|
| `agora.query` | `need` 里新增 `quantity?`（一次要多少件）和 `onlyProducer?`（只要某个生产者的货）。新增可选字段 `want: "evidence"`：问的是「这个品类你测过什么、推荐什么」，回答是 `{offer, pitch}`（评测，即带 `about` 的信息 Offer）和 `{endorsement, pitch}`（对高分品牌在售 Offer 的背书）。两个驱动都开的智能体只验签一次：卖的驱动答自己有的货或能做的货，买的驱动只对已确认的朋友回答，结果合并，最多 6 条 |

**议价任务：谁开的任务，谁才能往下走。** 传输层不认证调用方，任务号也可能泄露，所以一次议价从头到尾每一步都由买方签名。

| type | 规则 |
|---|---|
| `agora.rfq` | `offer`（令牌）、`endorsement?`（令牌）、`signed`：买方签名的 `{type:"agora.rfq", target, offerId, quantity, region, escrows[]}`。买方是谁由签名决定，请求里没有可以随便填的 `buyer` 字段。卖方检查 `target` 是自己、nonce 没用过，然后把签名者登记为这个任务的主人。以下情况任务直接 `REJECTED`：数量低于 Offer 的 `minQuantity`；买方就是卖方自己；同一买方在这个卖方处未结束的议价已达上限（默认 4 个）。议价按最近一张报价单算，超过 1 小时作废；议价表有总上限（默认 400），满了就挤掉最早的（先挤没被接受的） |
| `agora.counter` / `agora.walk` / `agora.accept` / `agora.funded` | 都带 `signed`：任务主人签名的 `{type: 同消息类型, target, task: 任务号, …}`（`counter` 里有 `price`，`funded` 里有 `escrowId`），nonce 只能用一次。不是主人签的、签的是别的任务或别的步骤、重放的，A2A 层一律回答 `TaskNotFound`（-32001），任务的状态和历史都不变 |
| `agora.quote`（回复） | **只有 `checkout`（卖方签名的报价单）有约束力。** `unitPrice`、`listPrice`、`final`、`accepted` 是没签名的提示。买方每一轮都验证报价单，按「报价单总价 ÷ 数量」算单价来议价，并核对买方、托管方、商品、数量、类型、推广链、币种、发货地区；付费信息还要求报价单里的 `contentHash` 等于 Offer 承诺的那个。对不上就 `agora.walk` |
| `agora.accept` | `checkoutMandate`、`openCheckoutMandate`：必须是对**最新那张**报价单的授权，且由这个买方的智能体密钥签出。不占库存；重复发送没有效果。授权链验不过或库存已经不够时任务转为 `REJECTED` |
| `agora.funded` | `escrowId`，以及订单的凭据 `checkout`（卖方签名的报价单）、`checkoutMandate`、`openCheckoutMandate`。可以发在议价任务上，也可以作为一条新请求单独发（卖方那边的任务已经过期、被挤掉或因重启丢失时）。卖方查托管方：这份合约确实为这张报价单存了钱，而且还没有交付记录。凭据齐全（之前接受过这张报价单，或随消息带来的授权链验得过）、这张报价单没履行过、有货，就先让托管方锁定合约（`agora.escrow.lock`），再扣库存、发货，返回 `COMPLETED` 和交付物；否则让托管方取消合约、全额退款，返回 `REJECTED`。付费内容只有在托管方已经记下交付证明之后才交给买方：登记不上时任务 `REJECTED`，买方稍后再问，或去托管方取。同一份合约只履行一次，同一个买方再问一次得到的是同一份交付物；一张报价单只履行一次。买方在交付之前、取回时间到来之前，每一轮都会把这条消息连同凭据单独再发一次 |

**托管**

| type | 规则 |
|---|---|
| `agora.escrow.open` | 新增必填字段 `checkoutMandate`、`openCheckoutMandate`：托管方自己验一遍委托人的结账授权链（见第 7 节），并记住委托人。一张报价单只有一份合约：未付款时重复开户返回同一个 `escrowId`，已付款或已结算则拒绝。报价单的数值不合规则（第 3 节）、或推广费率加托管费率超过 100% 的不开户。未付款的合约有总数上限（默认 20000），满了丢最早的；为已经丢掉的合约付的钱在 `agora.escrow.fund` 时原路退回 |
| `agora.escrow.fund` | 银行回执是付给本托管方的才处理，每张回执只处理一次。回执指向的合约存在且处于 `open`、金额和币种等于报价单总价、付款人就是开户时记下的委托人，则合约转为 `funded`，返回 `agora.escrow.funded {escrowId, reclaimableAt}`；否则把钱原路退回付款人，返回 `agora.escrow.fund_refused {reason, returned}`。托管方不留没有对应订单的钱 |
| `agora.escrow.status` | 返回里新增 `delivered`：托管方是否已经有这笔订单的交付证明 |
| `agora.escrow.lock`（新增） | `instruction`：卖方签名的 `agora.lock {escrowId}`，合约须处于 `funded`。返回 `agora.escrow.locked {deliverBy}`。卖方发货前调用：买方的取回时间变成「注资时刻和锁定时刻中较晚的一个 + `reclaim_after_s`」。一份合约只记第一次锁定，重复锁定不再往后延 |
| `agora.escrow.delivered`（新增） | `escrowId`、`proof`。实体商品的证明是承运方签名的签收回执（对应这张报价单，承运方须是托管方认可的）；信息商品的证明是卖方签名的内容本身，内容哈希必须等于报价单里承诺的。托管方记下交付时间并保存证明，返回 `agora.escrow.delivery_noted {claimableAt}`。此后买方不能再以「没收到」取回货款，只能凭证据提出争议 |
| `agora.escrow.collect`（新增） | `instruction`：买方签名的 `agora.collect {target: 托管方, escrowId}`，只能用一次。返回 `agora.escrow.proof {status, proof?, reclaimableAt?, settlement?}`：合约处于 `funded` 且有交付证明时带上证明（信息商品就是内容本身），卖方的答复在路上丢了，买方从这里取货；合约已经结算时带上结算（`settlement`），买方自己的放款答复丢了、或卖方在买方离线时申领了，买方从这里得知并入账 |
| `agora.escrow.reclaim`（新增） | `instruction`：买方签名的 `agora.reclaim {escrowId}`。合约处于 `funded`、没有交付记录、注资（卖方锁定过则从锁定时算）已满 `reclaim_after_s`（默认 24 小时）时全额退款，结算状态 `refunded`，理由 `not-delivered`（计入卖方的退款记录） |
| `agora.escrow.claim`（新增） | `instruction`：卖方签名的 `agora.claim {escrowId}`。合约处于 `funded`、有交付记录、交付已满 `claim_after_s`（默认 72 小时）而买方既没确认也没提出争议时，按正常放款分账，结算状态 `released`，理由 `delivered-unconfirmed` |
| `agora.escrow.cancel`（新增） | `instruction`：卖方签名的 `agora.cancel {escrowId, reason}`。只有报价单上的商家能取消，合约须处于 `open` 或 `funded`；已注资的全额退给付款人。返回 `agora.settlement`，状态为 `cancelled`。这种结算既不算成交也不算退款，不进入信誉统计 |
| `agora.escrow.release` | 商家应得的部分付给报价单里的 `payTo`（没有则付给商家 DID）。商家份额 = 总价 − 托管费 − 各级分佣；任何一份为负就拒绝放款 |
| 结算只发生一次 | `release` / `dispute` / `cancel` / `reclaim` / `claim` 对一份合约只有一个能生效：托管方在调用银行之前就把合约从 `funded` 移到 `settling`，银行失败才移回去 |

**物流**

| type | 规则 |
|---|---|
| `agora.ship` | 只有报价单上的商家能发货。承运方配置了 `confirm_delivery` 时，只有确认包裹真的交接了才签签收回执 |
| `agora.return` | 只有买方能退货；只对本承运方送达过的订单签退货回执，每单一次；配置了 `confirm_return` 时，只有确认包裹真的退回了才签。没配置这两个检查的承运方是照单签的，只适合演示（见 `docs/ARCHITECTURE.md` 第 16 节） |

### 2.2 发现与交易（消息一览；议价、托管、物流各行以 2.1a 的规则为准）

| type | 发给 | 主要字段 | 返回 |
|---|---|---|---|
| `agora.hello` | 任意 | `base` | `agora.hello.reply` |
| `agora.gossip` | 任意 | `from`, `peers[]`, `objects[]`（签名令牌） | `agora.gossip.reply`（同结构） |
| `agora.feed` | 生产者 | — | `agora.feed {offers[]}` |
| `agora.rfq` | 生产者 | `offer`, `endorsement?`, `signed` | Task `INPUT_REQUIRED` + `agora.quote {checkout, unitPrice, round, final, accepted, listPrice}`；不接单则为 `REJECTED`；免费信息直接拒绝（内容已在 Offer 里） |
| `agora.counter` | 同一任务 | `price`, `signed` | `INPUT_REQUIRED` + 新的 `agora.quote` |
| `agora.walk` | 同一任务 | `signed` | `REJECTED` |
| `agora.accept` | 同一任务 | `checkoutMandate`, `openCheckoutMandate`, `signed` | `INPUT_REQUIRED` + `agora.awaiting_funding {escrow, escrowUrl, checkout, amount}` |
| `agora.funded` | 同一任务，或单独一条请求 | `escrowId`, `checkout`, `checkoutMandate`, `openCheckoutMandate`, `signed` | `COMPLETED` + artifact `agora.fulfilment {kind, delivery 或 content}`；不履约时 `REJECTED`，托管已取消退款 |
| `agora.escrow.open` | 托管 | `checkout`, `checkoutMandate`, `openCheckoutMandate` | `agora.escrow.opened {escrowId, payTo, amount, currency}` |
| `agora.escrow.fund` | 托管 | `escrowId`, `receipt` | `agora.escrow.funded {reclaimableAt}` 或 `agora.escrow.fund_refused` |
| `agora.escrow.status` | 托管 | `escrowId` | `agora.escrow.status {status, checkoutHash, amount, delivered}` |
| `agora.escrow.lock` | 托管 | `instruction`（卖方签名） | `agora.escrow.locked {deliverBy}` |
| `agora.escrow.delivered` | 托管 | `escrowId`, `proof` | `agora.escrow.delivery_noted {claimableAt}` |
| `agora.escrow.collect` | 托管 | `instruction`（买方签名） | `agora.escrow.proof {status, proof?, reclaimableAt?, settlement?}` |
| `agora.escrow.reclaim` / `agora.escrow.claim` / `agora.escrow.cancel` | 托管 | `instruction`（买方 / 卖方 / 卖方签名） | `agora.settlement {settlement}` |
| `agora.escrow.release` | 托管 | `instruction`：签名的 `agora.release {escrowId}` | `agora.settlement {settlement}` |
| `agora.escrow.dispute` | 托管 | `instruction`：签名的 `agora.dispute {escrowId}`，`evidence` | `agora.settlement` 或 `agora.dispute.rejected` |
| `agora.pay` | 银行 | `openPaymentMandate`, `paymentMandate`, `reference`；金额必须为正，币种必须是银行的记账币种 | `agora.payment.receipt {receipt}` |
| `agora.transfer` | 银行 | `orders[]`：签名的 `agora.transfer-order {to, amount, currency, reference}`；金额必须为正，币种必须是银行的记账币种 | `agora.transfer.receipts` |
| `agora.balance` | 银行 | `instruction`：签名的 `{type:"agora.balance"}`，只返回签名者自己的余额 | `agora.balance {did, balance}` |
| `agora.ship` | 物流 | `order`：签名的 `agora.ship-order {checkout}` | `agora.delivery {delivery}` |
| `agora.return` | 物流 | `order`：签名的 `agora.return-order {checkout}` | `agora.delivery`（status=returned） |
| `agora.labels.query` | 标注方 | `subject` | `agora.labels {labels[]}` |

请求无效时（签名错误、越权、库存不足等）：如果已有任务，任务转为 `REJECTED`，状态消息里附 `agora.error`；没有任务就直接回复 `agora.error` 消息。JSON-RPC 层面的错误使用上表中的标准错误码。

## 3. 签名对象

全部是紧凑 JWS（`alg=EdDSA`，`kid`=签名者 did:key，`typ` 见下表）。`*Id` 等于去掉该字段后 payload 的 `sha256:` + JCS 哈希。

| typ | 签名者字段 | 主要字段 |
|---|---|---|
| `agora.offer+jws` | `producer` | `offerId`, `kind`(physical/information), `title`, `description`, `category`, `tags`, `price{amount,currency}`, `referral{bps,maxDepth}`, `createdAt`, `expiresAt`, `sku?`；实体另有 `inventory`, `shipping{regions,days}`；信息另有 `license`，免费带 `content`，付费带 `contentHash` 和 `teaser`。v0.3 新增可选字段：`minQuantity`（起订量，大于 1 即批发）、`trade`（这是别人生产用的投入，如原料、数据集，不给最终用户看）、`about{producer, category, score, offerId?, settlement?}`（仅信息 Offer：这是一篇对别人商品的评测，见第 8 节） |
| `agora.capability+jws`（v0.3） | `agent` | `capId`, `agentUrl`, `categories{品类: {kind, priceFrom, leadDays, madeToOrder, minQuantity, advises?, trade?}}`, `regions[]`, `issuedAt`, `expiresAt`（默认 72 小时）。供给卡：声明「我能供应什么」，是兴趣卡的镜像。品类超过 12 个、有效期超过 7 天、或 `issuedAt` 比现在晚 5 分钟以上的卡验证不通过（签发时间写在未来的卡会绕过有效期上限，还会挡住同一作者之后发的卡） |
| `agora.endorsement+jws` | `endorser` | `endorsementId`, `offerId`, 根节点带 `offer`(令牌)，非根节点带 `parent`(上级背书令牌), `comment?` |
| `agora.intent+jws` | `consumer` | `intentId`, `consumerUrl`, `text`, `kind`, `category`, `maxPrice`, `quantity`, `region`, `expiresAt` |
| `agora.interest+jws` | `agent` | `cardId`, `agentUrl`, `kinds[]`, `categories{品类: 权重}`, `avoid[]`, `priceMax{品类: 价格}`, `maxPerDay`, `region`, `disclosure`, `issuedAt`, `expiresAt`（默认 72 小时）；v0.3 新增 `maxQuantity`（一次最多买几件）和 `trade`（是否为自己的生产采购投入）：批发商和投入品卖家据此不去打扰只为自用而买的人 |
| `agora.feedback+jws` | `from` | `to`(被评价的生产者), `offerId`, `decision`(accept/reject/purchased), `reasons[]`（理由码，见第 5 节）, `at`；接收方核对 `to` 是自己，按令牌哈希去重；v0.3 起只计入自己推过或在查询里答复过这张 Offer 的智能体发来的反馈，同一智能体对同一张 Offer 的同一种 `decision` 只计一次 |
| `agora.checkout+jws` | `merchant` | `checkoutId`, `buyer`, `lineItems[]`, `shipping`, `total`, `escrow`, `referral{bps,chain[]}`, `contentHash`, `round`, `iat`, `exp`；v0.3 新增可选 `payTo`：商家应得部分的收款账户（两个驱动都开的智能体填它委托人的账户，收入和采购走同一个账户） |
| `agora.payment-receipt+jws` | `bank` | `transactionId`, `payer`, `payee`, `amount`, `reference` |
| `agora.delivery+jws` | `carrier` | `shipmentId`, `checkoutHash`, `merchant`, `buyer`, `status`(delivered/returned) |
| `agora.content+jws` | `producer` | `offerId`, `buyer`, `content`, `contentHash` |
| `agora.settlement+jws` | `escrow` | `escrowId`, `checkout`(令牌), `checkoutHash`, `merchant`, `buyer`, `offerIds[]`, `kind`, `category`, `amount`, `currency`, `status`(released/refunded/cancelled), `reason`（放款：`buyer-confirmed` / `delivered-unconfirmed`；退款：`returned` / `hash-mismatch` / `not-delivered`；取消：卖方给的理由）, `splits[]`, `escrowFee`, `at`。验证时除了签名，还要求签名人就是报价单里 `escrow` 字段指定的那个托管方（v0.3）：别的密钥没法给这张报价单出结算 |
| `agora.review+jws` | `reviewer` | `reviewId`, `settlement`(令牌，且必须以评价者为买家), `subject`, `rating` 1–5 |
| `agora.label+jws` | `labeler` | `labelId`, `subject`, `subjectType`, `label`(fraud/scam-risk/hash-mismatch/…), `severity`, `evidence[]`, `exp` |
| `agora.instruction+jws` | `by` | `type`，`nonce`，`at`，以及各自的字段；见第 4 节 |
| `ap2.mandate+jws` | `iss` | 见第 7 节 |

**数值规则（v0.3 第三轮验收后新增）。** 签名说明一个对象是谁写的，不说明里面的数字合理，所以 Offer 和报价单每次验证时都检查数值，不合规则的按验证失败处理：

| 对象 | 规则 |
|---|---|
| 通用 | 金额和价格是有限的数（不是 NaN、无穷大，也不是布尔值），不为负；数量是整数，不是布尔值 |
| Offer | `price.amount` 合规且带币种；`referral.bps` 在 0 到 5000 之间（最多把价格的一半许给推广人），`referral.maxDepth` 在 0 到 6 之间；实体商品的 `inventory` 是非负整数；`minQuantity`（如有）是 1 到 100 万之间的整数；`expiresAt` 不早于 `createdAt` |
| 报价单 | `lineItems` 非空，每行 `quantity` 是 1 到 100 万之间的整数、`unitPrice` 不为负；`total.amount` 为正且带币种；各行「单价 × 数量」之和加 `shipping.fee` 等于 `total.amount`（每行允许半分钱的舍入误差）；`referral.bps` 在 0 到 5000 之间，`referral.chain` 最多 6 级；有效期 `exp − iat` 大于 0、不超过 7200 秒。过了有效期之后用于结算和退货的报价单同样要过这些检查 |
| 支付授权 | 封闭支付授权的金额必须为正；开放支付授权里写了金额范围或预算的，范围和预算本身必须是合规的数，金额要落在其中 |
| 银行 | 只转正数金额；只认自己的记账币种（默认 USD） |

## 4. 签名指令

`agora.instruction+jws` 统一承载「某人要求做某事」：

| `type` | 签名者 | 字段 | 接收方检查 |
|---|---|---|---|
| `agora.proposal` | 生产者 | `target`, `offerId`, `pitch`, `intentId?` | 签名者 = Offer 的生产者；`target` = 自己；`offerId` 一致；nonce 未用过 |
| `agora.recommend` | 转发者 | `target`, `endorsementId`, `note` | 签名者 = 背书链末端；`target` = 自己；`endorsementId` 一致；nonce 未用过；签名者是朋友 |
| `agora.query` | 提问者 | `target`, `need{id,text,kind,category,maxPrice,attempts,quantity?,onlyProducer?}`, `region?`, `want?` | `target` = 自己；nonce 未用过（一个身份只记一次）；朋友端只回答朋友；按单生产对同一提问者同一品类每天试一次，同一品类每天最多做 6 批 |
| `agora.friend` | 消费者 | `target`, `rpcUrl` | `target` = 自己；nonce 未用过 |
| `agora.follow` | 消费者 | `target`, `rpcUrl` | `target` = 自己 |
| `agora.balance` | 账户持有人 | — | 只返回签名者自己的余额 |
| `agora.rfq`（v0.3） | 买方 | `target`, `offerId`, `quantity`, `region`, `escrows[]` | `target` = 自己；`offerId` 与所附 Offer 一致；nonce 未用过。签名者成为议价任务的主人 |
| `agora.counter` / `agora.walk` / `agora.accept` / `agora.funded`（v0.3） | 买方 | `target`, `task`, 以及该步骤的字段（`price` / `escrowId`） | 签名者 = 任务主人；`target` = 自己；`task` = 这个任务；类型 = 消息类型；nonce 未用过。`agora.funded` 单独发时没有 `task`，改为要求签名者 = 报价单上的买方 |
| `agora.release` / `agora.dispute` / `agora.reclaim`（v0.3） | 买家 | `escrowId` | 签名者是该托管的买家 |
| `agora.collect`（v0.3） | 买家 | `target`（托管方）, `escrowId` | 签名者是该托管的买家；`target` = 自己；nonce 未用过 |
| `agora.cancel` / `agora.claim` / `agora.lock`（v0.3） | 商家 | `escrowId`, `reason?` | 签名者是该托管报价单上的商家；合约尚未结算（`lock` 和 `claim` 要求已注资） |
| `agora.ship-order` / `agora.return-order` | 商家 / 买家 | `checkout` | 发货单须由报价单上的商家签名，退货单须由买家签名 |
| `agora.transfer-order` | 托管方 | `to`, `amount`, `currency`, `reference` | 签名者即付款方；nonce 未用过；金额为正、币种是银行的记账币种；余额充足 |

所有指令都带 `at`，超过 3600 秒的一律拒绝，比接收方的时钟晚 300 秒以上的也拒绝（写着未来时间的指令会一直「不过期」，等 nonce 记录被清掉之后可以重放）；需要防重放的指令由接收方记住用过的 `nonce`。

## 5. 理由码与披露级别

签名反馈里的理由码（`REASONS`）：

| 理由码 | 含义 | 何时给出 |
|---|---|---|
| `need-match` | 符合一个当前需求 | 为需求购买时 |
| `relevant` | 符合用户兴趣 | 放行展示时 |
| `off-topic` | 与用户兴趣不符 | 决策时 |
| `disliked-category` | 用户说过不要这个品类 | 决策时（硬性） |
| `too-expensive` | 超过用户的价格上限 | 决策时 |
| `low-trust` | 生产者的已验证记录太差 | 决策时（硬性） |
| `unsafe` | 订阅的标注方或安全规则判为不安全 | 决策时（硬性） |
| `attention-budget` | 相关，但本轮注意力额度已用完 | 决策时 |
| `not-shippable` | 不发货到用户地区 | 决策时（硬性） |
| `duplicate` | 已经决定过 | 收件时 |
| `rate-limit` | 超过兴趣卡上声明的每日上限 | 收件时 |
| `blocked` | 生产者已被屏蔽 | 收件时 |
| `unsolicited` | 用户选择私密披露，未订阅且不是求购响应 | 收件时 |
| `min-quantity`（v0.3） | 只按批卖，起订量超过对方一次买的量 | 决策时（硬性） |

披露级别（`DISCLOSURE`）：

| 级别 | 卡片内容 | 传播 |
|---|---|---|
| `public` | 前 4 个品类，权重粗化到 0.1 | 发给订阅的生产者和朋友，并经 gossip 扩散 |
| `subscribers` | 前 8 个品类，权重保留两位小数 | 只发给订阅的生产者和朋友；gossip 不转发 |
| `private` | 不发卡 | 只经求购表达需求；未订阅生产者的提议收件即拒（`unsolicited`） |

## 6. gossip

可经 gossip 交换的对象：Offer、背书、结算、评价、标签、求购、供给卡（v0.3），以及 `disclosure = public` 的兴趣卡。每个智能体按「对端 × 对象类型」记录水位，每次每类最多发 40 个对方没收到的对象；收到后逐个验签，按令牌哈希去重。

## 7. AP2 v0.2 授权链

依据 [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) @ `e1ea56d`，`docs/ap2/specification.md` 和 `code/sdk/schemas/ap2/*.json`。

| 授权 | `vct` | 签名者 | 字段 |
|---|---|---|---|
| 开放结账授权 | `mandate.checkout.open.1` | 用户 | `constraints`: `checkout.line_items{items[{kind?,category?,maxQuantity}]}`、`checkout.allowed_merchants?`；`cnf{kid: 智能体DID}` |
| 开放支付授权 | `mandate.payment.open.1` | 用户 | `constraints`: `payment.amount_range{min,max}`、`payment.budget{max}`、`payment.allowed_payees?`；`cnf`；`payment_instrument{holder}` |
| 封闭结账授权 | `mandate.checkout.1` | 智能体 | `checkout_jwt`(商家签名的报价单), `checkout_hash` |
| 封闭支付授权 | `mandate.payment.1` | 智能体 | `transaction_id`(=escrowId), `payee{did}`, `payment_amount`, `payment_instrument` |

这里对应 AP2 的「用户不在场（Human Not Present）」模式：校验方拿到的始终是封闭授权，加上用来授权该智能体公钥的开放授权。消费者智能体的开放支付授权只允许付给它信任的托管方。

**智能体拿到的是授权，不是私钥（v0.3 改动）。** 两份开放授权由委托人签好后交给智能体（`ConsumerAgent(mandates=(开放结账授权, 开放支付授权))`，续期用 `grant()`）；`grant` 要求两份授权出自同一个委托人、`cnf` 指向这个智能体。智能体对象上不再有委托人的私钥。

**谁来执行（v0.3 改动）。** v0.2 里结账授权（买什么、买几件、向谁买）只由卖方在 `agora.accept` 时检查；卖方如果和被攻破的买方智能体串通，这道检查就没了。v0.3 让托管方在 `agora.escrow.open` 时再独立验一遍同一条授权链，并要求付款人就是签发授权的委托人。被攻破的智能体可以自己给自己签一份开放结账授权（签发人是它自己），但真正出钱的是委托人的账户，付款人和授权签发人对不上，托管方会把钱原路退回。支付授权（单笔上限、累计预算、收款方只能是托管方）仍由银行执行。银行另外要求每笔支付的金额为正：一份不写金额范围的开放支付授权并不等于「什么金额都行」，负数金额等于反方向转账。

**按用途签授权。** 开放结账授权的 `line_items` 可以逐品类列出：仿真里制造商的授权只允许买它声明的原料品类（每单最多 80 件），媒体的授权只允许买它用的数据品类；个人的授权是「任意实体商品最多 2 件、信息 1 件」。

与 AP2 的偏差：

1. 用紧凑 JWS 代替 SD-JWT VC，因此没有选择性披露。
2. `cnf` 用 `{kid: did}` 代替 JWK。
3. AP2 要求开放授权单次使用、被拒才能再出示；这里 `payment.budget` 改为按累计额度执行，由银行按开放授权 ID 记账。
4. 角色合并：银行同时担任 Credential Provider 和 Merchant Payment Processor；用户的私钥担任 Trusted Surface。
5. 扩展 URI 用 `urn:agora:ext:ap2-mandates:v0.2`，没有使用 AP2 官方 URI，因为第 1–3 点并不完全符合 AP2。

## 8. 评测与证据（v0.3）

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

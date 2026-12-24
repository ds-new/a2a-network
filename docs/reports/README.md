# 子智能体的原始报告

这些是验收和结果分析智能体交回的报告，原样保存。（第十三次起用英文写，因为这两个智能体是用英文做的全部工作。）它们是资料，不是结论：每一条怎么处理由负责人决定，记在 `docs/DESIGN-v0.3.md`。报告里的 `/tmp/...`、`/home/claude/work/...` 路径是当时的工作目录，不在仓库里；其中的复现脚本已经改写成 `tests/` 下的回归测试。

| 文件 | 内容 | 对应的处理记录 |
|---|---|---|
| （无文件） | 第一轮验收：报告是直接交回的消息，没有落成文件 | `docs/DESIGN-v0.3.md` 第 4 节 |
| `verify-round2.md` | 第二轮验收：攻击第一轮的修复 | 第 5 节 |
| `verify-round3.md` | 第三轮验收：攻击第二轮新增的机制 | 第 6 节 |
| `verify-round4.md` | 第四轮验收：攻击第三轮的修复 | 第 7 节 |
| `analysis.md` | 结果分析：核对 README 的结论，判断与改进建议 | 第 8 节 |
| `v0.4-verification.md` | v0.4 第一次验收：39 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.4.md` 第 8 节 |
| `v0.4-verification-2.md` | v0.4 第二次验收：攻击第一次的修复和之后写的代码，30 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.4.md` 第 8 节 |
| `v0.4-verification-3.md` | v0.4 第三次验收：攻击第二次的修复和之后写的代码，18 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.4.md` 第 8 节 |
| `v0.4-verification-4.md` | v0.4 第四次验收：只查同时发生的事，和第三次之后写的代码，8 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.4.md` 第 7.3、8 节 |
| `v0.4-verification-5.md` | v0.4 第五次验收：查第四次之后的修复，8 个问题；改在 v0.5 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.5-verification-6.md` | 第六次验收：查这一版的新代码，7 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.5-verification-7.md` | 第七次验收：只查第六次之后的修复，12 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.5-verification-8.md` | 第八次验收：只查第七次之后的修复，16 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.5-verification-9.md` | 第九次验收：只查第八次之后的修复，13 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.5-verification-10.md` | 第十次验收：查第九次之后的修复，和一直没有人走到的地方，14 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.5-verification-11.md` | 第十一次验收：查第十次之后的修复，和几十天的时间、浏览器里的网页、断电，17 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.5-verification-12.md` | 第十二次验收：查第十一次之后的改动，和离开一个月到两个月，12 个问题 | 同一个文件的前半部分；`docs/DESIGN-v0.5.md` 第 5 节 |
| `v0.6-verification-13a.md` | 第十三次验收（甲）：查 v0.6 的新代码，22 个问题 | `docs/DESIGN-v0.7.md` 第 2 节 |
| `v0.6-verification-13b.md` | 第十三次验收（乙）：查 v0.6 的实验和结论，4 条结论不成立 | `docs/DESIGN-v0.7.md` 第 3 节 |
| `v0.7-verification-14.md` | 第十四次验收：查 v0.7 的新代码，2 个严重、3 个中等 | `docs/DESIGN-v0.7.md` 第 9 节 |
| `v0.7-verification-15a.md` | 第十五次验收（甲，冻结之后）：查最终代码和文档，4 个要紧的（钱和货两处） | `docs/DESIGN-v0.7.md` 第 10 节 |
| `v0.7-verification-15b.md` | 第十五次验收（乙，冻结之后）：查 v0.7 的实验和结论，3 条说法站不住 | `docs/DESIGN-v0.7.md` 第 10 节 |
| `v0.8-verification-16a.md` | 第十六次验收：查 v0.8 的前半，8 个严重、10 个中等、3 个轻微 | `docs/DESIGN-v0.8.md` 第 9 节 |
| `v0.8-verification-17a.md` | 第十七次验收：查第十六次的修复和 v0.8 的后半，4 个严重、10 个中等、10 个轻微 | `docs/DESIGN-v0.8.md` 第 9 节 |
| `v0.8-verification-18a.md` | 第十八次验收：查第十七次的修复，2 个严重、8 个中等、13 个轻微 | `docs/DESIGN-v0.8.md` 第 9 节 |
| `v0.8-verification-19a.md` | 第十九次验收：查第十八次的修复，1 个严重、2 个中等、3 个轻微 | `docs/DESIGN-v0.8.md` 第 9 节 |
| `v0.8-verification-20a.md` | 第二十次验收：查第十九次的修复，没有严重的，3 个中等、3 个轻微 | `docs/DESIGN-v0.8.md` 第 9 节 |
| `v0.6-worker.md` | v0.6 里答题的 Opus 5.6 子智能体看到的全部文字 | — |
| `v0.7-worker.md` | v0.7 的同一份（端口、名字和上限不同） | — |
| `v0.8-worker.md` | v0.8 的同一份 | — |

第四轮报告里有一处笔误：它写种子 7 的 `passed_between_bad_actors` 为 0，实际是 67.67（串通的评测方买下假货商的两件货）；`paid_out_to_bad_actors` 为 0 是对的。

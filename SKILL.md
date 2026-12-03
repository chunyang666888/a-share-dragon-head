---
name: a-share-dragon-head
description: A股沪深主板唯一真龙头战法全栈实战系统(v3.5)。废除滞后的散户人气热榜, 内置三层自动化选手言论抓取引擎(自动检索并提取YouTube全能的野人哥/大胡子直播间连麦派/AnthonyGao私募龙虎榜/金蛋联动复盘最新视频语音字幕 + 全网精准切片深读 + 云端浏览器直连兜底), 结合涨停梯队、龙虎榜、公告排雷、八合一定量脚本(含T+X滑窗卡异动倒计时与动态仓位)、缩量分歧日不出手硬过滤及两大高胜率套利模式。当用户要求找市场唯一龙头、早晚盘复盘、09:25竞价点评、判断今日是否该出手、卡异动测算或回撤仓位指导时触发。
allowed-tools: google execute_bash youtube_mcp
---
# A-Share Sole Dragon-Head Trading System (v3.5)

本技能是一套面向 A 股沪深主板选手的"只做市场唯一真龙头"全栈实战与风控系统。核心原则: **彻底弃用滞后的散户人气热榜**, 自动通过 **YouTube 实战派频道语音字幕提取 + 全网精准切片深读 + 涨停梯队/龙虎榜/公告硬数据** 三层流水线锁定实战派共识与真实总龙, 先用缩量分歧日不出手硬过滤判定可操作性, 再用八合一定量脚本执行高胜率套利模式并严控回撤。

## When to Use

- 自动抓取野人哥、大胡子连麦派、私募龙虎榜复盘等实战派选手最新口播观点并做交叉验证
- 判断当日是否适合出手(识别缩量分歧日、量化电风扇轮动与空仓防守窗口)
- 生成早盘 07:00 或晚间 20:00 主板龙头自选池(表A实盘池 + 表B风向标, 严格按非控异动绝对龙头优先排序)
- 在 09:25 集合竞价后按定量竞价/封单模型点评表A/表B成色、-5% 熔断淘汰与开盘指令
- 测算 T+X 滑窗 10 日/30 日严重异常波动(卡异动)倒计时、动态回撤仓位与首阴5日线/2-3板换手套利买点

## Hard Rules (Non-Negotiable)

1. **废除散户热榜, 自动化直抓实战派龙头选手言论(v3.5)**: **严禁用东财/同花顺散户人气热榜选股**。每次早晚盘复盘或选股, 必须按 `references/web-clue-mining.md` 自动并行执行: (a) 调用 `youtube_mcp:search` + `youtube_mcp:get_video_transcript` 直抓 **全能的野人哥**、**大胡子直播间(野人哥/摇头哥/阿笑哥/863哥)**、**AnthonyGao(私募龙虎榜复盘)**、**金蛋A股联动复盘** 的最新口播字幕; (b) `google:search` + `google:browse` 深读精准切片、财联社涨停梯队、龙虎榜与晚间公告; (c) 必要时用云端浏览器直连原站。所有选手点名标的必须经龙虎榜/公告/异动硬过滤后才准入表A。
2. **只看唯一真龙与最高位断板活口、铁血剔除中位跟风**: 表A只放三类核心: (a) 实战派公认主线总龙; (b) 当前最高连板身位换手龙; (c) 当日抗住换手未核死跌停的最高位首次断板活口。坚决剔除中位跟风补涨、量化平铺一日游首板、无换手缩量庄股及笨重伪中军。
3. **标的绝对红线**: 仅限沪深主板非 ST 个股(`60`/`00` 开头), 严格剔除创业板(`30`)、科创板(`68`)、北交所(`8`/`4`/`92`)及所有 ST 股; **不设 25 元股价上限**。
4. **主线分歧日豁免 + 反向高潮预警**: 当主线处于分歧日但总龙强承接独活时, 适用`--divergence-day`豁免; 若全网大V口径一边倒狂吹一致高潮, 反向触发次日高开低走兑现警报。
5. **严格分表与表A强制排序铁律**:
   - **表A(0-3只, 强周期最多5只)**: **不需要控异动的绝对龙头(10日偏离空间充足)必须排在表A第一位, 需控异动或逼近异动线的标的必须排在表A末位**。
   - **表B(1-2只, 纯情绪风向标, 只看不买)**: 仅放缩量一字买不到的空间板、已触发/逼近严重异动红线或高位退潮核按钮标的, 严禁买入或翘板。
6. **缩量分歧日不出手硬过滤 + 两大高胜率套利 + 熔断冷却**:
   - 高潮次日若两市成交额萎缩超 `1500亿`/`>10%`, 且主线前排炸板/断板净流出超 `5亿`、量化推动冷门轮动支线时, 当日严禁追高或跟风新轮动。
   - `09:25` 低开超 `-5%` 直接熔断淘汰; 严禁低开脉冲 `+7%` 不封板追高; 严禁跌停翘板; 单笔大面当日冷却不开新仓, 连亏 2 笔仓位减半, 单月回撤触及 `10%` 强制空仓。
   - 近期优先执行两大套利模式: **(1) 高辨识度总龙「首阴/急跌回踩 5 日线」反核低吸**; **(2) 机构+北向+一线游资三方共振主线「2-3 板换手卡位」**(早进早出, 5-6 板缩量分歧兑现)。

## Core Workflow

### Step 1: 自动化直抓实战派选手字幕 + 情绪周期定量打分
先按 `references/web-clue-mining.md` 并行检索并提取 YouTube 实战派频道最新字幕与当日盘面硬数据, 调用 `scripts/dragon_calc.py sentiment` 与 `position_plan` 锁定当日可出手程度与仓位上限(排查是否触发缩量分歧日硬过滤)。

### Step 2: 唯一龙头三方互证、自动分池与卡异动排序
对照 `references/sole-leader-and-buy-points.md` 与 `references/longhubang-and-yidong.md`, 调用 `scripts/dragon_calc.py leader_score`、`five_dim_score` 与 `yidong` (含 `--closes10` T+X 滑窗倒计时), 将不需要控异动的绝对龙头置顶表A, 逼近异动线的置后。

### Step 3: 确定性定量测算(八合一脚本)
```bash
python3 scripts/dragon_calc.py sentiment --lu 88 --ld 5 --bomb 23.0 --promo 16.67 --max-board 6
python3 scripts/dragon_calc.py leader_score --symbol 深圳华强 --turnover 18.5 --buzz-level top --is-top-leader --inst-net-buy --divergence-day
python3 scripts/dragon_calc.py five_dim_score --symbol 深圳华强 --sentiment 22 --status 24 --tech 17 --chip 13 --fundamental 9
python3 scripts/dragon_calc.py position_plan --month-dd 2.0 --consec-losses 0 --sentiment-score 72
python3 scripts/dragon_calc.py yidong --market sz --base10 15.00 --close 23.72 --idx10 -1.5 --closes10 16.5,18.15,19.97,21.97,23.72
python3 scripts/dragon_calc.py levels --close 20.13 --cost 20.58 --closes5 21.10,21.40,20.70,22.37,20.13
python3 scripts/dragon_calc.py auction --prev-close 20.13 --open-price 19.60 --prev-amt 38.97 --auction-amt 1.50
python3 scripts/dragon_calc.py seal --seal-amt 3.5 --turnover-amt 15.0
```

### Step 4: 按时段 SOP 与套利模式输出指令
对照 `references/execution-playbook.md`、`references/l2-orderbook-and-intraday-micro.md` 与 `references/sell-and-drawdown.md` 输出对应时段可执行指令与同花顺纯代码框。

## Reference Files

- `references/web-clue-mining.md`: **v3.5 升级** -- 废除散户热榜, 三层自动化抓取野人哥等实战派选手最新口播字幕与全网切片。
- `references/execution-playbook.md`: 全时段 SOP(`07:00`/`09:25`/`09:30`/`09:45`/`14:30`/`20:00`)、缩量分歧日不出手硬过滤、两大高胜率套利模式及防卖飞矩阵。
- `references/longhubang-and-yidong.md`: 龙虎榜首次断板辨妖、沪深主板(`000002`/`399107`)严重异常波动精确规则、T+X 滑窗倒计时与表A强制排序铁律。
- `references/sole-leader-and-buy-points.md`: 唯一真龙四维锁定、实战派选手共识优先定龙头、主线分歧日豁免与六大买点。
- `references/l2-orderbook-and-intraday-micro.md`: 集合竞价假单陷阱、L2 盘口扫板/托压单与分时尖底 V 型承接。
- `references/second-wave-and-five-dim.md`: 退学派龙回头二波五条硬筛与五维 15 项 100 分制评分体系。
- `references/chip-and-index-resonance.md`: 筹码峰洗盘/派发识别与指数情绪四维共振矩阵。
- `references/quant-counter-and-sentiment.md`: 量化时代收割反制铁律与情绪周期 0-100 五维打分。
- `references/sell-and-drawdown.md`: 龙头六大逃顶卖点与动态回撤阶梯控仓。
- `references/advanced-tape-and-cycle.md`: 封单成交比、同身位分离确认与高低切换。
- `references/youzi-classics.md`: 游资典籍心法与散户反面清单。

## Gotchas

- **严禁把旧视频当成今日复盘**: 必须核对视频发布与标题日期。
- **热榜没有用, 绝不用散户人气热榜选股**。
- **缩量分歧日宁可空仓, 绝不追高量化电风扇轮动跟风**。
- **表A必须按非控异动绝对龙头优先排序, 逼近异动红线标的置后**。
- **09:15-09:20 虚拟涨停不算数, 严禁输出投资承诺("必涨"、"稳赚"等)**。

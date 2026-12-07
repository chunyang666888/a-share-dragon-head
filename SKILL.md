---
name: a-share-dragon-head
description: A股沪深主板唯一真龙头战法全栈实战系统(v4.5)。废除滞后的散户人气热榜, 内置三层自动化选手言论抓取引擎(8大YouTube实战派博主(野人哥/大胡子连麦派/AnthonyGao/90秒公司档案/928先生/金蛋/贾大师/曾令凯) + 财联社焦点复盘语音字幕 + 全网精准切片深读 + 云端浏览器直连兜底), 新增实时盘面抓取引擎(google:browse直读电报/个股页 + web_browser_agent强抓动态SPA分时/五档封单/两市实时量能)、09:25集合竞价弱转强研判、盘中实时拉取信息选股引擎(09:30-15:00抓财联社电报+新浪五档盘口现场九维选股)与盘中即时提问直给结论模式, 结合九维专业选股矩阵 + 未涨停先手潜伏反包模型 + 缩量期纯首板淘汰 + 多空三方辩论与T+1验证闭环、八合一定量脚本(T+X滑窗卡异动与动态仓位)、五大稳健防大面龙头战法 + 10日回测实证三红线(10日<75%/30日<150%双窗口拦截、非一级主线禁追弱转强、分歧低吸优先于高开弱转强)与六大亏钱禁区保命铁律。当用户要求找市场唯一龙头、早晚盘复盘、09:25集合竞价弱转强、盘中实时抓盘面或随时提问个股/异动消息时触发。
allowed-tools: google execute_bash youtube_mcp web_browser_agent
---
# A-Share Sole Dragon-Head Trading System (v4.5)

本技能是一套面向 A 股沪深主板选手的"只做市场唯一真龙头"全栈实战与风控系统。核心原则: **彻底弃用滞后的散户人气热榜**, 自动通过 **YouTube 实战派频道语音字幕提取 + 实时盘面抓取(`google:browse`/`web_browser_agent`) + 盘中实时快讯秒抓** 锁定实战派共识与实时盘口, 支持 **`09:25` 集合竞价弱转强定量研判** 与 **盘中随时提问直给结论**, 结合缩量分歧日不出手硬过滤、八合一定量脚本与两大高胜率套利模式严控回撤。

## When to Use

- **盘中实时拉取信息选股(`09:30-15:00`)**: 现场抓取财联社实时电报突发催化与新浪财经五档盘口, 结合大盘温度与九维过滤现场输出 0-3 只可买/低吸标的(宁缺毋滥)
- 盘中(`09:30-15:00`)实时抓取大盘量能/个股分时五档封单与近1小时快讯, 对个股/板块异动提问直接给结论
- 在 `09:25` 集合竞价结束瞬间及时抓取并分析表A/表B及持仓股的弱转强成色与开盘 3 分钟指令
- 自动抓取野人哥、大胡子连麦派、私募龙虎榜复盘等实战派选手最新口播观点并做交叉验证
- 判断当日是否适合出手(识别缩量分歧日、量化电风扇轮动与空仓防守窗口)
- 生成早盘 07:00 或晚间 20:00 主板龙头自选池(表A实盘池 + 表B风向标, 严格按非控异动绝对龙头优先排序)

## Hard Rules (Non-Negotiable)

1. **废除散户热榜, 自动化直抓实战派言论与实时盘面(v4.5)**: **严禁用东财/同花顺散户人气热榜选股**。早晚盘自动按 `references/web-clue-mining.md` 调用 `youtube_mcp` 提取野人哥、大胡子连麦派、AnthonyGao、90秒公司档案、金蛋复盘口播字幕; 盘中(`09:25` 竞价及 `09:30-15:00`)必须用 `google:browse` 直读实时快讯与行情页, 若遇动态 SPA 盘口(分时/五档/封单/实时成交额)静态抓取不到, 按 `system:web-browsing-v2` 调用 `web_browser_agent:actuate` 实时读取, 并严格核对报价时间戳。
2. **盘中即时提问直给结论铁律**: 盘中提问必须在首行直接给出 **【能买 / 轻仓低吸 / 严禁追高 / 持有或立即止损】** 四选一明确结论, 再附实时盘面(现价/均价/封单/净流入)、突发消息真伪与精确到分的触发价/止损价。
3. **09:25 集合竞价弱转强实时研判铁律**: 早于 `09:25` BJT 严禁编造竞价价格; 一过 `09:25` 立即抓开盘价与竞价额调用 `scripts/dragon_calc.py auction`。只有昨日真"弱"(断板/炸板/深水/跌停) + 高开 `+2%~+6%`(跌停反核 `>=0%`) + 竞价量比 `>=3%` + `09:20-09:25` 无跳水撤单 + 表B无 `-6%` 核按钮方达标; 量比 `<3%` 定性为缩量诱多, 低开 `<= -5%` 直接熔断拉黑。
4. **每日必标【今日市场总龙】 + 九维选股溯源、严守沪深主板红线**: 无论是早盘 07:00、09:25 竞价还是晚盘 20:00 复盘, 必须在开头醒目位置明确指出唯一的**【今日/明日市场总龙】**(区分实盘可买总龙 vs 若总龙一字买不到则注明情绪总龙+实盘换手替身总龙)。每次筛选表A或盘中选股必须经过 `references/multi-dim-stock-picking.md` 九维交叉验证, 并公开每只标的的**筛选溯源**与**客观减分项**。 每次筛选表A或盘中选股必须经过 `references/multi-dim-stock-picking.md` 九维交叉验证(含大宗折价/减持暗雷/公告证伪/8大博主共识与反向高潮预警)，并公开每只标的的**筛选溯源**与**客观减分项**。 表A(0-5只)只放实战派公认主线总龙、最高连板换手龙及最高位首次断板活口, **不需要控异动的绝对龙头排首位, 需控异动排末位**; 表B(1-2只, 只看不买)。仅限沪深主板非 ST(`60`/`00`), 不设 25 元股价上限。
5. **缩量分歧日不出手硬过滤 + 两大高胜率套利 + 熔断冷却**: 缩量超 `1500亿` 且主线前排断板流出超 `5亿`、量化轮动冷门支线时不出手; 单笔大面当日冷却, 连亏 2 笔减半, 月回撤 `10%` 强制空仓; 聚焦「首阴/急跌回踩 5 日线反核低吸」与「三方共振 2-3 板换手卡位」。

## Core Workflow

### Step 1: 按时段分流触发实时抓取
- **盘中随时提问(`09:30-15:00`)**: 立即按 `references/web-clue-mining.md` 实时抓盘面(`google:browse` + 必要时 `web_browser_agent:actuate`)与近 1 小时实时快讯, 跑 `levels`/`yidong` 后三段式直给结论。
- **`09:25` 竞价后**: 实时抓开盘价与竞价额跑 `auction`, 输出四象限开盘指令。
- **早晚盘(`07:00`/`20:00`)**: 提取 YouTube 实战派字幕 + 涨停梯队/龙虎榜/公告, 跑 `sentiment`/`leader_score`/`five_dim_score`/`yidong`/`position_plan` 输出表A/表B。

### Step 2: 确定性定量测算(八合一脚本)
```bash
python3 scripts/dragon_calc.py sentiment --lu 88 --ld 5 --bomb 23.0 --promo 16.67 --max-board 6
python3 scripts/dragon_calc.py leader_score --symbol 深圳华强 --turnover 12.65 --buzz-level top --is-top-leader --inst-net-buy --divergence-day
python3 scripts/dragon_calc.py auction --prev-close 30.88 --open-price 31.80 --prev-amt 100.0 --auction-amt 3.60 --prev-status break --sector-strong
python3 scripts/dragon_calc.py yidong --market sz --base10 15.00 --close 26.09 --idx10 -1.5 --closes10 18.5,20.1,21.8,23.72,26.09
python3 scripts/dragon_calc.py levels --close 20.13 --cost 20.58 --closes5 21.10,21.40,20.70,22.37,20.13
```

## Reference Files

- `references/zero-blowup-dragon-playbook.md`: **v4.5 新增** -- 五大稳健防大面龙头战法(节点龙/首阴边界/缩倍量龙回头/真假卡异动/未涨停先手)与六大亏钱禁区、保命仓位总纲。
- `references/multi-dim-stock-picking.md`: **v4.5 升级** -- 九维专业选股与排雷过滤矩阵、题材三级定性及选股溯源与客观减分项规范。
- `references/web-clue-mining.md`: **v4.5 升级** -- 实时抓取盘面引擎(`google:browse` + `web_browser_agent` 强抓动态分时五档封单) + 三层自动化实战派选手字幕抓取。
- `references/l2-orderbook-and-intraday-micro.md`: 09:25 集合竞价弱转强五大标准、盘中即时提问直给结论模式与 L2 盘口信号。
- `references/execution-playbook.md`: 全时段 SOP、盘中即时结论 SOP、缩量分歧日不出手硬过滤与两大高胜率套利模式。
- `references/longhubang-and-yidong.md`: 龙虎榜首次断板辨妖、沪深主板(`000002`/`399107`)严重异常波动精确规则与 T+X 滑窗倒计时。
- `references/sole-leader-and-buy-points.md`: 唯一真龙四维锁定、实战派选手共识优先定龙头、主线分歧日豁免与六大买点。
- `references/second-wave-and-five-dim.md`: 退学派龙回头二波五条硬筛与五维 15 项 100 分制评分体系。
- `references/chip-and-index-resonance.md`: 筹码峰洗盘/派发识别与指数情绪四维共振矩阵。
- `references/quant-counter-and-sentiment.md`: 量化时代收割反制铁律与情绪周期 0-100 五维打分。
- `references/sell-and-drawdown.md`: 龙头六大逃顶卖点与动态回撤阶梯控仓。
- `references/advanced-tape-and-cycle.md`: 封单成交比、同身位分离确认与高低切换。
- `references/youzi-classics.md`: 游资典籍心法与散户反面清单。

## Gotchas

- **严禁把昨日收盘或延迟缓存当成实时盘面**: 必须核对报价时间(`HH:MM`), 静态页抓不到动态五档分时时调用云端浏览器。
- **盘中提问必须先给明确结论, 严禁长篇大论绕圈子**; **严禁在 09:25 前编造竞价价格**。
- **严禁把旧视频当成今日复盘, 热榜没有用**。

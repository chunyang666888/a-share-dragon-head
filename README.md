# a-share-dragon-head (A股沪深主板唯一真龙头战法 Skill · v7.7)

[![Version: v7.7](https://img.shields.io/badge/Version-v7.7-red.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-green.svg)](scripts/dragon_calc.py)
[![Agent Skill](https://img.shields.io/badge/Format-Agent%20SKILL.md-orange.svg)](SKILL.md)

一套面向 **A 股沪深主板（`60`/`00` 非 ST，不设 25 元上限）** 的「唯一真龙头」实战 AI Agent Skill（**v7.7 · 顶级游资心法打分主轴版**）。采用四层一体化决策引擎：**L1 宏观门控 → L2 动态主线强度与题材逻辑 → L3 热榜前 100 宽扫 + 四引擎严选（剔除孤立单板）+ 游资六维共振硬打分 + 暗雷 3 项必检 + 多空对抗辩论 → L4 一屏决策仪表盘**，配套 **13 份参考手册、8 合 1 确定性计算脚本、零成本 GitHub Actions 多源实时快照脚本**，实现从早晚盘复盘、`09:25` 竞价点评、盘中找机会、游资六维打分排序、筹码诊断、热门股快拆到机械风控的闭环。

> **核心口诀**：**主线板块、逻辑硬核、换手龙头、分歧低吸、触线即砍**
> **底层铁律**：**买入机会，卖出风险，只看对错不看成本**（养家）；**绝不向下摊平亏损头寸**（利弗莫尔）；收益高度右偏，翻倍靠连抓主线龙头波段复利 + 铁血截断亏损，亏损单不过夜。

## 四层决策引擎总览 (v7.7)

| 层级 | 核心机制 | 关键阈值与硬约束 |
| :--- | :--- | :--- |
| **L1 宏观门控** | 判定三态决定总仓位上限 | 多头进攻 `60–80%` / 震荡轮动 `30–50%` / 防守 `0–20%` 或空仓（普跌 `>3800`、炸板率 `>=35%` 或表B `09:25 ≤-6%` 亮红灯） |
| **L2 动态主线与逻辑** | 量化三门槛 + 情绪四阶段 + 催化分级 + 受益实锤度 + 预期差 | 板块涨幅 `>3%` + 涨停 `>=3` 只 + 有连板龙头；标明 `[业绩/订单实锤]` / `[业务直接映射]` / `[纯蹭概念]` 及 `Expectations Risk` |
| **L3 宽扫 + 游资六维打分** | 热榜前 100 宽扫 → 四引擎严选（分支突破 / 总龙分歧低吸 / 一进二 / 断板老妖趋势反包）+ 游资六维共振硬打分 | **硬门槛：剔除短期仅 `1` 个涨停的孤立首板**，表A 只收 `>=2` 连板或近 10 日多板检验的换手真龙 / 断板反包核心（一进二默认关闭）；**`>=75` 分**入表A、`70–74` 分仅单列观察位、**`<70` 分一票否决**；表A 严格 `0–3` 只（宁可空仓）且按总分硬排序；必过 **A股暗雷 3 项必检** + **2 条最致命空头反驳** + **1 句 First Rejection** |
| **L4 一屏风控与输出** | 一票否决汇总 + 持仓/空仓分离指导 | 剔除孤立首板；禁追 `>=+7%` 未封死；异动安全门（`10日<75%` / `30日<150%` / `60日<200%`）；`09:25 ≤-5%` 熔断；砍仓后冷静至 `10:15`；尾盘 `14:30–14:55` 确认；亏损单不过夜、绝不补仓摊平 |

## 游资六维共振打分主轴 (v7.7 · 满分 100)

所有选股、复盘、排序强制锚定以下六维总分（典籍原文与量化细则见 `references/youzi-classics.md`）：

| 维度 | 典籍来源 | 满分 | 量化打分标尺（摘要） |
| :--- | :--- | :---: | :--- |
| **1. 龙头唯一性与身位** | 赵老哥 / 作手新一 / 利弗莫尔 | **25** | 最高换手连板空间龙或绝对板块领涨先锋（`09:35` 前首封、唯一性、抗分歧）；缩量一字买不到单列观察 |
| **2. 情绪周期与赔率** | 《炒股养家心法》 | **20** | 启动/发酵或良性分歧节点得高分；全网一致狂吹高潮或退潮末期重扣 |
| **3. 分歧转一致 / 弱转强** | 陈小群 / 退学炒股 | **20** | 人气热榜前 25 + 换手检验；首阴小实体（`<3%`）+ 换手 `20%–30%`，或弱转强竞价高开 `+2%~+6%` 且竞价量达前日 `5%–10%` |
| **4. 关键点与均线支撑** | 乔帮主 / 利弗莫尔 | **15** | 沿最小阻力线运行、有 5/10 日线或昨收支撑，未爆天量发散、未紧贴密集套牢区 |
| **5. 板块梯队与量能顺势** | 北京炒家 / Asking / 职业炒手 | **10** | 板块梯队完整（`>=3` 涨停跟风，独苗扣光），量能充沛且与大盘共振 |
| **6. 暗雷排清与异动余量** | 硬风控安全门 | **10** | 无减持/解禁/立案/业绩巨亏硬伤，距三窗口严重异动红线余量充足 |

> **准入红线**：`>=75 分` 进 **表A（`0–3` 只，按总分硬排序）**；`70–74 分` 仅限老妖趋势观察位（`0–1` 只，严禁追高、只看回踩低吸）；`<70 分` 一票否决直接淘汰。

## 工作日 6 时段推送与快照时间表（北京时间）

配合 `.github/workflows/market-snapshot.yml` 与 `scripts/market_snapshot_gha.py`，在工作日（周一至周五）按以下 6 个关键时段自动抓取全市场指数、自选/持仓实时盘口与广度快照（写入 `snapshots/latest_snapshot.md`），零成本无验证码运行：

| 时段（北京时间 BJT） | GitHub Actions Cron（UTC） | 对应交易窗口与任务重点 |
| :---: | :---: | :--- |
| **`07:00`** | `0 23 * * 0-4` | **早盘盘前定稿**：外盘隔夜消息、龙虎榜与晚间公告交叉校准，输出表A/表B及同花顺代码框 |
| **`09:25`** | `25 1 * * 1-5` | **集合竞价总开关**：核验表B是否核按钮（`≤-6%`）、表A是否触发 `-5%` 熔断与竞价爆量成色 |
| **`09:50`** | `50 1 * * 1-5` | **黄金窗口分支突破扫描**：避开 `09:30–09:44` 噪音，筛选同主线放量联动与分歧低吸机会 |
| **`11:30`** | `30 3 * * 1-5` | **午盘收盘快照**：核对半日成交额、涨跌广度、炸板率及主线梯队变化 |
| **`14:30`** | `30 6 * * 1-5` | **尾盘确认与止损窗**：跟踪 `14:30–14:55` 均线防守、破位止损与烂板次日兑现预案 |
| **`20:00`** | `0 12 * * 1-5` | **晚间深度复盘与对账**：必出**昨日表A实盘盈亏对账**，更新次日表A/表B及同花顺云预警 |

> **说明**：`scripts/market_snapshot_gha.py` 采用 **腾讯财经 (`qt.gtimg.cn`) 主通道 + 新浪财经 (`hq.sinajs.cn`) 兜底**，并支持可选安装 `akshare` 扫描全市场广度、主板涨停成交 TOP15 与高换手滞涨拥挤排雷；若某源暂不可用，仪表盘将显式标注「数据降级」。

## 仓库目录结构

```text
a-share-dragon-head/
├── SKILL.md                                    # Agent 技能主入口与 v7.7 四层决策 + 游资六维打分 SOP
├── CHANGELOG.md                                # 版本迭代日志（v5.4 → v7.7）
├── README.md                                   # 项目总览、六维打分表、6 时段推送表与快速上手
├── LICENSE                                     # MIT 开源协议
├── .gitignore                                  # Git 忽略规则（仓库内保留原有版本）
├── .github/
│   └── workflows/
│       ├── sync-from-drive.yml                 # 云盘同步工作流（仓库内保留原有版本）
│       └── market-snapshot.yml                 # 工作日 6 时段免费行情快照工作流 (v7.1+)
├── scripts/
│   ├── dragon_calc.py                          # 8 合 1 确定性量化计算与评分脚本
│   └── market_snapshot_gha.py                  # L0 零成本多源实时快照采集脚本 (v7.1+)
└── references/
    ├── execution-playbook.md                   # 全时段执行 SOP、防卖飞矩阵与反冲动纪律锁
    ├── web-clue-mining.md                      # 12 大实战频道 + 财联社三剑客线索抓取引擎
    ├── l2-orderbook-and-intraday-micro.md      # L2 盘口微结构、压单否决与竞价弱转强手册
    ├── multi-dim-stock-picking.md              # 九维专业选股矩阵、多空辩论与筛选溯源规范
    ├── zero-blowup-dragon-playbook.md          # 稳健防大面战法大全与一年期实证重构铁律
    ├── sole-leader-and-buy-points.md           # 唯一真龙四维锁定、三平台舆情与六大经典买点
    ├── longhubang-and-yidong.md                # 龙虎榜首断板辨妖与沪深主板卡异动精确规则
    ├── quant-counter-and-sentiment.md          # 量化四大收割套路反制与 0–100 情绪温度计
    ├── second-wave-and-five-dim.md             # 龙回头二波五条硬筛、卡位博弈与五维 15 项评分
    ├── chip-and-index-resonance.md             # 筹码峰洗盘/派发、指数四维共振与大妖演化路径
    ├── sell-and-drawdown.md                    # 六大硬核逃顶卖点、买入假设审计与回撤阶梯控仓
    ├── advanced-tape-and-cycle.md              # 09:15–09:25 竞价暗门、封单比与同身位分离确认
    └── youzi-classics.md                       # 顶级游资心法与专业投机典籍实战库（六维打分来源）
```

## 快速上手

### 1. 运行 8 合 1 量化计算脚本 (`scripts/dragon_calc.py`)

纯 Python 标准库零依赖，直接运行：

```bash
# 1. 情绪周期五维温度计 (0-100) 与仓位上限
python3 scripts/dragon_calc.py sentiment --lu 64 --ld 4 --bomb 32.5 --promo 35 --max-board 4

# 2. 唯一真龙客观分池 (表A核心 / 表A断板观察 / 表B风向标 / 淘汰)
python3 scripts/dragon_calc.py leader_score --symbol 示例龙头 --turnover 22.5 --buzz-level top --is-top-leader --inst-net-buy

# 3. 五维 15 项综合打分 (0-100 分与评级)
python3 scripts/dragon_calc.py five_dim_score --symbol 示例龙头 --sentiment 24 --status 25 --tech 18 --chip 14 --fundamental 8

# 4. 账户回撤与阶梯仓位控制
python3 scripts/dragon_calc.py position_plan --month-dd 3.5 --consec-losses 1 --sentiment-score 60

# 5. 沪深主板 10 日(+100%) / 30 日(+200%) / 60 日(+200%) 异动与安全门测算
python3 scripts/dragon_calc.py yidong --market sz --base10 5.82 --close 10.06 --idx10 -2.0 --base30 4.50 --base60 3.80

# 6. 次日涨跌停、-5% 熔断价、5/10 日均线与半仓降本测算
python3 scripts/dragon_calc.py levels --close 10.06 --cost 9.64 --closes5 8.75,8.11,8.92,9.30,10.06

# 7. 09:25 集合竞价爆量比与弱转强评级
python3 scripts/dragon_calc.py auction --prev-close 17.33 --open-price 17.75 --prev-amt 20.37 --auction-amt 1.15 --tier 1

# 8. 涨停封单成交比与次日溢价评估
python3 scripts/dragon_calc.py seal --seal-amt 3.17 --turnover-amt 11.43
```

### 2. 本地测试免费多源快照脚本 (`scripts/market_snapshot_gha.py`)

```bash
python3 scripts/market_snapshot_gha.py --watchlist 002086,000572,603316,002045,600376,002467,002268 --out snapshots/latest_snapshot.md
```

## 在 AI Agent 中安装使用

本仓库遵循标准 `SKILL.md` 多文件技能规范，可直接导入支持 Skills 的 AI 助手（Gemini / Claude Code / Cursor / OpenClaw 等）：

1. 克隆或下载本仓库目录 `a-share-dragon-head/`。
2. 将整个目录放入你的 Agent Skills 目录，或在技能管理界面直接上传本仓库 ZIP 包。
3. 触发词示例：`找今天A股主板唯一真龙头`、`帮我做今晚20:00龙头战法复盘`、`09:25集合竞价点评表A`、`按游资六维给今天连板股打分排序`、`快拆某只热门股`、`测算这只票的10日卡异动价格`。

## 免责声明

本项目仅供量化规则研究、交易纪律复盘与个人方法论整理，不构成任何证券投资建议或收益承诺。A 股短线交易波动极大，请独立判断并严格自控风险。
